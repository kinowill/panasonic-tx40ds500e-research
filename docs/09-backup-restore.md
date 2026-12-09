# 09 — Backup and restore

## What is validated

Nothing is validated for a full firmware restore.

The only documented backup/restore is the **USB Data Copy** procedure, and it covers settings, not firmware.

## USB Data Copy (settings)

From the KM29E service manual:

- `boardreplace.pwd`
  - TV → USB: password **2770**
  - USB → TV: password **2771**
  - one-shot: data is deleted after restore
- `hotel.pwd`
  - TV → USB: password **4850**
  - USB → TV: password **4851**
  - reusable on other TVs of the same model

Covers:

- user settings (including hotel mode)
- channel scan data
- adjustment/factory preset data (boardreplace)
- not firmware, not apps, not `/usr`, not `/data`

Key requirements:

- FAT32, MBR, empty USB key
- only one `.pwd` file at the root
- do not remove the key during the copy
- same model for restore

This is a **settings** backup. It is not a NAND backup and cannot recover a bricked bootloader.

## `PEAKS_NANDALL`

`customer_download` names these update components:

```text
PEAKS
PEAKSBOOT
TV
PEAKS_NANDALL
STM
PLATINUM
```

`PEAKS_NANDALL` strongly suggests a full NAND image service package. It is **not** in the public `P161_3040.zip`. A signed Panasonic service package would be required. None was obtained.

## `SDBOOT.SEC`

`BOOT.bin` contains `BOOT.TXT`, `SDBOOT.SEC`, `archive`, `file`, `read`, `start`, `file_root`, `read_root`.

This is a bootloader/SD recovery path. Its exact format and procedure were not validated. The public `sddl_dec` tool has an `-d` mode for `SDBOOT`-type files, but that is not a restore validation.

## Full NAND backup via `sash`

If a root shell is obtained, `sash` provides `dd`, `mount`, `mknod`, `tar`, `sync`.

A full backup would require:

1. a root shell;
2. a mounted SD/USB filesystem with enough free space (NAND is 512 MiB);
3. knowledge of `/dev/fma*` and the partition map;
4. `dd` of each partition or of the whole NAND device;
5. hashes and a read-back check;
6. a tested restore path.

Example (illustrative only, not validated):

```sh
dd if=/dev/fma4 of=/mnt/sdcard/fma4.img bs=1M
dd if=/dev/fma5 of=/mnt/sdcard/fma5.img bs=1M
sync
```

Do not run this without a recovery plan. A bad `dd` target or a wrong device can destroy the TV.

## Restore strategy for a future researcher

Minimum before any boot/NAND modification:

1. Obtain a second identical TV or a known-good NAND image.
2. Dump every partition and verify hashes.
3. Restore the dump to a spare device and boot it.
4. Only then modify `/etc/initrc` or a partition.
5. Keep the original dump offline and write-protected.

Until then: **no boot modification, no NAND write, no experimental restore.**

## What is not included

- NAND dumps
- `PEAKS_NANDALL`
- `SDBOOT.SEC`
- service packages
- restore keys
