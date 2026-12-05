# HID over USB and Bluetooth LE

Use this file when a device reports to a host as a human interface device: USB HID descriptors, boot protocol, report IDs, polling interval and packet size, high-resolution scrolling, class requests and a TinyUSB example; Bluetooth LE HID over GATT (HOGP) with its services and a Zephyr example; and the legacy PS/2 mouse protocol. The mouse hardware (sensor, optics, buttons, wheel, MCU, power, wiring, layout) is in `peripherals/references/mouse-and-hid-input.md`; the descriptor parser and generator is `peripherals/scripts/hid_descriptor.py`; BLE connection parameters, pairing and throughput are in `iot-systems/references/ble.md`. Sections keep their numbers from the mouse file.

Markers: **(computed)** arithmetic from cited values; **(common practice)** widely used, not from a specification; **(unverified: reason)** could not be checked in a primary source.

## Quick rules

- Use 16-bit X/Y fields on fast sensors: an 8-bit field holds ±127 counts per report, while 650 ips × 26,000 CPI is 16,900 counts per 1 ms report (computed).
- Full-speed USB delivers at most one interrupt report per 1 ms frame. 2–8 kHz polling needs a high-speed USB PHY (125 µs microframes).
- Windows rounds a full-speed bInterval down to 1, 2, 4, 8, 16 or 32 ms.
- Give USB mice a boot interface (subclass 1, protocol 2) and handle SET_PROTOCOL; devices start in report protocol.
- Check every report descriptor with `hid_descriptor.py`; declare padding explicitly; use report IDs on all reports or none.
- A BLE mouse sends in connection events, at most 133 per second at the 7.5 ms minimum interval unless both sides support Core 6.2 Shorter Connection Intervals. "1000 Hz wireless" needs a proprietary 2.4 GHz dongle.
- BLE HID devices must expose the HID, Battery and Device Information (with PnP ID) services (HOGP 3); protect the Report characteristic with encryption and bond with the host.

## 7. USB HID

### 7.1 Descriptors

| Descriptor | Field | Mouse value |
|---|---|---|
| Device | bDeviceClass / SubClass / Protocol | 0 / 0 / 0 (class is set per interface) |
| Configuration | bmAttributes | Bus powered; set remote wakeup so a click wakes a sleeping PC (TinyUSB `TUSB_DESC_CONFIG_ATT_REMOTE_WAKEUP`) |
| Interface | bInterfaceClass | 3 (HID) |
| Interface | bInterfaceSubClass | 1 = boot interface, 0 = none |
| Interface | bInterfaceProtocol | 2 = mouse (1 = keyboard); meaningful only with subclass 1 |
| HID (type 0x21) | bcdHID, bCountryCode, bNumDescriptors | 0x0111, 0, 1; then type 0x22 (Report) and the report descriptor length |
| Endpoint | interrupt IN | wMaxPacketSize ≥ longest input report; bInterval per section 6 |

An interrupt OUT endpoint is optional; without it, Output reports arrive by SET_REPORT on endpoint 0 (HID 1.11 4.4).

### 7.2 Boot protocol

- Boot mouse report (HID 1.11 appendix B.2): byte 0 bits 0–2 = buttons 1–3, the rest device-specific; byte 1 = X; byte 2 = Y (8-bit signed, −127 to 127); bytes 3 and up optional.
- A BIOS does not read report descriptors; it reads the first 3 bytes of each report and ignores anything past 8 bytes.
- Devices start in report protocol (HID 1.11 7.2.6). SET_PROTOCOL (request 0x0B) with wValue 0 selects boot, 1 selects report; boot devices must support GET_PROTOCOL (0x03) and SET_PROTOCOL.
- If the report-protocol report has a report ID or 16-bit X/Y, firmware must send a separate 3-byte report while in boot protocol. `hid_descriptor.py --boot-mouse` tells you whether one layout serves both.

### 7.3 A full report descriptor: 5 buttons, 16-bit X/Y, wheel, AC Pan

Generated with `hid_descriptor.py --make-mouse --buttons 5 --xy-bits 16 --wheel --pan --report-id 1` (73 bytes; global items are written only when they change):

