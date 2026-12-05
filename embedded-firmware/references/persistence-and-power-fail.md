# Persistence and power-fail handling

How to keep settings, counters and live state across resets and power cuts: choosing the medium, the double-copy record, schema versioning, wear, brown-out detection, hold-up capacitor sizing and save order. The patterns and numbers come from the reference design described at the top of `architecture.md`; a smaller variant of it adds an NVS fallback for boards without FRAM.

## 1. Choose the medium

| Medium | Endurance | Write time | Behaviour on a cut write | Use for |
| --- | --- | --- | --- | --- |
| NVS via `Preferences` (internal flash) | About 100k erase cycles per 4 KB sector, spread by NVS over the partition | Fast until a page fills; then a sector erase, typically tens of ms, worst case a few hundred ms (check the flash datasheet) | NVS keeps the old or the new value of a key | Settings, credentials, rarely changing data |
| I2C FRAM (FM24V02A, MB85RC256V, 32 KB) | 10^12 to 10^14 cycles depending on part | No write delay, limited only by the bus (about 22 µs per byte at 400 kHz) | Bytes written so far are kept; the rest of the record is old | Counters, live state, event log, anything written every second |
| I2C EEPROM (24LC256 style) | About 1 million cycles per cell | Up to 5 ms per page write, writes must not cross a page boundary | A page can be half written | Settings on boards without FRAM, low write rates |
| Arduino `EEPROM` class | Same as NVS (it is a compatibility layer on NVS) | Rewrites the whole emulated area on `commit()` | As NVS | Porting old code only; prefer `Preferences` |
| LittleFS / SD card | Flash or card dependent | Variable, can block for long | File-system dependent | Logs and files, not live state |

Decision rules:

- Anything written more often than every few minutes, or anything that must be saved during a power failure, belongs in FRAM. FRAM costs a few dollars and one I2C address; recommend it on any product that handles money or metered quantities.
- Settings that change a few times a year can live in NVS even when FRAM is fitted.
- Without FRAM, keep the same record layout in a RAM image and copy it to NVS with spacing for time-only updates (section 7).
- Never rely on RTC memory or RAM alone: a power cut clears it.

## 2. Record design

Start every persistent record with a header:

```cpp
// crc covers the whole record with crc = 0. Records only ever grow at the end:
// an older, shorter record loads into the new layout and new fields keep their defaults.
struct RecHead {
  uint32_t magic;      // identifies the record type ("CFG1")
  uint16_t version;    // layout version of this record
  uint16_t size;       // bytes of the whole record as written
  uint32_t seq;        // higher = newer (A/B copies)
  uint32_t crc;
};

struct Settings {
  RecHead  h;
  uint16_t pricePerMin[NUM_MODES];
  uint16_t pulseValue[NUM_PULSE];
  uint8_t  brightness;
  uint8_t  reserved[3];               // spare bytes: a later field can use them without a layout change
  char     apSsid[24];
  char     apPass[24];
  char     adminPass[24];
  // new fields go here, at the end only
};
```

Rules:

- Use fixed-size types and fixed-size character arrays. No pointers, no `String`, no `bool` arrays of unknown size.
- Order fields so the compiler adds no surprising padding, or accept the padding but never reorder existing fields.
- Leave a few `reserved` bytes; the reference design used one for a new card-inhibit setting, so records saved by the previous version load unchanged and read as the safe default (0).
- Reserve slots larger than the record (the reference design gives settings a 5 KB slot for a 968-byte record) so the record can grow without moving anything.
- Write the storage map in `config.h`: each record's A and B address, slot size, and where each region ends. Put A and B far apart, so a stray write cannot damage both.

## 3. Double-copy save and load

Write each record alternately into slot A and slot B, chosen by the parity of the new sequence number. The slot being written never holds the newest copy, so a write cut by a power failure can only damage the older copy.

```cpp
static bool recSave(uint16_t addrA, uint16_t addrB, uint32_t magic, uint16_t version,
                    void* rec, size_t size, uint32_t& seq) {
  RecHead* h = (RecHead*)rec;
  h->magic = magic;
  h->version = version;
  h->size = (uint16_t)size;
  h->seq = seq + 1;
  h->crc = 0;
  h->crc = crc32(rec, size);
  bool ok = memWrite((h->seq & 1) ? addrA : addrB, rec, size);
  if (ok) seq = h->seq;                 // only advance after a complete write
  return ok;
}
```

Load both copies, keep the newest one that has the right magic, a plausible size and a matching CRC. Compare sequence numbers with a signed difference so the comparison survives a 32-bit wrap:

