# 12 — Next steps for the next researcher

## Priority 1 — obtain a real backup path

Before any boot or NAND modification:

1. Get a second identical TV or a known-good NAND image.
2. Dump every partition from a root shell.
3. Verify hashes and restore to the spare device.
4. Only then modify `/etc/initrc` or a partition.

Until this exists, no flash, no NAND write, no `SDBOOT` experiment.

## Priority 2 — find a root write primitive or a console

The runtime is root-equivalent (`target` uid 0). The missing piece is a way to write `/etc/initrc` or reach `/dev/console`.

Candidate paths:

- browser download to a known writable path (`/tmp`, `/mnt/sdcard`, `/work`);
- an app/JS API with file write;
- a local socket (`/tmp/tvsh_socket`, `/tmp/app_upd_sock`);
- UART on the A-board;
- `buscon_tool` in service mode.

Test read-only first. Do not write to `/etc/initrc` until a backup is validated.

## Priority 3 — UART

- Get a clear A-board photo and the exact schematic page.
- Map `P_TXD1`/`P_RXD1` to test points.
- Verify 3.3 V and ground.
- Use a USB-TTL 3.3 V adapter, TX/RX crossed.
- Capture boot output read-only.
- Do not solder until the pinout is confirmed.

A UART console may expose the `sash` prompt or init messages. It may also be disabled.

## Priority 4 — `fma18` (`/data`)

`fma18` contains `/data/startup/ssl/app_loader.js`, which is central to the AjaxCE app framework.

Ways to obtain it:

- full NAND dump;
- service package containing `fma18`;
- a signed `PEAKS_NANDALL` image;
- a read primitive from the running TV (not yet available).

Without it, the app loader and `/data` assets remain partially understood.

## Priority 5 — app framework

- Parse `Info.plist`, `apps_list`, `screen*.dfl` (done here).
- Understand `app_upd` journal and signature.
- Check whether `/auto/apps_nv` overrides `/usr/local/application`.
- Look for a non-signed screen/gadget path (personalization only).
- Do not bypass paid apps or DRM.

## Priority 6 — service/factory

- `customer_download` and `PEAKS_NANDALL`.
- `SDBOOT.SEC` format and recovery.
- `buscon_tool` serial/network protocol.
- Service-mode adjustments (read-only first).
- Self Check + factory shipment only with a backup.

## Priority 7 — optimization

Static matrix is in `04-boot-runtime.md`. To test:

- use a backup;
- disable one service at a time;
- measure boot time, RAM, UI and network;
- keep a rollback path;
- document each change.

Do not disable `pied`, `tvsh`, `surfer` or `gserver` without a recovery plan.

## What not to do

- Do not flash a modified `SDDL.SEC`; the signature is verified.
- Do not write NAND without a full dump and a tested restore.
- Do not publish keys, certificates, firmware or personal data.
- Do not publish a working exploit.
- Do not bypass DRM or paid content.
- Do not assume `buscon_tool`, UART or `sash` is accessible because it exists in the firmware.

## Useful public references

- `theubusu/sddl_dec` — SDDL.SEC unpacking.
- `theubusu/ufs-dump` — UFS2 extraction.
- `morganorix/panasonic-viera-plasma-re` — PEAKS/UniPhier context (2010 plasma).
- `florianholzapfel/panasonic-viera` — NRC client and key names.
- `WeebDataHoarder/pana-fw` — Panasonic Blu-ray formats (not TV).
- Panasonic global TV firmware archive — official updates.

These are independent projects; verify their licences and claims.
