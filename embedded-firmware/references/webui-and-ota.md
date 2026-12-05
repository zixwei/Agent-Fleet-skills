# Web configuration page and OTA updates

How to give a field device a WiFi hotspot, a local configuration page, JSON status, safe form handling and a guarded firmware update. The patterns and numbers come from the reference design described at the top of `architecture.md`.

## 1. WiFi roles

Use the two WiFi roles for different jobs:

- **Access point (hotspot)** for configuration: an installer's phone connects directly, no site network needed. The ESP32's AP address is 192.168.4.1 by default.
- **Station** for services that need the internet: NTP time, a cloud backend. Optional, configured from the page.

Run both at once with `WIFI_AP_STA` when both are wanted. Keep all WiFi changes in one function owned by the web task, and let other tasks request changes through flags:

```cpp
static volatile int8_t sHotspotReq = -1;      // -1 none, 0 off, 1 on (set by the menu)
static bool sApWanted = false, sApOn = false, sStaStarted = false;

static void applyWifi() {
  bool sta = strlen(gSet.staSsid) > 0;
  if (!sApWanted && !sta) { WiFi.mode(WIFI_OFF); sApOn = false; sStaStarted = false; return; }
  WiFi.mode(sApWanted && sta ? WIFI_AP_STA : sApWanted ? WIFI_AP : WIFI_STA);
  if (sApWanted && !sApOn)      { WiFi.softAP(gSet.apSsid, gSet.apPass); sApOn = true; touch(); }
  else if (!sApWanted && sApOn) { WiFi.softAPdisconnect(true); sApOn = false; }
  if (sta && !sStaStarted) {
    WiFi.begin(gSet.staSsid, gSet.staPass);
    sStaStarted = true;
    if (gSet.ntp) { sntp_set_time_sync_notification_cb(onNtpSync); configTzTime(TZ_LOCAL, NTP_SERVER); }
  }
  startServer();                              // registers routes once
}

void webBegin() {
  WiFi.persistent(false);                     // the driver must not write its config to NVS
  sApWanted = false;                          // the hotspot never starts by itself
  applyWifi();
}
```

When the user changes the station SSID or password on the page, set a reapply flag; the web task then disconnects, clears `sStaStarted` and calls `applyWifi()` again. No restart is needed.

Publish the WiFi state (AP on, station connected, IP) as a snapshot struct for the display and the bench print, written only when it changes.

## 2. Hotspot lifetime

- Never start the hotspot by itself and never save it as on. The installer turns it on from the device (a menu item, a long key press), and it is off again after any restart.
- Switch it off after a period without use (30 minutes in the reference design). Count a connected station or a page request as use:

```cpp
if (sApOn) {
  if (WiFi.softAPgetStationNum() > 0) sLastUse = now;
  if (now - sLastUse > HOTSPOT_IDLE_MS) { sApWanted = false; applyWifi(); }
}
```

- Show on the device that the hotspot is on (the reference design lights one corner pixel of the LED panel), and show its name and password on the device's own display while the menu item is selected.

