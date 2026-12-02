---
name: wifi-rocket
description: Use when diagnosing slow Wi-Fi, high latency, packet loss, jitter, video call freezes, bufferbloat, DNS lag, weak signal, channel congestion, or home network bottlenecks, or when optimizing router wireless settings and benchmarking before vs. after network performance.
license: MIT
---

# Wi-Fi Rocket

## Overview

Wi-Fi Rocket diagnoses real Wi-Fi, RF, DNS, and WAN bottlenecks through a strict 4-stage sequential benchmark, prescribes evidence-backed local and router fixes (zero placebo OS tweaks), and verifies the improvement with an identical Before vs. After benchmark comparison table.

**Core principle:** Measure unloaded RF, routing, and DNS before generating throughput load, fix the physical/MAC/resolver root cause, and prove the gain with a post-change sequential benchmark.

**Violating the letter of the rules is violating the spirit of the rules.**

## The Iron Rules

1. **STRICT SEQUENTIAL EXECUTION (NO PARALLEL LOAD):** Never run `ping`, `ping6`, `traceroute`, or `dig` in parallel with `networkQuality` or download/upload speed tests. Throughput tests intentionally saturate queues; running latency checks concurrently measures self-induced bufferbloat instead of idle RF or ISP latency.
2. **NO PLACEBO OS TWEAKS:** Never recommend or apply `sysctl net.inet.tcp.*` buffer hacks, blind MTU changes, ARP cache flushes, or permanent `awdl0` disablement.
3. **NEVER BLINDLY SET `1.1.1.1` WITHOUT AN ECS GEO-ROUTING CHECK:** Cloudflare `1.1.1.1` omits EDNS Client Subnet (ECS). On many ISPs (e.g., Reliance Jio, regional fiber/FWA carriers), `1.1.1.1` routes CDN traffic (`mensura.cdn-apple.com`) to a foreign country, cutting throughput by 3x-5x. Always compare CDN edge IPs returned by `1.1.1.1`, `8.8.8.8` (ECS-enabled), and the router before changing DNS.
4. **MANDATORY BEFORE VS. AFTER BENCHMARK:** Never close out after suggesting or applying fixes without re-running the exact 4-stage sequential benchmark (or explicitly prompting the user to trigger the After run once router changes are saved) and outputting the Before vs. After comparison table.

## When to Use

- Wi-Fi downloads or uploads feel slow, inconsistent, or stall on single-stream transfers
- Video calls (Zoom, Meet, Teams) or gaming suffer from latency spikes, jitter, or packet loss
- Client is stuck on 2.4 GHz (`20 MHz`) despite having a dual-band 5 GHz / 6 GHz Wi-Fi 6/6E/7 router
- Suspected neighbor channel congestion, repeater interference, DNS lag, or router bufferbloat (`Low` RPM responsiveness)

```dot
digraph wifi_decision {
    "Run Stages 1 -> 2 -> 3 -> 4 sequentially" [shape=box];
    "1.1.1.1 CDN subnet != 8.8.8.8 & ISP subnet?" [shape=diamond];
    "Use 8.8.8.8 (ECS) primary, never 1.1.1.1" [shape=box];
    "Use fastest uncached resolver" [shape=box];
    "Same SSID on 2.4 & 5 GHz with >=15 dB gap?" [shape=diamond];
    "Split 5 GHz SSID or remove 2.4 GHz repeater / obstacle" [shape=box];
    "Lock cleanest Ch (1/6/11 @ 20MHz; UNII-1/3 @ 80MHz)" [shape=box];
    "Re-run Stages 1-4 -> Before vs. After Table" [shape=box];

    "Run Stages 1 -> 2 -> 3 -> 4 sequentially" -> "1.1.1.1 CDN subnet != 8.8.8.8 & ISP subnet?";
    "1.1.1.1 CDN subnet != 8.8.8.8 & ISP subnet?" -> "Use 8.8.8.8 (ECS) primary, never 1.1.1.1" [label="yes"];
    "1.1.1.1 CDN subnet != 8.8.8.8 & ISP subnet?" -> "Use fastest uncached resolver" [label="no"];
    "Use 8.8.8.8 (ECS) primary, never 1.1.1.1" -> "Same SSID on 2.4 & 5 GHz with >=15 dB gap?";
    "Use fastest uncached resolver" -> "Same SSID on 2.4 & 5 GHz with >=15 dB gap?";
    "Same SSID on 2.4 & 5 GHz with >=15 dB gap?" -> "Split 5 GHz SSID or remove 2.4 GHz repeater / obstacle" [label="yes"];
    "Same SSID on 2.4 & 5 GHz with >=15 dB gap?" -> "Lock cleanest Ch (1/6/11 @ 20MHz; UNII-1/3 @ 80MHz)" [label="no"];
    "Split 5 GHz SSID or remove 2.4 GHz repeater / obstacle" -> "Lock cleanest Ch (1/6/11 @ 20MHz; UNII-1/3 @ 80MHz)";
    "Lock cleanest Ch (1/6/11 @ 20MHz; UNII-1/3 @ 80MHz)" -> "Re-run Stages 1-4 -> Before vs. After Table";
}
```

