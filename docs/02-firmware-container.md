# 02 — Firmware container and images

## Official archive

- File: `P161_3040.zip`
- Size: 98 489 894 bytes
- SHA-256: `1C746F43B13D49F7AE4CFF5837674060FA82922E2DA1DB1AB0A4735DFD2BE179`
- Source: Panasonic global TV download site (2016/2017 archive)
- Contents: one file, `SDDL.SEC`

## `SDDL.SEC`

- Size: 98 475 664 bytes
- SHA-256: `C6B2F92168DF7D4FBCCB4EA16D7C148D8FFD79B93FD5C9BDA2583CB937B4D731`
- Outer header: obfuscated 32-byte block, magic `11 22 33 44` after de-obfuscation.
- Group count: 17; program count: 44.
- First inner file: `SDIT.FDI` (2 320 bytes after decryption).
- Modules: `PEAKS` (42 segments), `BOOT` (1), `STM` (1).
- Last 128 bytes: RSA signature over bytes `[0 : len-128]`.

### Decryption

The container uses AES-128-CBC on inner file records. The public `theubusu/sddl_dec` tool implements the format and contains the key. **This repository does not embed that key.** Obtain the tool from its upstream repository and use it on your own archive.

### Signature

See `06-security-integrity.md`. The signature is RSA-1024, PKCS#1 v1.5, SHA-1, and was verified with the public key extracted from the TV's `fma5`. No private key is present.

## `PEAKS.bin`

- Size: 172 752 896 bytes
- SHA-256: `42EBFE8C66D3D5E821C64FA7AE986C12F325471BC9EE8E410F1C1A1DE7974D5F`
- Starts with `D50 ` (boot args block) followed by `root=/dev/fma4`, memory sizes, CPU count and the `fma` partition table.
- Contains the kernel/boot area and the `fma4`, `fma5`, `fma7`, `fma22` regions used in this research.

## `BOOT.bin`

- Size: 262 144 bytes
- Contains `BOOT.TXT`, `SDBOOT.SEC`, `archive`, `file`, `read`, `start`, `file_root`, `read_root`.
- Contains NAND size tables (512 Mbit to 16 Gbit, Hynix/Micron/Toshiba/Samsung).
- Contains key material; **not reproduced**.

## `STM.bin`

- Size: 262 144 bytes
- Distinct from the rootfs and kernel.
- Low-entropy code, strings `sanacino`, `XMAXMA`, `SDA`.
- Likely standby/power MCU firmware; not confirmed.

## What is not included

- `SDDL.SEC`, `PEAKS.bin`, `BOOT.bin`, `STM.bin`
- extracted UFS/JFFS2 images
- decryption keys
- public key files and certificates
- service manual pages

Hashes and structure are included; the bytes are not.