| Offset | Bytes | Item | Why |
|---|---|---|---|
| 00 | 05 01 | Usage Page (Generic Desktop) | Page for Mouse, Pointer, X, Y, Wheel |
| 02 | 09 02 | Usage (Mouse) | Names the top-level collection; the host loads its mouse driver |
| 04 | A1 01 | Collection (Application) | Every top-level collection must be an Application (HID 1.11 8.4) |
| 06 | 85 01 | Report ID (1) | Every report now starts with byte 0x01 |
| 08 | 09 01 | Usage (Pointer) | |
| 0A | A1 00 | Collection (Physical) | Groups the pointer's controls |
| 0C | 05 09 | Usage Page (Button) | |
| 0E | 19 01 | Usage Minimum (Button 1) | Buttons 1–5: left, right, middle, back, forward (common practice) |
| 10 | 29 05 | Usage Maximum (Button 5) | |
| 12 | 15 00 | Logical Minimum (0) | |
| 14 | 25 01 | Logical Maximum (1) | |
| 16 | 95 05 | Report Count (5) | Five fields ... |
| 18 | 75 01 | Report Size (1) | ... of one bit |
| 1A | 81 02 | Input (Data,Var,Abs) | Five button bits |
| 1C | 95 01 | Report Count (1) | |
| 1E | 75 03 | Report Size (3) | |
| 20 | 81 01 | Input (Cnst,Arr,Abs) | Three padding bits finish byte 1 |
| 22 | 05 01 | Usage Page (Generic Desktop) | |
| 24 | 09 30 | Usage (X) | |
| 26 | 09 31 | Usage (Y) | |
| 28 | 16 01 80 | Logical Minimum (−32767) | Two-byte signed item |
| 2B | 26 FF 7F | Logical Maximum (32767) | |
| 2E | 75 10 | Report Size (16) | |
| 30 | 95 02 | Report Count (2) | X then Y |
| 32 | 81 06 | Input (Data,Var,Rel) | Relative: counts since the last report |
| 34 | 09 38 | Usage (Wheel) | Local item first, then the globals it needs |
| 36 | 15 81 | Logical Minimum (−127) | |
| 38 | 25 7F | Logical Maximum (127) | |
| 3A | 75 08 | Report Size (8) | |
| 3C | 95 01 | Report Count (1) | |
| 3E | 81 06 | Input (Data,Var,Rel) | Wheel byte |
| 40 | 05 0C | Usage Page (Consumer) | |
| 42 | 0A 38 02 | Usage (AC Pan) | Two-byte usage 0x0238; horizontal scroll |
| 45 | 81 06 | Input (Data,Var,Rel) | Reuses −127..127, 8 bits, count 1 from above |
| 47 | C0 | End Collection | Physical |
| 48 | C0 | End Collection | Application |

Input report on the wire, 8 bytes: [0] report ID 1, [1] buttons (bits 0–4) + 3 zero bits, [2–3] X little-endian, [4–5] Y, [6] wheel, [7] pan.

Item coding (HID 1.11 6.2.2.2): prefix = tag (4 bits) | type (2 bits: 0 Main, 1 Global, 2 Local) | size (2 bits: 0, 1, 2 or 4 data bytes). Data is little-endian. Local items (Usage, Usage Minimum/Maximum) apply to the next Main item only; Global items (Usage Page, Logical range, Report Size/Count/ID) stay until changed. A field is unsigned only when both Logical Minimum and Maximum are ≥ 0 (HID 1.11 5.8).

Check your own descriptor with `hid_descriptor.py --file my_desc.c --boot-mouse`; `--make-mouse --buttons 3 --xy-bits 8 --wheel` gives a boot-compatible one.

### 7.4 Report IDs

- Use them when one interface carries several reports (mouse plus consumer keys, a vendor Feature report). Once one Report ID appears, every report carries an ID byte (HID 1.11 5.6); a descriptor with some reports before the first ID is broken. ID 0 is reserved.
- A report cannot span two top-level collections (HID 1.11 8.4): give each collection its own ID.
- Over BLE the ID travels in the Report Reference descriptor, not in the notification (section 8).

### 7.5 Polling interval and packet size

- Full speed: bInterval 1 = 1 ms; Windows uses powers of two up to 32 ms, so bInterval 10 gives 8 ms (Microsoft `USB_ENDPOINT_DESCRIPTOR`).
- High speed: bInterval 1 = 125 µs. Polling faster than the sensor's motion updates only sends empty reports; send only when something changed (HID 1.11 7.2.4 recommends an infinite idle rate for mice).
- A report longer than wMaxPacketSize is split over several transactions, ending with a short packet (HID 1.11 8.4). Keep mouse reports within one packet.