## Quick Reference: 4 Sequential Diagnostic Stages

You can run the bundled zero-dependency runner (`python3 scripts/wifi_rocket.py --stage all --out /tmp/wifi-before.json`) or run each stage sequentially via shell commands. For Linux and Windows command equivalents and ISP ONT/FWA signal thresholds, read [references/router-tuning-and-platforms.md](references/router-tuning-and-platforms.md).

| Stage | Goal | Key Metrics Required | Critical Platform Rule (macOS 14.4 / 15 / 26+) |
| :--- | :--- | :--- | :--- |
| **1. Wi-Fi Link & RF Scan** | Active PHY/band/width, SNR, MAC retry ratio, neighbor AP count per channel | PHY (`802.11ac/ax/be`), band, channel, width (`20/40/80/160 MHz`), RSSI/Noise/SNR, TxRate/MCS, OS `Ierrs/Oerrs`, 802.11 `txRetrans`/`cca`, all nearby BSSIDs, owned saved SSIDs | **Never hardcode `en0`** (Mac mini/Studio use `en1` for Wi-Fi) and **never use removed `airport -I/-s` or `sudo wdutil`**. Use Swift `CoreWLAN` + `airportd` `LQM:` logs. |
| **2. Idle Hop-by-Hop Latency & State** | Separate Wi-Fi Hop-1 loss/jitter from ISP WAN latency while idle | 30-pkt gateway ping, 30-pkt `1.1.1.1` ping, 30-pkt IPv6 ping (`2606:4700:4700::1111`), 5-hop `traceroute` (+ `traceroute6` if IPv6/464XLAT), `nettop` hogs, VPN/proxy, roam logs | Run **30 packets (`-i 0.2 -c 30`)** per target while link is idle. Do not cut to 10 packets or run during downloads. |
| **3. Uncached DNS & ECS Check** | Compare recursive lookup speed and verify CDN geo-locality | Active resolvers (`scutil --dns`, including router IPv6 RDNSS), uncached `min/avg/median/max` ms across 5 zones, CDN edge IPs (`mensura.cdn-apple.com`) | Query **unique uncached subdomains** (`uncached-<uuid>.<zone>`), never cached `google.com`. Always check if `1.1.1.1` misroutes CDN subnet vs `8.8.8.8` / router. |
| **4. Throughput & Bufferbloat** | Measure multi-flow capacity, single-stream TCP speed, and loaded RPM | `networkQuality -v` (downlink, uplink, idle ms/RPM, loaded ms/RPM, ECN/L4S) + single-stream HTTP download/upload (`speed.cloudflare.com`) | Run **last and alone**. Pair 16-flow `networkQuality -v` with 1-flow HTTP transfer to catch single-stream TCP retry stalls. |

---

## Stage-by-Stage Execution Recipe (macOS)

### Stage 1: Wi-Fi Link, 802.11 MAC Retries (`LQM`), Saved Networks & Live RF Scan

Run Stage 1 first:

```zsh
# 1. Dynamically detect Wi-Fi interface (en1 on Mac mini/Studio/iMac, en0 on MacBooks)
WIFI_IF=$(/usr/sbin/networksetup -listallhardwareports | awk '/Wi-Fi|AirPort/{getline; print $2}')
echo "Wi-Fi Interface: $WIFI_IF"

# 2. Interface IP/DHCP/IPv6 RDNSS summary, OS packet errors, and saved preferred networks
/sbin/ifconfig "$WIFI_IF"
/usr/sbin/netstat -I "$WIFI_IF" -b
/usr/sbin/ipconfig getsummary "$WIFI_IF"
/usr/sbin/networksetup -listpreferredwirelessnetworks "$WIFI_IF" | head -n 25
/usr/sbin/system_profiler SPAirPortDataType | grep -A 25 "Current Network Information:"

# 3. Rootless CoreWLAN live active link + unredacted nearby BSSID channel/width/RSSI scan
swift -e '
import CoreWLAN
if let iface = CWWiFiClient.shared().interface() {
    let ch = iface.wlanChannel()
    print("Active Interface: \(iface.interfaceName ?? "unknown") | SSID: \(iface.ssid() ?? "<redacted>")")
    print("Active Channel: \(ch?.channelNumber ?? 0) | Band: \(ch?.channelBand.rawValue ?? 0) (1=2.4GHz,2=5GHz,3=6GHz) | Width: \(ch?.channelWidth.rawValue ?? 0) (1=20MHz,2=40MHz,3=80MHz,4=160MHz)")
    print("RSSI: \(iface.rssiValue()) dBm | Noise: \(iface.noiseMeasurement()) dBm | TxRate: \(iface.transmitRate()) Mbps | PHY: \(iface.activePHYMode().rawValue)")
    if let nets = try? iface.scanForNetworks(withName: nil) {
        print("Scanned \(nets.count) BSSIDs:")
        for (i, n) in nets.sorted(by: { $0.rssiValue > $1.rssiValue }).enumerated() {
            let c = n.wlanChannel
            print("  [\(i+1)] ch=\(c?.channelNumber ?? 0) band=\(c?.channelBand.rawValue ?? 0) width=\(c?.channelWidth.rawValue ?? 0) rssi=\(n.rssiValue)dBm ssid=\(n.ssid ?? "<redacted>")")
        }
    }
}
'

# 4. Rootless 802.11 MAC-layer telemetry (per-antenna RSSI, SNR, CCA %, txRetrans, txFallbackRate)
/usr/bin/log show --predicate 'process == "airportd" AND eventMessage CONTAINS "LQM:"' --last 5m --style compact | tail -n 10
```

**Why `airportd` `LQM:` logs are mandatory:** `netstat -I "$WIFI_IF" -b` only reports kernel driver `Ierrs/Oerrs` (almost always `0`). Wireless interference shows up in `airportd` LQM as high `txRetrans` (`>15%` of `txFrames`), low `txFallbackRate`, and elevated `cca` / `ccaOtherTotal`.

---

### Stage 2: Hop-by-Hop Idle Latency & Local State (30 Packets Sequential)

Wait for Stage 1 to finish, then run Stage 2 while the network is completely unloaded:

```zsh
WIFI_IF=$(/usr/sbin/networksetup -listallhardwareports | awk '/Wi-Fi|AirPort/{getline; print $2}')
GW=$(/usr/sbin/ipconfig getoption "$WIFI_IF" router)
[ -z "$GW" ] && GW=$(/sbin/route -n get default | awk '/gateway:/{print $2}')

echo "=== 1. GATEWAY PING ($GW, 30 packets) ==="
/sbin/ping -i 0.2 -c 30 "$GW" | tail -n 5

echo "=== 2. WAN IPv4 PING (1.1.1.1, 30 packets) ==="
/sbin/ping -i 0.2 -c 30 1.1.1.1 | tail -n 5

echo "=== 3. WAN IPv6 PING (2606:4700:4700::1111, 30 packets) ==="
/sbin/ping6 -i 0.2 -c 30 2606:4700:4700::1111 2>/dev/null | tail -n 5 || echo "IPv6 inactive"

echo "=== 4. 5-HOP TRACEROUTE (IPv4 & IPv6) ==="
/usr/sbin/traceroute -n -m 5 -w 2 -q 3 1.1.1.1
/usr/sbin/traceroute6 -n -m 5 -w 2 -q 3 2606:4700:4700::1111 2>/dev/null || true

echo "=== 5. PROXIES, VPNs, LIVE BANDWIDTH RATE & TOP PROCESSES ==="
/usr/sbin/scutil --proxy
/usr/sbin/scutil --nwi
/usr/bin/nettop -P -L 1 -n -J bytes_in,bytes_out 2>/dev/null | awk -F',' 'NR==1 || ($2+0 > 0 || $3+0 > 0) {print $1, "in=" $2, "out=" $3}' | sort -t= -k2 -nr | head -n 12

echo "=== 6. RECENT WI-FI ROAM / DISCONNECT EVENTS (LAST 2H) ==="
/usr/bin/log show --predicate 'process == "airportd" AND (eventMessage CONTAINS[c] "roam" OR eventMessage CONTAINS[c] "link down" OR eventMessage CONTAINS[c] "deauth" OR eventMessage CONTAINS[c] "disassoc")' --last 2h --style compact | tail -n 20
```

