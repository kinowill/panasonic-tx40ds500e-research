# 03 — Partitions and filesystems

## Partition table

`PEAKS.bin` starts with a text table at offset `0xAA`:

```text
fma=168M
fma1=41M
fma2=8192k
fma3=5632k
fma4=52224k
fma5=109056k:c
fma6=512k:c
fma7=1280k
fma8=12288k:f
fma9=44288k:f
fma10=19200k:f
fma11=4096k:f
fma12=3072k:f
fma13=10240k:f
fma14=25600k:f
fma15=49920k:f
fma16=8192k
fma17=2048k
fma18=90112k:c
fma19=1280k
fma20=40960k
fma21=256k
fma22=4096k
fma23=20480k
fma24=1024k
fma25=10240k
```

Suffix `:c` means compressed, `:f` means formatted/empty JFFS2-style partition. Sizes are KiB unless suffixed.

## Known regions in `PEAKS.bin`

| Partition | Offset | Size | Filesystem / role |
|---|---:|---:|---|
| `fma3` | `0x0` | 5.5 MiB | boot/kernel area, starts with `D50 ` |
| `fma4` | `0x580000` | 51 MiB | rootfs, UFS2 big-endian |
| `fma5` | `0x3880000` | 106.5 MiB compressed | `/usr`, UFS2 after zlib decode |
| `fma7` | `0xA300000` | 1.25 MiB | `/auto/ajax_misc`, JFFS2 `0x911A` |
| `fma22` | `0xA380000` | 4 MiB declared | `/auto/ajaxce`, JFFS2 `0x911A` |

`fma18` (`/data`, 90 112 KiB `:c`) is **not present** in the public update payload. `fma6` (`/lsidata`, 512 KiB `:c`) was not isolated.

## `fma5` format

`fma5` is a UFS2 image split into fixed 4 KiB logical blocks, each compressed as an independent zlib stream.

| Item | Value |
|---|---|
| Base in `PEAKS.bin` | `0x3880000` |
| Magic | `0x0D500000` |
| Number of offsets | `54 528` |
| Offset table | `base + 4`, big-endian 32-bit, relative to `base` |
| End of table | `0x38B5404` |
| First offset | `0x35404` |
| First stream | `0x38B5404` |
| Last offset | `0x483C377` |
| Decompressed size | `223 346 688` bytes (213 MiB) |
| SHA-256 of image | `482832383E13BE220C5C2432E114176A66566BA27898B07F92C119C920D64341` |

Each stream begins `68 81`, a valid zlib CMF/FLG header (`CM=8`, `CINFO=6`, 16 KiB window). It is not a proprietary magic.

### Decode

```bash
python tools/fma5_decompress.py PEAKS.bin fma5_ufs.img
```

The script writes exactly `54 528 × 4 096` bytes and fails if a stream does not decode to 4 096 bytes.

### Extract

```bash
ufs-dump -p -t fma5_ufs.img fma5.tar
tar -xf fma5.tar -C fma5/
```

`ufs-dump` is the public Rust tool `theubusu/ufs-dump`. `-p` selects the superblock at 8192.

UFS2 details: superblock at `0x2000`, magic `19 54 01 19` at `0x255C`, `fs_bsize=16384`, `fs_fsize=2048`, `fs_ncg=2`, `fs_ipg=11648`.

## `fma4` rootfs

- Offset `0x580000`, 53 411 840 bytes.
- UFS2 big-endian, same block/fragment geometry.
- SHA-256: `395CAB424749AEB5036A92FD97C27E55C355D380C8A8D2244FBD9240E68EE9C9`.
- Contains `/sbin/init`, `/etc/initrc`, `/etc/fstab`, `sash`, `tvsh`, `surfer`, `pied`, libraries.

## `fma22` JFFS2

- Panasonic JFFS2 node magic `0x911A` instead of `0x1985`.
- 47 nodes, 15 files.
- Contains `local/ajaxce/etc/update_device_data.js`, `ajaxce_version`, sound/font data, `org_id_table.dat` (OpenSSL `Salted__`, not decrypted).

## `fma7`

- JFFS2 `0x911A`, ~254 KiB extracted, no rootfs.
- Role: `/auto/ajax_misc`; exact content still to characterize.

## `fma18` (`/data`)

- Declared 90 112 KiB `:c`.
- Not found in `P161_3040.zip` / `PEAKS.bin`.
- Contains `/data/startup/ssl/app_loader.js` according to app manifests.
- A full NAND image or service package is required to study it.

## Mount points

See `04-boot-runtime.md` for the full `/etc/fstab` and writable partitions.