```cpp
// out already holds defaults. Returns 0 = no valid copy, 1 = loaded, 2 = loaded from another layout.
static int recLoad(uint16_t addrA, uint16_t addrB, uint16_t slot, uint32_t magic, uint16_t version,
                   void* out, size_t outSize, uint32_t& seqOut) {
  const uint16_t addr[2] = {addrA, addrB};
  int best = -1;
  RecHead bh = {};
  for (int i = 0; i < 2; i++) {
    RecHead h;
    if (!memRead(addr[i], &h, sizeof(h))) continue;
    if (h.magic != magic || h.size < sizeof(RecHead) || h.size > slot) continue;
    if (!memRead(addr[i], sBuf, h.size)) continue;
    if (recCrc(sBuf, h.size) != h.crc) continue;
    if (best < 0 || (int32_t)(h.seq - bh.seq) > 0) { best = i; bh = h; }
  }
  if (best < 0) return 0;
  memRead(addr[best], sBuf, bh.size);
  size_t n = bh.size < outSize ? bh.size : outSize;            // shorter old record: tail keeps defaults
  memcpy((uint8_t*)out + sizeof(RecHead), sBuf + sizeof(RecHead), n - sizeof(RecHead));
  RecHead* oh = (RecHead*)out;
  oh->magic = magic; oh->version = version; oh->size = (uint16_t)outSize; oh->seq = bh.seq;
  seqOut = bh.seq;
  return (bh.size == outSize && bh.version == version) ? 1 : 2;
}
```

`recCrc()` computes the CRC with the header's `crc` field temporarily zeroed. Use a standard CRC-32 (polynomial 0xEDB88320); a bitwise loop is enough for records of a few hundred bytes.

Wrap the load in a function that applies defaults, sanitizes and repairs:

```cpp
void storageLoadAll(LiveState& live) {
  settingsDefaults(gSet);
  countersDefaults(gCnt);
  if (!sMemOk) return;                                  // no storage: run on defaults, warn at boot
  i2cLock();
  int s = recLoad(ADDR_SET_A, ADDR_SET_B, SLOT_SET, SET_MAGIC, SET_VERSION, &gSet, sizeof(gSet), sSetSeq);
  settingsSanitize(gSet);                               // clamp every value, terminate every string
  if (s == 0)      { settingsSave(); logEvent(EV_FACTORY, 0); }     // blank or both copies bad
  else if (s == 2) { settingsSave(); logEvent(EV_MIGRATED, 1); }    // rewrite in the new layout
  // counters: same pattern; live state: section 4
  i2cUnlock();
}
```

`settingsDefaults()` runs before the load, so every field the stored record does not cover has a sensible value. `settingsSanitize()` runs after it, so a corrupted but CRC-valid value (or a value from a firmware bug) cannot reach the hardware: clamp prices and timings to their ranges, force enums into their valid set, terminate strings, and regenerate a password that is too short.

Hold the I2C lock across the whole load and save. The FRAM shares the bus with expanders and the RTC, and another task must not start a transfer between the header read and the body read.

Chunk FRAM transfers to fit the Wire buffer (128 bytes in the Arduino core): the reference design writes 30 data bytes plus 2 address bytes per transaction and reads 32 bytes per request.

## 4. Small hot records

For state that changes every second (credit, current mode, pause time left), use a compact record without the full header:

```cpp
struct LiveState {          // written alternately to two slots
  uint32_t seq;
  uint32_t credit;          // milli-units
  uint8_t  mode;
  uint8_t  state;           // restore state, never a running state
  uint16_t pauseLeftSec;
  uint32_t crc;             // over all bytes before it
};

bool liveSave(uint32_t credit, uint8_t mode, State st, uint16_t pauseLeft) {
  LiveState l = {};
  l.seq = ++sLiveSeq;
  l.credit = credit; l.mode = mode; l.state = (uint8_t)st; l.pauseLeftSec = pauseLeft;
  l.crc = crc32(&l, offsetof(LiveState, crc));
  return memWrite((l.seq & 1) ? ADDR_LIVE_A : ADDR_LIVE_B, &l, sizeof(l));
}
```

On load, validate both copies (CRC and field ranges such as `mode < NUM_MODES`) and take the newer valid one. Save it on every event that changes what is owed (payment, start, mode change, pause, end) and once per second while value is being consumed. With FRAM this costs nothing.

## 5. Schema versioning

- Grow records only at the end. Loading copies `min(stored size, current size)` bytes, so an old firmware's shorter record fills the front and new fields keep their defaults.
- Bump the record `version` when fields are added. A load with a different size or version returns "migrated", and the loader immediately saves the record in the new layout and logs it.
- Never reuse or reinterpret an existing field. To change a field's meaning, add a new field and leave the old one unused.
- When a layout change is incompatible, change the `magic`. Old records are then ignored and defaults are written, which is better than misreading them.
- Test the migration: write a record shorter than the current struct with a valid CRC into slot A, boot, and check that old fields load and new fields have defaults.
- Downgrades: an older firmware reading a newer, longer record ignores the tail but must still accept it. Make sure the size check uses the slot size, not `sizeof` of the current struct.

