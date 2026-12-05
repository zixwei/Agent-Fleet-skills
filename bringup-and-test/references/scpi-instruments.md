# SCPI instruments

`scripts/scpi.py` talks to bench supplies, multimeters and electronic loads that understand SCPI (Standard Commands for Programmable Instruments). It needs no driver for network and Linux USB instruments; pyvisa and pyserial are optional.

## Connections

| Connection | When | Notes |
|---|---|---|
| `tcp://HOST[:PORT]` | LXI / LAN instruments | raw SCPI socket; port 5025 when not given (the usual SCPI-raw port; check the instrument's LAN settings) |
| `usbtmc:///dev/usbtmc0` | USB instruments on Linux | the kernel's usbtmc driver; give your user access to the device file (udev rule) instead of running as root |
| `serial:///dev/ttyUSB0?baud=9600` | RS-232 or USB-serial | needs pyserial; set the baud rate as the instrument is set |
| `visa://RESOURCE` | anything a VISA library reaches (GPIB, USB, LAN) | needs pyvisa and a backend (pyvisa-py, or a vendor VISA) |
| `sim://` | tests and dry runs | answers from the `SCPI_SIM` environment variable (JSON map query -> value) |

`scpi.py idn CONN` sends `*IDN?` and `SYST:ERR?`: run it first to see the instrument answer.

## Commands used

IEEE 488.2 common commands and SCPI-1999:

| Purpose | Command |
|---|---|
| identify, error queue | `*IDN?`, `SYST:ERR?` |
| select a supply channel | `INST:NSEL n` |
| set voltage / current limit | `VOLT v`, `CURR a` |
| output on / off | `OUTP ON`, `OUTP OFF` |
| read back the supply | `MEAS:VOLT:DC?`, `MEAS:CURR:DC?` |
| meter readings | `MEAS:VOLT:DC?`, `MEAS:CURR:DC?`, `MEAS:RES?`, `MEAS:VOLT:AC?` |

Many instruments accept these; some use their own forms (channel prefixes, `APPL` commands). For those, write a profile JSON with the commands from the instrument's programming manual and pass it with `--profile`:

```json
{"select": "", "volt": "CH{ch}:VOLT {v}", "curr": "CH{ch}:CURR {a}", "on": "OUTP CH{ch},ON", "off": "OUTP CH{ch},OFF",
 "meas_volt": "MEAS:VOLT? CH{ch}", "meas_curr": "MEAS:CURR? CH{ch}"}
```

The example shows the shape only: take every command from your manual.

## Safety

- `scpi.py` sends nothing that changes an instrument (voltage, current, output) without `--yes` or a typed confirmation, and `run` switches the supply off when it ends, stops on a failure, or is interrupted.
- Set the current limit before switching the output on; on a supply with over-voltage and over-current protection, set those too (front panel or manual commands).
- Remote control does not replace looking at the board: keep the first power-up of a new design at the bench with your eyes on the current reading.

## Measuring a checklist

```sh
python3 scripts/scpi.py run bringup/bringup_checklist.csv --psu tcp://192.168.1.50 --dmm usbtmc:///dev/usbtmc0
```

For each row: `PSU:SET v a` sets the supply and switches it on (after confirmation), `PSU:MEAS:CURR?` reads its current, `DMM:MEAS:...` waits for Enter while you place the probes and reads the meter; rows without a query ask for a value or pass / fail. The results go to `<checklist>_results.csv` with pass / fail against the min / max columns.