### 7.6 High-resolution scrolling (Resolution Multiplier)

HID Usage Tables 4.3.1 define Resolution Multiplier (Generic Desktop 0x48) as a Feature field the host writes. Effective multiplier = (value − Logical Minimum) × (Physical Maximum − Physical Minimum) / (Logical Maximum − Logical Minimum) + Physical Minimum. It applies to the controls in the same Logical collection (to all controls of the report when there is no Logical collection); without it the multiplier is 1. The device then reports that many counts per detent and the host divides by it.

Fragment, wheel only, multiplier 1 or 8 (checked with `hid_descriptor.py`; insert inside the Physical collection):

```text
A1 02        Collection (Logical)
09 48          Usage (Resolution Multiplier)
15 00 25 01    Logical Minimum (0), Logical Maximum (1)
35 01 45 08    Physical Minimum (1), Physical Maximum (8)   -> host writes 1 for x8
75 02 95 01    Report Size (2), Report Count (1)
B1 02          Feature (Data,Var,Abs)
35 00 45 00    Physical Minimum/Maximum back to 0 (common practice: physical = logical)
75 06 B1 01    6 padding bits
09 38          Usage (Wheel)
15 81 25 7F 75 08 81 06    Input, -127..127, 8 bits, relative
C0           End Collection
```

Start at multiplier 1 (one count per detent) until the host writes the Feature report (common practice), so hosts without support still scroll correctly. Host side: Windows uses WHEEL_DELTA = 120 per notch and lets finer wheels send smaller deltas; Linux reports REL_WHEEL_HI_RES where 120 units equal one detent.

### 7.7 Class requests

| Request | Code | wValue | Mouse firmware |
|---|---|---|---|
| GET_REPORT | 0x01 | high byte type (1 Input, 2 Output, 3 Feature), low byte report ID (0 if none) | Return the current input report or Feature values |
| GET_IDLE / SET_IDLE | 0x02 / 0x0A | idle rate in the high byte; 0 = indefinite | Mice: send on change only |
| GET_PROTOCOL / SET_PROTOCOL | 0x03 / 0x0B | 0 boot, 1 report | Switch the report format |
| SET_REPORT | 0x09 | as GET_REPORT | Resolution Multiplier, vendor settings (CPI) |

### 7.8 TinyUSB example (device side)