## 6. Counters

Keep two groups in the counters record:

- **Since collection**: payments per channel, pulses, rejected pulses, seconds per mode, sessions. Reset from the web page when the owner collects the cash, with the reset time and a collection count.
- **Lifetime**: totals that the page cannot reset, plus power-fail and reset counts. Store totals that can exceed 32 bits as `lo`/`hi` pairs.

Let only the control task write counters. Save them:

- at once on every payment event,
- at once on a reset request and on power failure,
- every 10 s when only running time changed (a dirty flag plus an elapsed-time check).

Count rejected pulses separately from accepted ones and show both on the status page: it is the fastest way to find a wrongly programmed coin acceptor or a noisy line.

## 7. Wear

Estimate writes per day before choosing the medium. For each record: events per day times record size, plus periodic writes.

FRAM needs no wear plan: even at 10 writes per second a 10^12-cycle part lasts longer than the product.

For NVS, work out page erases. A 4 KB NVS page holds 126 entries of 32 bytes; a blob of N bytes takes roughly `N / 32 + 2` entries. A 108-byte counters record written every 30 s takes about 6 entries, so 2880 writes a day use about 17,000 entries, about 140 page erases a day. Spread over the five pages of a 20 KB NVS partition (the size in the stock Arduino partition tables; check the CSV in use) that is under 30 erases per page per day, more than nine years at 100k cycles. Redo this estimate with the real record sizes and rates, and enlarge the NVS partition if the result is short.

When NVS is the only medium (a board without FRAM):

- Keep the record layout in a RAM image so the same `recSave`/`recLoad` code works, and map each A/B slot to an NVS key (`putBytes(key, data, len)`, read back with `getBytesLength()` and `getBytes()`).
- Write events (payments, mode and state changes, settings, resets) at once.
- Space time-only updates: that variant writes the running credit at most once a minute and running-time counters every 30 s.
- On power failure, flush every dirty record immediately.
- Choose the direction of the error. After a watchdog reset without warning the customer can get back up to one minute of service, never less than they paid for. State that trade-off in the README.

For an I2C EEPROM, align records to the page size, wait for the write cycle (poll for ACK) after each page, and do not use it for the power-fail save: 5 ms per page is too slow for more than a few bytes.

Call `WiFi.persistent(false)` so the WiFi driver does not write its configuration to NVS on every `begin()`.

## 8. Event log

Keep a ring buffer in FRAM: a small head record (magic, next index) and N fixed-size entries (timestamp, event code, value). Take the I2C lock around the head read, the entry write and the head write, so two tasks cannot interleave. 256 entries of 12 bytes is 3 KB and covers days of activity. Without FRAM, keep the log in RAM only rather than wearing the flash.

## 9. Brown-out detection

The ESP32's internal brown-out detector watches the 3.3 V rail and resets the chip. It fires far too late to save anything. Watch the **input supply** instead (12 V or 24 V before the regulators):

- A resistor divider into an **ADC1** pin (ADC2 is shared with WiFi), with a small capacitor for noise. The reference design uses 100k/22k from 12 V, giving about 2.16 V at 12 V, well inside the 11 dB attenuation range.
- Or an external comparator or voltage supervisor into a GPIO interrupt, when detection must be faster than 1 to 2 ms.

Sample in a dedicated high-priority task every millisecond. Trip on consecutive raw samples, cut outputs from that task with a single GPIO (no bus traffic), and wake the control task:

```cpp
bool powerStep(uint32_t now, uint32_t mv) {
  float v = mv / 1000.0f * SUPPLY_DIVIDER;
  sVolts = sVolts * 0.9f + v * 0.1f;          // smoothed for the screen only, never for the trip
  if (sGood) {
    if (v < SUPPLY_FAIL_V) {
      if (++sLow >= POWER_FAIL_SAMPLES) {     // 2 consecutive 1 ms samples
        sGood = false; sAbove = false;
        outEnable(false);                     // outputs lose their drive supply now
        return true;
      }
    } else sLow = 0;
  } else if (v > SUPPLY_OK_V) {               // hysteresis: 10 V trip, 11 V return
    if (!sAbove) { sAbove = true; sAboveSince = now; }
    if (now - sAboveSince >= SUPPLY_OK_MS) { sGood = true; sLow = 0; return true; }
  } else sAbove = false;
  return false;
}

void powerTask(void*) {
  for (;;) {
    if (powerStep(millis(), analogReadMilliVolts(PIN_SUPPLY_SENSE)) && sNotify) xTaskNotifyGive(sNotify);
    esp_task_wdt_reset();
    vTaskDelay(1);
  }
}
```

