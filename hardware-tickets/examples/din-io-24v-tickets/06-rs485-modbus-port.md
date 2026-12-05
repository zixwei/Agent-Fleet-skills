# 06: RS-485 Modbus port, end to end

Kind: agent
Status: todo
Blocked by: 01
Skill: interfaces-and-protocols
Rev: A

## Outcome

The module answers Modbus RTU requests at 115200 baud on a 100 m bus with 32 nodes, with termination and fail-safe
bias that can be switched off for a module in the middle of the bus.

## Check

- [ ] `rs485_bus.py`: margin ok for 32 nodes, 100 m, 115200 baud
- [ ] `uart_baud.py`: baud error inside the receiver limit for the MCU clock
- [ ] firmware host tests for the frame parser and the CRC pass
- [ ] build: ERC 0, DRC 0, parity 0

## Notes

Spec section 4.

## Result
