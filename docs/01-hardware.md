# 01 — Hardware and service interfaces

## Board

- A-board: main board, SoC, NAND, EEPROM, tuner, USB, Ethernet, CI slot.
- P-board: power supply, LED driver, main input.
- K-board: IR receiver, power/timer LED, C.A.T.S.

## Main components

| Ref | Part | Role |
|---|---|---|
| IC8000 | `MN2WS0275PBS` | PEAKS-sLD8A SoC |
| IC8900 | `TC58NVG2S0HTAI0B4H` | NAND flash, 4 Gbit (512 MiB) |
| IC89 | STM EEPROM | standby/STM data |
| IC8200/IC8201 | DDR3 | main memory |
| TU6705 | `J3ACAAC00011` | DVB-T2/T/C tuner |
| IC6800 | DVB-T2/T/C demodulator | front-end |
| WiFi dongle | `N5HBZ0000114` | 802.11a/b/g/n |

## Power and test points

The service manual lists A-board rails:

| Rail | Test point | Nominal |
|---|---|---|
| PNL12V | TP4097 | 12.1 V ±0.8 V |
| SUB3.3V | TP5400 | 3.32 V ±0.165 V |
| SUB1.1V | TP8100 | 1.2 V ±0.06 V |
| SUB1.5V | TP8101 | 1.52 V ±0.05 V |
| SUB5V | TP5420 | 5.0 V ±0.25 V |
| HDMI3.3V | TP8000 | 3.3 V ±0.16 V |
| STB3.3V | TP5002 | 3.14–3.46 V |
| STB5V | TP5200 | 4.9–5.4 V |
| SUB9V | TP5004 | 9.0 V ±0.25 V |
| TU_1.8V | TP5705 | 1.8 V ±0.16 V |
| FE_1.2/1.1V | TP5706 | 1.14 V ±0.07 V |

Do not probe a live board with an uninsulated tool. The P-board has hot-side PFC and high voltage.

## Console / UART

The A-board schematic exposes SoC nets:

- `P_TXD1`
- `P_RXD1`
- `P_TXOP`
- `P_RXIN`

These are UART-like names, but **no service UART connector is documented**. The schematic page that shows USB/Ethernet/SD switching does not show a dedicated console jack. Several nearby test points (`TP8452`, `TP8454`, `TP8600`–`TP8603`, etc.) are not proven to be UART; some are near USB/Ethernet.

A safe researcher would:

1. obtain a clear board photo and the exact schematic page;
2. identify the net-to-test-point mapping;
3. verify 3.3 V logic and ground;
4. use a USB-TTL 3.3 V adapter with TX/RX cross-connected;
5. only then attempt a read-only console capture.

Do not solder or inject a signal without this verification.

## IR and service mode

The service manual documents remote-only entry points:

- Service Mode: `VOL-` on the main unit + `RED` ×3 within 2 s.
- Hotel Mode: `VOL-` + `AV` ×3 within 2 s.
- Self Check: `VOL-` + `BLUE`.
- Self Check + factory shipment: `VOL-` + `MENU` > 3 s (dangerous: resets settings and may regenerate keys).
- Panel test: `VOL-` + `YELLOW` ×3.

The TV's IR receiver is on the K-board. A universal remote with Panasonic codes can substitute for the original remote for basic keys.

## What is not documented

- A service UART pinout.
- A JTAG pinout.
- A full NAND dump/restore procedure.
- A factory package for `PEAKS_NANDALL`.

Absence of documentation is not proof of absence. It is a limit of this research.