**Captive portal (optional).** If installers expect the page to open by itself after joining the hotspot, run a DNS server that answers every name with the AP address (the core's `DNSServer` library) and register a catch-all handler (`server.onNotFound()`) that redirects to `/`. Check the `DNSServer` documentation of the core version in use for whether it needs a periodic processing call. Phones probe vendor-specific URLs and behave differently; test on Android and iOS. The reference design skips the captive portal and prints the address on the device instead, which is simpler and predictable.

## 3. Passwords

Generate the hotspot password per unit at first start, from the hardware random generator, with an alphabet that has no look-alike characters:

```cpp
static void randomPass(char* out, size_t n) {          // 10 characters, no 0/o, 1/l/i
  static const char A[] = "abcdefghjkmnpqrstuvwxyz23456789";
  size_t len = n - 1 < 10 ? n - 1 : 10;
  for (size_t i = 0; i < len; i++) out[i] = A[esp_random() % (sizeof(A) - 1)];
  out[len] = 0;
}

void settingsDefaults(Settings& s) {
  // ... product defaults ...
  uint64_t mac = ESP.getEfuseMac();
  snprintf(s.apSsid, sizeof(s.apSsid), "PRODUCT-%04X", (unsigned)((mac >> 32) & 0xFFFF));
  randomPass(s.apPass, sizeof(s.apPass));
  safeCopy(s.adminPass, s.apPass, sizeof(s.adminPass));   // must be changed at the first login
}
```

Ten characters from a 31-letter alphabet give about 50 bits, but only if the source is random. ESP-IDF documents `esp_random()` as a true random source only while WiFi or Bluetooth runs (or while the bootloader entropy source is enabled); before that it behaves as a pseudo-random generator. The reference design generates the password in `setup()` before WiFi starts. For a stronger password, generate it after the radio has started, or wrap the generation in `bootloader_random_enable()` / `bootloader_random_disable()` from `bootloader_random.h` (it borrows the SAR ADC, so call it before the ADC is in use).

Handle the admin password like this:

1. It starts equal to the hotspot password, which is visible only on the device itself (physical access).
2. While `adminPass == apPass`, the root page shows only a "set your own admin password" form, and every settings handler returns 403.
3. The new password must be 8 to 22 characters, typed twice, and different from the hotspot password.
4. `settingsSanitize()` regenerates a hotspot password shorter than 8 characters (WPA2 requires at least 8) and resets an admin password shorter than 8 to the hotspot password, which forces the change again.

Check credentials on every handler with HTTP Basic authentication against the current stored password:

```cpp
static bool auth() {
  touch();                                               // counts as hotspot use
  if (server.authenticate("admin", gSet.adminPass)) return true;
  server.requestAuthentication(BASIC_AUTH, "PRODUCT", "Login required");
  return false;
}
```

Never put a stored password into the page. Password fields are empty, with "leave blank to keep current" as placeholder; the save handler changes a password only when the field is non-empty and long enough.

## 4. The embedded single-file page

Embed the whole interface (HTML, CSS, JavaScript) in the firmware, so it works on a hotspot with no internet. Keep static parts in raw string literals and stream the page in chunks:

```cpp
static const char PAGE_HEAD[] PROGMEM = R"HTML(<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Device</title><style>/* ... */</style>
</head><body><main>)HTML";

static void handleRoot() {
  if (!auth()) return;
  server.setContentLength(CONTENT_LENGTH_UNKNOWN);       // chunked: no need to know the size
  server.send(200, "text/html; charset=utf-8", "");
  server.sendContent_P(PAGE_HEAD);
  if (adminIsDefault()) { server.sendContent_P(PAGE_FIRST); server.sendContent(""); return; }
  String h;
  h.reserve(7000);
  settingsLock();                                        // dynamic part: current values
  field(h, "Device name", "name", esc(gSet.name), "text", "maxlength=\"15\"");
  // ... one field per setting ...
  settingsUnlock();
  server.sendContent(h);
  server.sendContent_P(PAGE_TAIL);                        // script and closing tags
  server.sendContent("");                                 // end of the chunked response
}
```

Notes:

- On the ESP32, `const` arrays already live in flash; `PROGMEM` and the `_P` functions exist for source compatibility.
- Escape every user-provided string inserted into HTML (`&`, `<`, `>`, `"`), including names and texts that came from the page itself earlier.
- Reserve the `String` once to avoid heap fragmentation from repeated growth, and hold the settings lock only while reading values.
- Put the JavaScript at the end. Keep it framework-free: `fetch`, `FormData`, `URLSearchParams`.
- The reference design adds light/dark/system themes stored in `localStorage` (wrapped in `try`/`catch`), a sticky save bar with "unsaved changes" detection, a `beforeunload` warning, and a live status panel. These cost a few kilobytes of flash and make the page usable on a phone in sunlight.

## 5. JSON endpoints

Serve live status as JSON for the page's polling script and for diagnostics (`curl -u admin:PASSWORD http://192.168.4.1/api/status`):

```cpp
static void handleStatus() {
  if (!auth()) return;
  Status s; statusGet(s);
  char b[640];
  int n = snprintf(b, sizeof(b),
    "{\"state\":\"%s\",\"credit\":\"%s\",\"supply\":\"%.2f\",\"outputs\":\"0x%02X\",\"inputs\":\"0x%03lX\","
    "\"fw\":\"%s\",\"powerFails\":%lu}",
    stateName(s.state), formatMoney(s.credit / 1000).c_str(), s.supply, s.outMask,
    (unsigned long)s.inputs, FW_VERSION, (unsigned long)gCnt.powerFails);
  if (n < 0 || n >= (int)sizeof(b)) { server.send(500, "text/plain", "status too long"); return; }
  server.send(200, "application/json", b);
}
```

- Build JSON from the snapshot, not from the control task's internals.
- Only insert strings you control (state names, formatted numbers). If a user-defined string must go into JSON, escape `"` and `\` and control characters, or use ArduinoJson.
- Check the `snprintf` return value for truncation; the buffer size is a contract.
- Include the firmware version, supply voltage, raw input and output masks, counters and the accepted and rejected pulse counts. These answer most field questions without a laptop on site.
- In the page, poll every 2 s with an `AbortController` timeout, skip polls while the tab is hidden, and show "connection lost, last reading" instead of stale numbers presented as live.

## 6. Forms and validation

Use plain HTML forms posted to the device, answered with a 303 redirect (Post/Redirect/Get), so a browser refresh does not resubmit:

```cpp
static void handleSave() {
  if (!auth()) return;
  if (adminIsDefault()) { server.send(403, "text/plain", "Set your own admin password first."); return; }
  settingsLock();
  if (server.hasArg("price")) gSet.price = (uint16_t)constrain((long)parseMoney(server.arg("price")), 10L, 2000L);
  if (server.hasArg("wmin"))  gSet.pulseMinMs = (uint16_t)constrain(server.arg("wmin").toInt(), 2L, 500L);
  if (server.hasArg("wmax"))  gSet.pulseMaxMs = (uint16_t)constrain(server.arg("wmax").toInt(), 5L, 1000L);
  if (gSet.pulseMaxMs <= gSet.pulseMinMs) gSet.pulseMaxMs = gSet.pulseMinMs + 10;     // cross-field rule
  if (server.hasArg("mode"))  gSet.mode = server.arg("mode").toInt() == MODE_B ? MODE_B : MODE_A;   // enums: whitelist
  if (server.hasArg("name"))  safeCopy(gSet.name, server.arg("name").c_str(), sizeof(gSet.name));
  if (server.hasArg("adm") && server.arg("adm").length() >= 8) safeCopy(gSet.adminPass, server.arg("adm").c_str(), sizeof(gSet.adminPass));
  settingsUnlock();
  settingsSave();
  logEvent(EV_SETTINGS, 1);
  ctrlSettingsChanged();                      // apply at runtime (pulse window, ...)
  server.sendHeader("Location", "/?saved=1");
  server.send(303, "text/plain", "Saved");
}
```

Rules:

- Treat client-side validation (`min`, `max`, `maxlength`, `required`, `setCustomValidity`) as a convenience. Clamp and whitelist every value again on the device.
- Parse decimal input yourself into integer minor units, and accept both `.` and `,` as the separator (phones in many locales type a comma).
- Copy strings with a function that always terminates and never leaves a cut UTF-8 sequence at the end (`safeCopy()` in `shared.cpp`). Remember `maxlength` counts characters while buffers count bytes: a Georgian letter is 3 bytes, so a 48-byte field holds 15 letters plus the terminator.
- Apply settings at runtime where possible, and say on the page which ones need a restart.
- Route actions that change domain data (counter reset) through a request to the owning task, and actions that are destructive (restart, reset) through POST only, with a `confirm()` in the page.
- Accept the device clock from the browser (`epoch` in seconds) only above a sane minimum, and write both the system time and the RTC.

## 7. OTA update with a safe-state guard

Use a partition scheme with two app slots (for 8 MB modules the reference design uses "8M with spiffs (3MB APP/1.5MB SPIFFS)"). Without two slots there is nowhere to write the new image.

Write the upload handler on top of the `Update` class so it can refuse an update when the device is busy. The `HTTPUpdateServer` helper in the core sets up an upload page in one call but has no hook to check the machine state first, which is why the reference design does not use it.

The control task decides whether an update is allowed:

```cpp
bool ctrlOtaBegin() {                         // called by the web task
  Status s; statusGet(s);
  bool idle = (s.state == State::IDLE || s.state == State::SERVICE) && s.credit == 0;
  if (idle) sOtaActive = true;                // the control step enters UPDATING: outputs off, payments refused
  return idle;
}
void ctrlOtaEnd() { sOtaActive = false; }     // failed or aborted: back to IDLE (or HOLD if something is owed)
```

The upload callback runs before the completion handler, once per chunk:

```cpp
static void handleUpdateUpload() {
  HTTPUpload& up = server.upload();
  touch();
  if (up.status == UPLOAD_FILE_START) {
    sOtaAuth = server.authenticate("admin", gSet.adminPass);   // check here: data arrives before the done handler
    sOtaStarted = sOtaOk = false; sOtaMsg = "";
    if (!sOtaAuth) return;
    if (!ctrlOtaBegin()) { sOtaMsg = "Device in use. Update only when idle."; return; }
    sOtaStarted = Update.begin(UPDATE_SIZE_UNKNOWN);
    if (!sOtaStarted) { sOtaMsg = Update.errorString(); ctrlOtaEnd(); }
  } else if (up.status == UPLOAD_FILE_WRITE) {
    if (sOtaStarted && Update.write(up.buf, up.currentSize) != up.currentSize) sOtaMsg = Update.errorString();
    esp_task_wdt_reset();                     // the whole upload runs inside one handleClient() call
  } else if (up.status == UPLOAD_FILE_END) {
    if (sOtaStarted) { sOtaOk = Update.end(true); if (!sOtaOk) sOtaMsg = Update.errorString(); }
  } else if (up.status == UPLOAD_FILE_ABORTED) {
    if (sOtaStarted) Update.abort();
    sOtaStarted = false; sOtaMsg = "Upload aborted."; ctrlOtaEnd();
  }
}
```

The completion handler reports the result, logs, and restarts on success:

```cpp
static void handleUpdateDone() {
  if (!sOtaAuth) { server.requestAuthentication(BASIC_AUTH, "PRODUCT", "Login required"); return; }
  bool ok = sOtaStarted && sOtaOk && !Update.hasError();
  server.sendHeader("Connection", "close");
  server.send(ok ? 200 : 409, "text/plain; charset=utf-8", ok ? "Update OK, restarting." : sOtaMsg);
  if (ok) { logEvent(EV_OTA, 2); delay(500); ESP.restart(); }
  ctrlOtaEnd();
}
// registration: server.on("/update", HTTP_POST, handleUpdateDone, handleUpdateUpload);
```

Rules:

- Allow updates only in states where stopping is harmless and nothing is owed to a customer. Enter an UPDATING state that holds outputs off and refuses payments for the duration, and show it on the device.
- `Update.end(true)` checks that the received data is a valid app image before switching the boot partition. A failed, truncated or aborted upload leaves the running firmware in place; return to the previous state.
- Feed the watchdog in the write branch, and make sure the watchdog timeout is longer than the slowest chunk.
- Upload the application image (`<Sketch>.ino.bin` from Sketch > Export Compiled Binary, or the `.bin` in the arduino-cli output folder), not a merged image that contains the bootloader and partition table.
- Log the start, failure and success of every update in the event log, and print the new version in the boot banner after the restart.
- ESP-IDF supports automatic rollback to the previous image when the new one does not confirm itself (a bootloader option). If rollback is required, check that the bootloader in use has it enabled before relying on it; the Arduino defaults may not.
- With rollback compiled in (`CONFIG_APP_ROLLBACK_ENABLE`), the Arduino-ESP32 core confirms a pending OTA image in `initArduino()`, before `setup()` runs: it calls the weak `verifyOta()` (default `true`) and then `esp_ota_mark_app_valid_cancel_rollback()`. A sketch that hangs or crashes later in `setup()` or `loop()` is already confirmed. To confirm only after your own self-test, define `bool verifyRollbackLater() { return true; }` in the sketch and call `esp_ota_mark_app_valid_cancel_rollback()` yourself when the checks pass (arduino-esp32 `cores/esp32/esp32-hal-misc.c`). ESP-IDF rollback and anti-rollback: `embedded-firmware/references/esp-idf-production.md` sections 4-5; signed images and MCUboot: `embedded-firmware/references/mcuboot-and-secure-ota.md`.
- Test the guard in host tests: refused with value owed, allowed when idle, outputs off during UPDATING, back to idle after a failed update.

## 8. Security notes

State the threat model in the README and design for it:

- **The hotspot is the perimeter.** WPA2 with a per-unit random password protects the radio link. Basic authentication sends the admin password with every request, readable by anyone already on the same network.
- **Station mode widens it.** The WebServer listens on every interface, so once the device joins a site network (the reference design joins one for NTP) the page is reachable from that LAN as well. Decide deliberately: accept it with a strong admin password, refuse requests whose `server.client().localIP()` is the station address, or start the server only while the hotspot is on.
- **Cross-site requests.** A page opened in the same browser could post to the device while the browser holds the Basic credentials. On a short-lived hotspot the risk is small; for devices on a LAN, add a per-page token to forms or check the `Origin` header (collect it with `server.collectHeaders()`).
- **Brute force.** Add a delay or a lockout after repeated failed logins on devices reachable from a LAN.
- **Firmware authenticity.** `Update` verifies integrity, not origin. Anyone with the admin password can install any image. Signed images need ESP-IDF secure boot or an application-level signature check.
- **Secrets on serial.** Printing the hotspot password in the boot banner is acceptable (it is also on the device display, and serial needs physical access). Never print the admin or station passwords.
- **Restart and reset actions** are POST-only and confirmed in the page.

## 9. Preview the page on a computer

A small preview script can render the real C++ page without hardware. The reference design's script reads `webui.cpp`, cuts out the page section between two markers (`// ---------- page ----------` and `static void handlePassword()`) plus the escaping helpers, wraps them in a small harness that implements the `WebServer` send functions as `std::cout`, compiles that with the host mock headers and `shared.cpp`, and runs it three times: the normal page, the first-login page and the update page. It then serves the results on `http://127.0.0.1:8790` with a simulated `/api/status`, and answers every POST with 409 so nothing is applied.

To build one for a project (it needs Python 3 and a C++17 compiler):

- Keep the page code in one contiguous section of `webui.cpp` between two stable marker lines, and keep the markers in the script in step with the file.
- Add any helper the page code calls (formatting, escaping) to the extracted set.
- Update the simulated status JSON when the endpoint changes.
- Restart the preview after every change to `webui.cpp`.

Use the preview to check layout on a phone-sized window, the first-login flow, form validation messages and the update page, before flashing anything. It does not test authentication, saving or OTA; test those on the bench with `curl` and a browser.

## 10. Bench checks for the web side

- First boot: the banner prints the hotspot name and password; the device shows them in its menu.
- Hotspot off after restart, on from the menu, off by itself after the idle time.
- Login with the hotspot password shows only the password form; settings POST returns 403 until the password is changed.
- Every field: a value above the maximum is clamped, a value below the minimum is clamped, decimal comma accepted, a long UTF-8 text is cut on a character boundary.
- Status JSON parses (`curl ... | python3 -m json.tool`).
- OTA refused while busy, accepted when idle, device shows UPDATING, restarts with the new version; an aborted upload (close the tab mid-upload) returns the device to idle.