---

### Stage 3: Uncached DNS Latency & EDNS Client Subnet (ECS) Geo-Routing Check

Wait for Stage 2 to finish, then benchmark uncached recursive resolution and CDN edge geo-routing:

```zsh
/usr/sbin/scutil --dns | head -n 30

python3 -c '
import subprocess, uuid, statistics, re

scutil = subprocess.run(["/usr/sbin/scutil", "--dns"], capture_output=True, text=True).stdout
active_dns = re.findall(r"nameserver\[\d+\]\s*:\s*(\S+)", scutil)[:2]
route = subprocess.run(["/sbin/route", "-n", "get", "default"], capture_output=True, text=True).stdout
gw_m = re.search(r"gateway:\s*(\S+)", route)
gw = [gw_m.group(1)] if gw_m else []
resolvers = []
for r in active_dns + gw + ["1.1.1.1", "8.8.8.8"]:
    if r and r not in [x[1] for x in resolvers]:
        resolvers.append((f"Resolver ({r})", r))

zones = ["wikipedia.org", "github.com", "apple.com", "mozilla.org", "ietf.org"]
for label, srv in resolvers:
    times = []
    for z in zones:
        q = f"uncached-{uuid.uuid4().hex[:10]}.{z}"
        out = subprocess.run(["dig", f"@{srv}", q, "A", "+tries=1", "+time=2", "+stats"], capture_output=True, text=True).stdout
        for line in out.splitlines():
            if "Query time:" in line:
                times.append(int(line.split("Query time:")[1].split()[0]))
    cdn = subprocess.run(["dig", f"@{srv}", "mensura.cdn-apple.com", "+short", "+tries=1", "+time=2"], capture_output=True, text=True).stdout.strip().splitlines()
    cdn_ips = [ip for ip in cdn if re.match(r"^\d+\.\d+\.\d+\.\d+$", ip)]
    if times:
        print(f"{label}: samples={times} ms | min={min(times)} ms, avg={statistics.mean(times):.1f} ms, median={statistics.median(times):.1f} ms, max={max(times)} ms | CDN={cdn_ips[:2]}")
    else:
        print(f"{label}: TIMEOUT/FAILED | CDN={cdn_ips[:2]}")
'
```

---

### Stage 4: Throughput & Bufferbloat Under Load (Multi-Flow + Single-Stream)

Run Stage 4 **last and alone**:

```zsh
# 1. Multi-flow capacity, idle latency, loaded latency / responsiveness (RPM), and ECN/L4S status
/usr/bin/networkQuality -v

# 2. Single-stream HTTP download & upload test (exposes TCP packet-loss stalls masked by 16 parallel flows)
python3 -c '
import time, urllib.request

url_down = "https://speed.cloudflare.com/__down?bytes=25000000"
req = urllib.request.Request(url_down, headers={"User-Agent": "Mozilla/5.0"})
t0 = time.perf_counter()
with urllib.request.urlopen(req, timeout=25) as resp:
    data = resp.read()
dt = time.perf_counter() - t0
print(f"Single-Stream Download: {(len(data)*8)/(dt*1e6):.2f} Mbps ({len(data)/1e6:.1f} MB in {dt:.2f}s)")

url_up = "https://speed.cloudflare.com/__up"
payload = b"0" * 10000000
req_up = urllib.request.Request(url_up, data=payload, headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/octet-stream"}, method="POST")
t1 = time.perf_counter()
with urllib.request.urlopen(req_up, timeout=25) as resp:
    _ = resp.read()
dt_up = time.perf_counter() - t1
print(f"Single-Stream Upload:   {(len(payload)*8)/(dt_up*1e6):.2f} Mbps ({len(payload)/1e6:.1f} MB in {dt_up:.2f}s)")
'
```

---

## Required Output Contract

After completing Stages 1-4, present your report with these exact four sections in order:

### 1. Concise Baseline Summary Table
Report the exact measured values for:
- **Wi-Fi Link & RF:** Interface, SSID, PHY mode (`802.11ac/ax/be`), band, channel, width (`20/40/80/160 MHz`), RSSI / Noise / SNR (plus per-antenna RSSI), TxRate / MCS / `txFallbackRate`, OS `Ierrs/Oerrs`, 802.11 LQM `txRetrans` retry ratio and `cca%`, and a table of all scanned BSSIDs showing channel overlap.
- **Idle Latency & Routing:** Gateway 30-pkt loss & `min/avg/max/stddev`, `1.1.1.1` 30-pkt loss & `min/avg/max/stddev`, IPv6 30-pkt loss & `min/avg/max/stddev`, 5-hop traceroute summary, active bandwidth hogs / VPNs / proxies / recent roam events.
- **Uncached DNS & ECS Geo-Routing:** Current active resolvers (including IPv6 RDNSS), uncached `min/avg/median/max` ms per resolver, and CDN edge IP comparison (`mensura.cdn-apple.com`).
- **Throughput & Bufferbloat:** `networkQuality -v` downlink, uplink, idle latency (ms & RPM), loaded responsiveness (rating, ms & RPM, HTTP loaded ms), ECN/L4S status, test endpoint, and single-stream HTTP download/upload Mbps.

### 2. Top Real Bottlenecks Ranked by Impact
Rank only verified bottlenecks backed by measurements:
- **Smart Connect / 2.4 GHz Band-Steering Trap:** Client stuck on 2.4 GHz (`20 MHz`) when the router's 5 GHz radio is `>=15 dB` weaker (`< -72 dBm`) under a merged SSID.
- **Rogue 40 MHz 2.4 GHz Extender / Co-Channel Interference:** An owned or neighbor 2.4 GHz AP using `40 MHz` width (or intermediate channels `2-5`, `7-10`) spiking `ccaOtherTotal` and `txRetrans` (`>25%` MAC frame retries).
- **DNS Relay Lag or ECS Geo-Routing Penalty:** Slow router DNS forwarder (`>100 ms` uncached median) or `1.1.1.1` routing CDN traffic out-of-region due to missing EDNS Client Subnet (ECS).
- **Bufferbloat (`Low` RPM / Loaded Latency `> 500 ms`):** Airtime queue saturation on 2.4 GHz or unmanaged WAN uplink/downlink FIFO queue lacking SQM (`CAKE` / `FQ-CoDel`).

### 3. Safe Local Quick Wins vs. Router / Modem Fixes
- **Safe Local Quick Wins (offer to apply immediately via `networksetup -setdnsservers Wi-Fi ...` + `dscacheutil -flushcache`):**
  - Set fastest DNS order **only after verifying ECS CDN geo-locality** (prefer `8.8.8.8 8.8.4.4 2001:4860:4860::8888 2001:4860:4860::8844 <router-ip>` when `1.1.1.1` misroutes CDNs; otherwise `1.1.1.1 8.8.8.8 ...`).
  - Turn off or reconfigure any user-owned 2.4 GHz repeater identified in `networksetup -listpreferredwirelessnetworks` that is blasting `40 MHz` on 2.4 GHz near the client.
- **Router / Modem Fixes:**
  - **5 / 6 GHz:** Unlock `80 MHz` (or `160 MHz` only if DFS is clean), enable Wi-Fi 6 (`802.11ax`), `OFDMA`, and `WMM`, and split the 5 GHz SSID (`<SSID>_5G`) or disable Band Steering / Smart Connect if the client is trapped on 2.4 GHz.
  - **Exact Cleanest Channels from Local Scan:** Specify the exact cleanest **5 GHz** channel (`UNII-1` `36-48` or `UNII-3` `149-161`) and **2.4 GHz** channel (**`1`, `6`, or `11` only at `20 MHz` width**).
  - **Airtime & WAN Health:** Disable unused guest/virtual SSIDs, check fiber ONT optical RX power (`-8` to `-25 dBm`), 5G FWA RSRP/SINR (`> -95 dBm`, `> 15 dB`), or DOCSIS SNR/uncorrectables, and enable SQM (`CAKE` / `FQ-CoDel`) at 85-90% of line rate for bufferbloat.

