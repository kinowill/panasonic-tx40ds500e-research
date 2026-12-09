# 10 — Reproducible experiments and failed attempts

This page records what was actually tried. Failed attempts are included so the next researcher does not repeat them.

## 1. Container unpack

Input: `P161_3040.zip`, SHA-256 `1C746F43…E179`.

Tool: public `theubusu/sddl_dec`.

Result:

- `SDDL.SEC` decrypted/unpacked;
- `SDIT.FDI` 2 320 bytes;
- `PEAKS.bin` 172 752 896 bytes, SHA-256 `42EBFE8C…4D5F`;
- `BOOT.bin`, `STM.bin` 262 144 bytes each.

No binary was executed.

## 2. `fma4` rootfs

Input: `PEAKS.bin` at `0x580000`, 53 411 840 bytes.

Tool: `theubusu/ufs-dump -p -t`.

Result: UFS2 big-endian extracted; `/sbin/init`, `/etc/initrc`, `/etc/fstab`, `sash`, `tvsh`, `surfer`, `pied`.

## 3. `fma22` JFFS2

Magic `0x911A` at `0xA380000`. A custom JFFS2 parser extracted 47 nodes / 15 files, including `update_device_data.js`.

`org_id_table.dat` is OpenSSL `Salted__` and was not decrypted.

## 4. `fma5` — failed LZSS attempts

Initial hypothesis: LZSS with a 54 529-entry table.

Tried:

- LZSS block and continuous, several bit orders/polarities;
- block sizes 2 KiB and 32 KiB;
- LZ4, Zstandard, Brotli;
- LZMA alone, LZMA1/LZMA2 raw with dictionaries 4 KiB–256 KiB;
- zlib/gzip/bzip2 on first blocks.

All failed. The 263 MB LZSS output had no filesystem magic.

## 5. `fma5` — correct result

Correct layout:

- 54 528 offsets, big-endian, relative to `0x3880000`;
- each entry points to an independent **zlib** stream;
- every stream expands to exactly 4 096 bytes.

Result: 223 346 688-byte UFS2 image, SHA-256 `48283238…D341`. `ufs-dump -p` extracted 10 681 files.

The `68 81` prefix is a zlib header, not a proprietary magic.

## 6. `fma18`

Not found in the public payload. High-entropy region near `0x8000000` was not a UFS2 or JFFS2 image. No table identified. Still unresolved.

## 7. Firmware signature

Input: `SDDL.SEC`, `fma5:/usr/local/customer_dl/sig_key`.

Result: RSA-1024/PKCS#1 v1.5/SHA-1 verified over `SDDL.SEC[0:len-128]`. See `06-security-integrity.md`.

## 8. NRC read-only

On an owned TV:

- `GET /nrc/ddd.xml`;
- `X_GetAppList`;
- `X_GetInputMode`, `X_GetKeyboardType`, `X_GetVectorInfo`, `X_GetEventServerUrl`;
- DMR `GetMute`, `GetVolume`.

No key, no app launch in the first pass.

## 9. TCP scan

Full 1–65535 scan: 7501, 55000, 55100, 55101, 55200.

`55101` sends `00 00 00 01` on connect. Role unknown.

## 10. Browser launch

Protocol in `08-network.md`. The browser loaded an HTTP page and executed JavaScript. User-Agent identified WebKit 537.11 / Chrome 23 / Viera 3.18.1.

XHR to `file://` failed with `NETWORK_ERR 101`. No local file read.

The browser was closed with `NRC_RETURN-ONOFF`.

## 11. Data Copy USB

The official screen was reached (`DATA COPY / BOARD REPLACEMENT / INPUT PASSWORD`). In that mode the TV's network ports stop responding, so NRC cannot enter the password. A local IR remote or USB keyboard is required. No copy was completed in this research.

## 12. Service menu

Documented entries were read from the service manual. No service menu was entered live, and no adjustment was changed.

## 13. What was not tried

- no flash;
- no NAND write;
- no `SDBOOT.SEC` boot;
- no `buscon_tool` execution;
- no `sash` activation;
- no signature bypass;
- no DRM/CI+/PlayReady/Widevine test.
