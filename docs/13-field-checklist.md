# 13 — Field checklist

Use this before touching a real TV.

## Before power-on

- [ ] I own the TV or have written authorization.
- [ ] I know the exact model and firmware version.
- [ ] I have the original remote, or a universal remote with Panasonic codes, or a USB keyboard.
- [ ] I have a FAT32/MBR USB key for settings backup.
- [ ] I have read `09-backup-restore.md`.
- [ ] I accept that no full NAND restore is validated.

## Settings backup (recommended first)

- [ ] Empty USB key, FAT32/MBR.
- [ ] One file only: `boardreplace.pwd` or `hotel.pwd`.
- [ ] Insert in USB port 1.
- [ ] TV → USB, password 2770 (boardreplace) or 4850 (hotel).
- [ ] Wait for “successful”; do not remove during copy.
- [ ] Copy the resulting `user_setup`/`hotel` folder to the PC.
- [ ] Do not restore until the backup is verified.

## Read-only diagnostics

- [ ] NRC `ddd.xml` and `X_GetAppList`.
- [ ] `X_GetInputMode`, `X_GetKeyboardType`, `X_GetVectorInfo`.
- [ ] DMR `GetMute`, `GetVolume`.
- [ ] TCP scan with authorization.
- [ ] Browser probe with a harmless page.

## Before any write

- [ ] Full NAND dump exists.
- [ ] The dump was restored to a spare device and booted.
- [ ] The write is reversible.
- [ ] I know how to recover.
- [ ] I am not modifying the bootloader.

## Never

- [ ] Flash a modified `SDDL.SEC`.
- [ ] Write NAND without a dump.
- [ ] Run `buscon_tool` without a recovery path.
- [ ] Use `SDBOOT.SEC` without a validated procedure.
- [ ] Publish keys, certificates, firmware or personal data.
- [ ] Bypass DRM or paid content.