### 4. Ask for Router Model or Wireless Settings Screenshot & Run the Post-Change Benchmark
- Ask the user for their **exact router model** (or a screenshot/paste of their router's **Wireless Settings** page) to provide exact click-by-click settings (accounting for ISP TR-069 locked UIs or companion apps).
- Once any local or router change is applied, **re-run the exact same 4-stage sequential benchmark** and output the **Before vs. After comparison table** (`python3 scripts/wifi_rocket.py --compare /tmp/wifi-before.json /tmp/wifi-after.json`):

```markdown
| Metric | Before | After | Delta |
| :--- | :--- | :--- | :--- |
| **Wi-Fi Band / Channel / Width** | `2.4GHz Ch 1 (20 MHz)` | `...` | **...** |
| **Signal / Noise (SNR)** | `-56 / -97 dBm (41 dB)` | `...` | **...** |
| **802.11 CCA / MAC Retry Ratio** | `CCA 13.0% / Retries 72.7%` | `...` | **...** |
| **Gateway Ping (30 pkts)** | `3.3% loss (3.48 ms avg)` | `...` | **...** |
| **WAN Ping 1.1.1.1 (30 pkts)** | `0.0% loss (54.3 ms avg)` | `...` | **...** |
| **Active Uncached DNS Median** | `112.0 ms` | `...` | **...** |
| **Single-Stream Download** | `6.12 Mbps` | `...` | **...** |
| **Multi-Flow Downlink (`networkQuality`)** | `9.30 Mbps` | `...` | **...** |
| **Multi-Flow Uplink (`networkQuality`)** | `11.24 Mbps` | `...` | **...** |
| **Loaded Responsiveness (Bufferbloat)** | `27 RPM (2,176 ms)` | `...` | **...** |
```

---

## Common Mistakes & Rationalizations to Reject

| Excuse / Temptation | Reality |
| :--- | :--- |
| "User is in a rush, I'll run `ping` and `networkQuality` in parallel to save 15 seconds" | `networkQuality` saturates the link and inflates ping RTT by 500-2,000 ms, destroying your idle Wi-Fi vs. WAN baseline. Always run sequentially. |
| "I'll cut the 30-packet pings down to 5 or 10 packets" | Intermittent Wi-Fi MAC retry loss (e.g., 3.3% gateway loss = 1 drop in 30 packets) disappears in 5-10 packet samples. Run all 30 packets (`-i 0.2 -c 30` takes only 6 seconds). |
| "I'll check `en0` or run `/System/.../airport -I` or `sudo wdutil info`" | `en0` is Ethernet on Mac mini/Studio/iMac (`en1` is Wi-Fi). Apple removed `airport` in macOS 14.4+, and `sudo wdutil` blocks on root password. Use `networksetup -listallhardwareports`, Swift `CoreWLAN`, and rootless `airportd` `LQM:` logs. |
| "`netstat -I en1 -b` shows `0 Ierrs / 0 Oerrs`, so the Wi-Fi link has zero packet errors" | `netstat` only counts OS driver drops. 802.11 MAC-layer collisions appear in `airportd` `LQM:` logs (`txRetrans`, `txFallbackRate`, `ccaOtherTotal`). |
| "I'll benchmark DNS by running `dig @1.1.1.1 apple.com google.com`" | Top-level domains are cached in every resolver's RAM (1-5 ms cache hit), hiding 150-400 ms recursive forwarding delays. Always query `uncached-<uuid>.<zone>`. |
| "DNS doesn't affect download speed, so switching to `1.1.1.1` is always safe" | `1.1.1.1` disables EDNS Client Subnet (ECS). On ISPs like Reliance Jio, `1.1.1.1` routes Apple/CDN traffic to Singapore instead of India, dropping throughput from 51.9 Mbps to 9.3 Mbps. Check CDN edge IPs first. |
| "2.4 GHz signal is strong (-52 dBm), so setting 2.4 GHz width to 40 MHz will double speed" | 40 MHz on 2.4 GHz spans 7 channels (two-thirds of the entire 2.4 GHz band), colliding with neighbors and self-repeaters. Keep 2.4 GHz strictly at **20 MHz** on **Channel 1, 6, or 11**. |
| "The user is tired / wants to wrap up, so we can skip the post-change 45s benchmark" | Unverified network changes regularly introduce regressions (like the `1.1.1.1` ECS drop). Never mark complete without the post-change sequential benchmark or explicit scheduling of the After run. |

## Red Flags - STOP Immediately

- About to run `ping` or `dig` concurrently with `networkQuality` or an HTTP speed test
- Hardcoding `en0` without running `networksetup -listallhardwareports`
- Invoking `/System/Library/PrivateFrameworks/Apple80211.framework/.../airport` or `sudo wdutil`
- Benchmarking DNS with static/cached domain names instead of `uncached-<uuid>.<domain>`
- Recommending or setting `1.1.1.1` without comparing `dig @1.1.1.1 mensura.cdn-apple.com +short` vs `dig @8.8.8.8 mensura.cdn-apple.com +short`
- Recommending `sysctl net.inet.tcp.*` tweaks or `40 MHz` channel width on 2.4 GHz
- Finishing after a fix without running (or prompting to run) the identical 4-stage sequential After benchmark and outputting the Before vs. After comparison table