```c
#include "tusb.h"

#define REPORT_ID_MOUSE 1
static const uint8_t mouse_rd[] = { /* 73 bytes from hid_descriptor.py, section 7.3 */
    0x05, 0x01, 0x09, 0x02, 0xA1, 0x01, 0x85, 0x01, 0x09, 0x01, 0xA1, 0x00, 0x05, 0x09,
    0x19, 0x01, 0x29, 0x05, 0x15, 0x00, 0x25, 0x01, 0x95, 0x05, 0x75, 0x01, 0x81, 0x02,
    0x95, 0x01, 0x75, 0x03, 0x81, 0x01, 0x05, 0x01, 0x09, 0x30, 0x09, 0x31, 0x16, 0x01,
    0x80, 0x26, 0xFF, 0x7F, 0x75, 0x10, 0x95, 0x02, 0x81, 0x06, 0x09, 0x38, 0x15, 0x81,
    0x25, 0x7F, 0x75, 0x08, 0x95, 0x01, 0x81, 0x06, 0x05, 0x0C, 0x0A, 0x38, 0x02, 0x81,
    0x06, 0xC0, 0xC0 };

#define CFG_LEN (TUD_CONFIG_DESC_LEN + TUD_HID_DESC_LEN)
static const uint8_t cfg_desc[] = {
    TUD_CONFIG_DESCRIPTOR(1, 1, 0, CFG_LEN, TUSB_DESC_CONFIG_ATT_REMOTE_WAKEUP, 100),
    // interface 0, boot mouse, 8-byte endpoint 0x81, bInterval 1 (1 ms at full speed)
    TUD_HID_DESCRIPTOR(0, 0, HID_ITF_PROTOCOL_MOUSE, sizeof mouse_rd, 0x81, 8, 1),
};
uint8_t const *tud_descriptor_configuration_cb(uint8_t i) { (void)i; return cfg_desc; }
uint8_t const *tud_hid_descriptor_report_cb(uint8_t i)    { (void)i; return mouse_rd; }

static uint8_t protocol = HID_PROTOCOL_REPORT;           // report protocol after reset
void tud_hid_set_protocol_cb(uint8_t i, uint8_t p)       { (void)i; protocol = p; }
uint16_t tud_hid_get_report_cb(uint8_t i, uint8_t id, hid_report_type_t t,
                               uint8_t *buf, uint16_t len) { (void)i; (void)id; (void)t; (void)buf; (void)len; return 0; }
void tud_hid_set_report_cb(uint8_t i, uint8_t id, hid_report_type_t t,
                           uint8_t const *buf, uint16_t n) { (void)i; (void)id; (void)t; (void)buf; (void)n; }

static int32_t acc_x, acc_y;      // sensor deltas accumulated between reports
static int8_t  acc_wheel, acc_pan;
static uint8_t buttons, last_buttons;

static int32_t take(int32_t *acc, int32_t lim)            // clamp, keep the remainder
{
    int32_t v = *acc > lim ? lim : (*acc < -lim ? -lim : *acc);
    *acc -= v;
    return v;
}

void mouse_task(void)
{
    if (!acc_x && !acc_y && !acc_wheel && !acc_pan && buttons == last_buttons) return;
    if (tud_suspended()) { tud_remote_wakeup(); return; }  // a click wakes the host
    if (!tud_hid_ready()) return;
    if (protocol == HID_PROTOCOL_BOOT) {                  // 3 bytes, no report ID
        int8_t r[3] = { (int8_t)(buttons & 0x07), (int8_t)take(&acc_x, 127),
                        (int8_t)take(&acc_y, 127) };
        tud_hid_report(0, r, sizeof r);
    } else {
        int16_t x = (int16_t)take(&acc_x, 32767), y = (int16_t)take(&acc_y, 32767);
        uint8_t r[7] = { buttons, (uint8_t)x, (uint8_t)(x >> 8), (uint8_t)y, (uint8_t)(y >> 8),
                         (uint8_t)acc_wheel, (uint8_t)acc_pan };
        tud_hid_report(REPORT_ID_MOUSE, r, sizeof r);     // non-zero ID is sent as byte 0
    }
    acc_wheel = acc_pan = 0;                              // boot protocol has no wheel
    last_buttons = buttons;
}
```

`tud_hid_mouse_report()` takes `int8_t` X/Y, so 16-bit reports go through `tud_hid_report()`. In boot protocol the wheel is dropped; keep the boot path only for BIOS use.

## 8. Bluetooth LE HID over GATT (HOGP)

Roles: the mouse is the HID Device (GATT server, GAP peripheral); a PC or phone is the Report Host (it parses the Report Map); a BIOS-style host is a Boot Host. HOGP section 3 makes three services mandatory on the device and one optional:

| Service (UUID) | Characteristic (UUID) | Properties | Content |
|---|---|---|---|
| HID 0x1812 (primary) | Report Map 0x2A4B | Read | The USB report descriptor, at most 512 octets |
| | Report 0x2A4D (Input) | Read, Notify (Write optional) | Report value without the ID byte (as in Zephyr's HID sample), plus CCCD 0x2902 and Report Reference 0x2908 = {report ID, type 1 Input / 2 Output / 3 Feature} |
| | Boot Mouse Input Report 0x2A33 | Read, Notify (Write optional) per HIDS 2.9 (its table 2.1 differs) | Mandatory for mice; boot layout |
| | Protocol Mode 0x2A4E | Read, Write Without Response | 0 boot, 1 report (default, reset at each connection); required when boot mode is supported |
| | HID Information 0x2A4A | Read | bcdHID (2 octets), bCountryCode, Flags: bit 0 RemoteWake, bit 1 NormallyConnectable |
| | HID Control Point 0x2A4C | Write Without Response | 0 Suspend, 1 Exit Suspend |
| Battery 0x180F | Battery Level 0x2A19 | | Charge in percent |
| Device Information 0x180A | PnP ID 0x2A50 | | Vendor ID source, vendor ID, product ID, product version (unverified: the GATT Specification Supplement text returned ends before its PnP ID section); one DIS instance only |
| Scan Parameters 0x1813 (optional) | | | |

The HID Service sets no security of its own; HOGP section 6 adds the device's security requirements (unverified: section 6 is missing from the HTML text the fetch returns). Zephyr's HID sample requires an authenticated link (passkey) for the Report characteristic and its CCCD, or an encrypted link when authentication is turned off. Bond, so the host reconnects without pairing and the CCCD state survives (common practice). Advertise the HID service UUID, the local name and Appearance 0x03C2 (Mouse) (HOGP 3.1.3–3.1.5).

Connection parameters and the latency they give (computed: worst-case wait for a report is one interval; average half):

| Interval | Events/s | Notes |
|---|---|---|
| 7.5 ms | 133 | Core minimum before 6.2; hosts may refuse it |
| 11.25–15 ms | 89–67 | Apple's rules start at 15 ms (`iot-systems/references/ble.md` section 4) |
| 30–50 ms | 33–20 | Common host default; feels laggy for a mouse |

Several notifications fit in one connection event, so data rate is not the limit; latency is. After changing the Report Map, bonded hosts may keep a cached copy: re-pair (ZMK notes this) or send Service Changed (`iot-systems/references/ble.md` section 2).

Zephyr / nRF Connect SDK outline (Zephyr Bluetooth API names):

```c
#include <zephyr/bluetooth/gatt.h>

static const uint8_t report_map[] = { /* hid_descriptor.py output, max 512 bytes */ 0x05, 0x01 };
static const struct { uint16_t bcd_hid; uint8_t country; uint8_t flags; } __packed
    hid_info = { 0x0111, 0x00, 0x02 };                    // NormallyConnectable
static const struct { uint8_t id, type; } input_ref = { 1, 1 };   // report ID 1, Input

struct blob { const void *p; uint16_t n; };
static const struct blob info_b = { &hid_info, sizeof hid_info },
                         map_b  = { report_map, sizeof report_map },
                         ref_b  = { &input_ref, sizeof input_ref };

static ssize_t rd_blob(struct bt_conn *c, const struct bt_gatt_attr *a, void *buf,
                       uint16_t len, uint16_t off)
{
    const struct blob *b = a->user_data;
    return bt_gatt_attr_read(c, a, buf, len, off, b->p, b->n);
}

BT_GATT_SERVICE_DEFINE(hids_svc,
    BT_GATT_PRIMARY_SERVICE(BT_UUID_HIDS),
    BT_GATT_CHARACTERISTIC(BT_UUID_HIDS_INFO, BT_GATT_CHRC_READ, BT_GATT_PERM_READ,
                           rd_blob, NULL, (void *)&info_b),
    BT_GATT_CHARACTERISTIC(BT_UUID_HIDS_REPORT_MAP, BT_GATT_CHRC_READ, BT_GATT_PERM_READ,
                           rd_blob, NULL, (void *)&map_b),
    BT_GATT_CHARACTERISTIC(BT_UUID_HIDS_REPORT, BT_GATT_CHRC_READ | BT_GATT_CHRC_NOTIFY,
                           BT_GATT_PERM_READ_ENCRYPT, NULL, NULL, NULL),
    BT_GATT_CCC(NULL, BT_GATT_PERM_READ | BT_GATT_PERM_WRITE_ENCRYPT),
    BT_GATT_DESCRIPTOR(BT_UUID_HIDS_REPORT_REF, BT_GATT_PERM_READ, rd_blob, NULL,
                       (void *)&ref_b),
);
// Send: bt_gatt_notify(NULL, &hids_svc.attrs[5], report, len);  // report without the ID byte
```

Add the Protocol Mode, Control Point and Boot Mouse Input Report characteristics, the Battery and Device Information services (Zephyr has BAS and DIS modules; check the Kconfig names in your version), pairing callbacks, and a connection-parameter request after discovery. nRF Connect SDK also ships a HID Service library (HIDS) and a BLE mouse sample built on it, `samples/bluetooth/peripheral_hids_mouse`; start from those for products.

## 10. PS/2 mouse protocol (legacy, brief)

(unverified: IBM's PS/2 hardware reference is not published online; this summary is common practice.) The device generates the clock on two open-collector lines (clock, data) pulled up to 5 V. Each frame is a start bit (0), 8 data bits LSB first, an odd parity bit and a stop bit (1). The host inhibits the device by holding clock low and requests to send by pulling data low. A standard mouse sends 3-byte packets: buttons, sign and overflow bits, then X and Y as 9-bit two's complement with the sign bits in byte 0. New designs use USB; add PS/2 only for legacy hosts, with 5 V-tolerant open-drain I/O.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Works on Linux, not on Windows | Descriptor ambiguity (Logical Maximum sign, unaligned report, mixed report IDs) | `hid_descriptor.py` and fix every error and warning |
| No mouse in the BIOS or boot menu | No boot interface, SET_PROTOCOL ignored, report ID sent in boot mode | Subclass 1 / protocol 2, 3-byte report in boot protocol |
| Stuck at 125 Hz | bInterval 8 or more (or rounded down by Windows) | bInterval 1 at full speed |
| "8000 Hz" setting changes nothing | Full-speed device: one report per 1 ms frame | MCU with a high-speed PHY, bInterval 1 at high speed |
| BLE mouse feels laggy | Host chose a 30–50 ms interval | Request 7.5–15 ms after discovery; verify the parameters in a sniffer trace (`iot-systems/references/ble.md` section 10) |
| BLE host ignores a changed report map | Bonded host cached the old GATT table | Re-pair, or send Service Changed |
| USB does not enumerate | D+/D− swapped, external pull-up added, no crystal (RP2040) or CRS off (STM32F042) | Check the pair, remove the pull-up, fix the USB clock |

## Corrections to common advice

- **"Any USB microcontroller can poll at 8 kHz."** Full-speed USB schedules interrupt transfers in 1 ms frames, so bInterval 1 gives at most 1000 reports per second. High speed divides the frame into 8 microframes of 125 µs and bInterval 1 means every microframe (Microsoft `USB_ENDPOINT_DESCRIPTOR` table), so 8 kHz needs a high-speed PHY such as CH585, CH32V307, STM32F7x3 or nRF54LM20A.
- **"BLE mice report at 1000 Hz."** BLE carries reports in connection events, at least 7.5 ms apart (133 per second) unless both sides support Core 6.2 Shorter Connection Intervals (375 µs minimum, Bluetooth SIG). 1 kHz wireless mice use a proprietary 2.4 GHz link to a dongle.
- **"Windows polls at the bInterval you set."** At full speed Windows rounds down to a power of two: bInterval 10 gives 8 ms (Microsoft `USB_ENDPOINT_DESCRIPTOR`).
- **"A report must add up to whole bytes or the descriptor is invalid."** HID 1.11 8.4 says a report is always byte-aligned and padded with zero bits when needed. Declaring the padding as a constant field is still good practice, so every parser agrees; `hid_descriptor.py` warns about implicit padding.
- **"0x25 0xFF means Logical Maximum 255."** A field is unsigned only when both Logical Minimum and Maximum are ≥ 0 (HID 1.11 5.8); a parser that sign-extends the one-byte item reads −1. Write 255 as 0x26 0xFF 0x00 (common practice).
- **"A 3-byte boot report is all a mouse needs."** The boot report has no wheel. Hosts with a HID driver use report protocol and the report descriptor; boot protocol exists for BIOS-level hosts (HID 1.11 appendix B).

## Sources

- https://www.usb.org/sites/default/files/hid1_11.pdf — sections 4, 5.6, 5.8, 6.2.2, 7.2, 8.4, appendix B
- https://usb.org/sites/default/files/hut1_5.pdf — usage page and Generic Desktop IDs
- https://usb.org/sites/default/files/documents/hut1_12v2.pdf — Resolution Multiplier (4.3.1)
- https://raw.githubusercontent.com/hathach/tinyusb/master/src/class/hid/hid.h — Consumer and LED usage values, request codes
- https://raw.githubusercontent.com/hathach/tinyusb/master/src/class/hid/hid_device.h
- https://raw.githubusercontent.com/hathach/tinyusb/master/src/device/usbd.h
- https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/usbspec/ns-usbspec-_usb_endpoint_descriptor
- https://learn.microsoft.com/en-us/windows/win32/inputdev/wm-mousewheel
- https://docs.kernel.org/input/event-codes.html
- https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/HOGP_v1.0/out/en/index-en.html — sections 2–4 (sections 5–6 not readable)
- https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/hids_v1-0_1765320236/HIDS_v1.0/out/en/index-en.html
- https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Assigned_Numbers/out/en/Assigned_Numbers.pdf — Appearance values
- https://www.bluetooth.com/bluetooth-core-6-2-feature-overview
- https://docs.zephyrproject.org/apidoc/latest/group__bt__uuid.html — GATT UUID values
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/samples/bluetooth/peripheral_hids_mouse/README.rst — nRF Connect SDK HIDS mouse sample
- https://docs.zephyrproject.org/latest/samples/bluetooth/peripheral_hids/README.html
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/samples/bluetooth/peripheral_hids/src/hog.c
