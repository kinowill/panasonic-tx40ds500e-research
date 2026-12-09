# 05 — Administration and maintenance interfaces

This page separates **interface present in the firmware** from **interface reachable on the retail TV**.

## Summary

| Interface | Physical/logical | Reachable? | Risk |
|---|---|---|---|
| Service Mode | IR remote | yes, documented | low in read-only |
| SRV-TOOL | IR remote | yes, via Service Mode | low |
| Hotel Mode | IR remote | yes, documented | medium |
| Data Copy USB | USB | yes, documented | medium |
| Self Check | IR remote | yes | low |
| Self Check + factory shipment | IR remote | yes | high: resets settings/keys |
| AjaxCE developer screen | IR remote | yes, code sequence | medium |
| NRC | TCP 55000 | yes | low |
| Viera browser via NRC | TCP 55000 + app socket | yes | low/medium |
| `sash` | console/init | no default access | very high |
| `buscon_tool` | serial/network | no observed access | very high |
| UART | A-board test points | not documented | high |
| `customer_download` | network | yes, signed only | high |
| `SDBOOT.SEC` | SD/bootloader | not tested | very high |

## Service Mode

Entry (KM29E manual): hold **VOL-** on the main unit, press **RED** three times within 2 seconds. Exit by power off.

SRV-TOOL shows SOS history, power-on time, on/off count and flash ROM maker code. `MUTE` for 3 seconds toggles the time/count menu.

This is a service menu, not a shell.

## Hotel Mode

Entry: hold **VOL-** on the main unit, press **AV** three times within 2 seconds. Menu:

- Hotel Mode on/off
- Initial INPUT / POS / VOL
- Maximum VOL
- Button Lock
- Remote Lock
- Private Information Keep/Reset

## Data Copy USB

Official settings backup/restore:

- `boardreplace.pwd`: 2770 TV→USB, 2771 USB→TV; one-shot; data deleted after restore.
- `hotel.pwd`: 4850 TV→USB, 4851 USB→TV; reusable.

Covers user settings, channel scan, adjustment/factory preset (boardreplace). Does **not** cover firmware, apps, `/usr`, `/data`.

The USB key must be FAT32/MBR, empty except the pwd file.

## Self Check

- `VOL-` + `BLUE`: self-check display.
- `VOL-` + `MENU` > 3 s: self-check **and forced factory shipment**. This resets settings and can regenerate keys. Do not use without a backup.

## AjaxCE developer screen

`update_device_data.js` contains a hidden screen:

```text
UP, DOWN, LEFT, RIGHT, D8, D7, D8, D7
```

Actions:

- `ebus.developer_tool.get_serial_number()`
- `ebus.developer_tool.update_device_data()`
- `ebus.developer_tool.restore_device_data()`

It operates on device data (serial/model/NVRAM), not on the firmware or apps. It also references deleting `.__vc_developer_tool_alter_data_key.dat` and `.__vc_developer_tool_serial_number.dat` from an SD card to use VIERA Connect.

## NRC

TCP 55000, NRC-3.00, unencrypted on this 2016 model. Actions:

`X_SendKey`, `X_SendString`, `X_GetInputMode`, `X_GetKeyboardType`, `X_GetVectorInfo`, `X_GetGamepadInfo`, `X_GetAppInfo`, `X_GetAppList`, `X_LaunchApp`, `X_ConnectApp`, `X_QueryApp`, `X_GetEventServerUrl`.

NRC gives application control: app list, launch, keys, input, volume, events. It does **not** give file access or a shell.

## Viera browser via NRC

Confirmed on an owned TV:

1. `X_LaunchApp` with `X_AppType=vc_app`, `X_LaunchKeyword=resource_id=1063` → `X_SessionId`.
2. `X_ConnectApp` with `X_ConnectAddr=<PC_IP>:<port>`.
3. The TV connects to the PC.
4. Wait about 2 seconds after accept.
5. Send `F4 01 01 00 00 00 00 <len> <url> 00`.
6. The browser loads the URL and executes JavaScript.

The TV identifies as:

```text
Mozilla/5.0 (X11; FreeBSD; U; Viera; fr-FR)
AppleWebKit/537.11 (KHTML, like Gecko)
Viera/3.18.1 Chrome/23.0.1271.97 Safari/537.11
```

XHR from an HTTP page to `file:///...` fails with `NETWORK_ERR 101`. No local file read was obtained.

This is a personalization surface (dashboard/kiosk), not system administration.

## `sash`

`sash 3.4` is a standalone shell with built-ins:

`alias`, `aliasall`, `ar`, `cd`, `chgrp`, `chmod`, `chown`, `cmp`, `cp`, `dd`, `echo`, `ed`, `exec`, `exit`, `file`, `find`, `grep`, `help`, `kill`, `losetup`, `ln`, `ls`, `mkdir`, `mknod`, `more`, `mount`, `mv`, `printenv`, `prompt`, `pwd`, `quit`, `rm`, `rmdir`, `setenv`, `source`, `sum`, `sync`, `tar`, `touch`, `umask`, `umount`, `unalias`, `where`, `suspend`.

CLI: `sash [-a] [-q] [-c command] [-p prompt] [script]`.

Activation conditions:

- `SASH=yes` in `/etc/initrc`, or `TARGET=/usr/bin/sash`;
- access to `/dev/console` (UART or internal console);
- writable rootfs for the config change;
- root identity (`target` uid 0).

No activation was tested. This is the highest-value native admin path.

## `buscon_tool`

`/user/local/bin/buscon_tool` modes:

```text
buscon_tool [-sS |-nN]
sS : serial mode
nN : network mode
```

Commands: `m` memory, `r` read, `w` write, `i` I2C (bus/open/close/read/write), `copy`, `break`, `cont`, `cancel`, `kill`, `exbus`, `int`, `ver`.

Devices: `/dev/dtv/ttuner0`, `/dev/dtv/tvp`, `/dev/pie`, `/dev/mem`, `/work/lsidata`.

No auth string, no observed listening port. It is a service/factory tool. Do not run it without a recovery path.

## UART

See `01-hardware.md`. No documented connector. Do not probe without 3.3 V verification and a clear pinout.

## Update interfaces

- `customer_download`: network firmware, signed; references `PEAKS`, `PEAKSBOOT`, `TV`, `PEAKS_NANDALL`, `STM`, `PLATINUM`.
- `ssu`: software update UI/daemon.
- `sd_download`: SD-card update.
- `usbd`: USB/SD, `SDIT.SDI`, `SDDL.SEC`.
- `SDBOOT.SEC`: bootloader recovery path, not tested.

No firmware write was performed.
