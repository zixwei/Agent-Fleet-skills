# Tickets: 24 V I/O module for a conveyor (example)

An invented project that shows the ticket files in the middle of the work; the numbers in the results are for
illustration. Start from the `din-io-24v` template of `kicad-generator`.

Goal: ten assembled DIN-rail modules with 8 inputs, 4 outputs of 0.5 A and Modbus RTU on RS-485, tested on the
client's conveyor.

One Markdown file per ticket, named by its number. `tickets.py list` shows the state, `tickets.py ready` what can start now,
`tickets.py plan` the waiting time that nothing shortens.

## Not yet specified

- Production test jig: which nets to probe depends on the faults seen at the first power-up (ticket 10).
- CE marking route: the client has not named the markets yet (asked together with ticket 02).

## Out of scope

- Cloud dashboard: a later project; this module only talks Modbus.