`analogReadMilliVolts()` applies the chip's factory calibration; prefer it over raw counts. The reference design starts with `sGood = true` and lets the first two samples correct it, so a board powered only by USB on the bench logs a power failure at every boot; take one measurement in `setup()` and start in the measured state instead. Require two or more samples below the threshold so a single noisy reading does not trip. Require the supply to stay above a higher threshold for a few hundred milliseconds before declaring it good again, so a bouncing supply does not restart anything.

In the control task, the POWERFAIL entry runs once:

```cpp
static void handlePower(uint32_t now) {
  bool good = powerGood();
  if (!good && sState != State::POWERFAIL) {
    outEnable(false);                         // already done by the power task; repeated for safety
    sOutNow = 0;
    ioSetOutputs(0);
    enter(State::POWERFAIL, now);
    saveLive();                               // 1. what the customer is owed
    gCnt.powerFails++;
    countersSave();                           // 2. counters
    logEvent(EV_POWERFAIL, (uint32_t)(powerVolts() * 100));   // 3. log
  } else if (good && sState == State::POWERFAIL) {
    sInArmed = false;                         // inputs held while power returns are not presses
    if (ioOk()) outEnable(true);
    if (sCredit) enterHold(now); else enter(State::IDLE, now);
    saveLive();
  }
}
```

If the supply never comes back, the logic simply dies after the save. If it comes back, the machine waits in the hold state.

## 10. Hold-up capacitor sizing

The hold-up capacitor keeps the logic supply alive from the moment of the trip until the save is complete. Place it so only the logic regulator draws from it: behind a diode from the input supply, with relays, motors and LED panels on the other side or switched off at the trip.

Energy available between the voltage at the trip and the lowest input voltage at which the logic regulator still regulates:

```
E = ½ · C · (V1² − V2²)
t = E / P_in
C = 2 · P_in · t / (V1² − V2²)
```

- `V1`: capacitor voltage when the trip fires (trip threshold minus the diode drop).
- `V2`: minimum input voltage of the logic regulator (dropout).
- `P_in`: logic power drawn from the capacitor, that is the 3.3 V load divided by the regulator efficiency. Include WiFi if it may be on: an ESP32-S3 transmitting can draw a few hundred milliamps.

Worked example (illustrative numbers, not a specific board): trip at 10 V, Schottky drop 0.4 V, so V1 = 9.6 V. A buck regulator that holds 3.3 V down to V2 = 5 V. C = 1000 µF.

```
E = 0.5 × 0.001 × (9.6² − 5²) = 0.5 × 0.001 × (92.2 − 25) ≈ 33.6 mJ
P_in with WiFi on:  1.0 W / 0.85 ≈ 1.18 W  →  t ≈ 33.6 / 1.18 ≈ 28 ms
P_in with WiFi off: 0.33 W / 0.85 ≈ 0.39 W →  t ≈ 86 ms
```

Estimate the save time from the bytes moved. At 400 kHz each I2C byte takes about 22.5 µs (9 clocks). The reference design's power-fail save writes a 16-byte live record (about 0.5 ms with addressing), a 108-byte counters record in four 30-byte chunks (about 2.7 ms) and a log entry plus head (about 1 ms with the head read): roughly 4 ms of bus time. Add the detection delay (2 ms), task wake-up and software overhead, and budget about 10 ms.

Then apply margin: electrolytic capacitors are −20 % tolerance and lose capacity with age and cold, and the regulator's dropout rises with load. Aim for at least three times the budget. Measure on the real board: trigger a scope on the supply sense pin, mark the start and end of the save with a spare GPIO, cut the supply, and check the 3.3 V rail stays up until well after the end mark.

## 11. What to save first, and what not to do

Save in order of value, so a short hold-up still preserves the most important data:

1. What a customer is owed or the process state that must resume safely (credit, batch progress).
2. Counters and totals.
3. The log entry.

During a power failure:

- Do not erase flash or write to a file system unless the hold-up covers the worst-case erase time. With NVS as the only medium, flush anyway (NVS keeps the old value if the write does not finish), but size the hold-up for a typical write.
- Do not start WiFi, OTA or display work that draws extra current.
- Drop every high-current load at the trip through the master output enable, and blank or disable large displays where the hardware allows.
- Do not save again on every step while in POWERFAIL; the state entry saves once.

## 12. Test it

- Host test: a write budget in the FRAM model that stops after N bytes simulates a cut write. Boot again and check the counters are the last complete copy, not zero.
- Host test: drop the simulated supply, check outputs go off within two power samples and before the next control step, raise it again and check the machine waits in the hold state with the value unchanged after ten simulated minutes (test T3).
- Host test: reset with value owed and check the restore state (test T5).
- Hardware: cut and restore the supply at random points of operation at least a hundred times (a relay and a timer are enough), then compare counters with what was paid in.
