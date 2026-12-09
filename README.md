# Panasonic TX-40DS500E (KM29E, firmware 3.040) — native system research

Documentation and reproducible analysis of the Panasonic TX-40DS500E / TX-40DSU501 (KM29E chassis, PEAKS/sLD8A platform, firmware 3.040).

[![No firmware included](https://img.shields.io/badge/firmware-not%20included-red)](#what-this-repository-does-not-contain)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-lightgrey)](LICENSE-DOCS)

This repository is a **research notebook and toolkit**, not a firmware distribution and not a jailbreak. It documents what was verified on an owned TV and in an official firmware archive, what was only observed statically, and what could not be shared for legal or safety reasons.

> **No firmware, extracted root filesystem, service manual, private key, certificate bundle, DRM secret or personal device data is included.**

---

## Why this repository exists

The TX-40DS500E is a 2016 Panasonic IPP/PEAKS set. Public information is sparse, and most "smart TV" documentation assumes Android/Linux. This repository records:

- the real platform (Panasonic IPP/PEAKS, FreeBSD, big-endian, `e_machine=0x1040`);
- the firmware container and partition formats, including a reproducible `fma5` decoder;
- the boot chain, runtime identity and writable storage;
- the native administration surfaces (service mode, hotel mode, USB data copy, NRC, browser, `buscon_tool`, `sash`);
- the firmware signature and why the official update path cannot be modified without Panasonic's private key;
- what failed, what remains unknown, and what a next researcher should try.

The guiding rule is: **presence in the firmware is not accessibility on the TV**. Every claim is labelled as static, live-tested, or hypothesis.

---

## At a glance

| Item | Result |
|---|---|
| Platform | Panasonic IPP/PEAKS, FreeBSD, ELF32 big-endian, `e_machine=0x1040`, `e_flags=0x00034000` |
| Build | `GBL16SLD8A`, version `v3040` |
| SoC | `MN2WS0275PBS` (PEAKS-sLD8A) |
| NAND | `TC58NVG2S0HTAI0B4H`, 4 Gbit (512 MiB) |
| Rootfs | `fma4`, UFS2 big-endian, block 16 KiB / fragment 2 KiB |
| `/usr` | `fma5`, UFS2, 54 528 zlib blocks of 4 KiB, 223 346 688 bytes decompressed |
| `/data` | `fma18`, 90 112 KiB `:c`, absent from the public update payload |
| Shell | `sash 3.4`, standalone shell with `dd`, `mount`, `mknod`, `tar`, etc. |
| Runtime identity | `target` uid/gid 0 in `pwd.db`; `initrc` uses `USERNAME=target` |
| Firmware signature | RSA-1024 / PKCS#1 v1.5 / SHA-1, verified over `SDDL.SEC` |
| Official firmware modification | Blocked without Panasonic's private key |
| NRC | Port 55000, unencrypted NRC-3.00, application control only |
| Browser | WebKit 537.11 / Chrome 23 wrapper; arbitrary HTTP/JS page can be launched via NRC |
| Full NAND restore | Not validated; `PEAKS_NANDALL` is referenced but no signed package is public |

---

## Repository map

```text
README.md                     this file
NOTICE.md                     legal scope, proprietary content, what is omitted
SECURITY.md                   responsible disclosure, no exploit code
CONTRIBUTING.md               contribution rules and legal attestation
LICENSE                       MIT for code
LICENSE-DOCS                  CC BY-SA 4.0 for documentation

docs/
  00-scope.md                 target, method, evidence levels
  01-hardware.md              board, SoC, NAND, UART candidates
  02-firmware-container.md    SDDL.SEC, PEAKS.bin, BOOT.bin, STM.bin
  03-partitions.md            partition table, fma5 format, UFS2/JFFS2
  04-boot-runtime.md          init/initrc/startrc/sash, fstab, services
  05-admin-interfaces.md      service/hotel/USB/NRC/browser/buscon/sash
  06-security-integrity.md    signature, keys, certificates, threat model
  07-applications.md          121 manifests, app_upd, NRC mapping
  08-network.md               ports, NRC, browser protocol, DMS/DMR
  09-backup-restore.md        USB data copy, NANDALL, SDBOOT, sash dd
  10-experiments.md           reproducible experiments and failed attempts
  11-what-we-cannot-share.md  the legal/safety boundary, item by item
  12-next-steps.md            roadmap for the next researcher
  13-field-checklist.md       practical checklist before touching a TV
  14-faq.md                   quick answers for newcomers
  15-glossary.md              terms and abbreviations

tools/
  README.md                   tool usage and dependencies
  nrc_probe.py                read-only NRC discovery
  fma5_decompress.py          decode fma5 zlib blocks to a UFS2 image
  sddl_signature_verify.py    verify SDDL.SEC with the TV's public sig_key
  app_manifest_analysis.py    parse 121 Info.plist into a matrix
  cert_inventory.py           list certificate/key metadata without values
  tcp_fullscan.py             authorized read-only TCP scan
  browser_probe.py            launch the Viera browser with a URL (own TV)

data/
  app_manifest_matrix.csv     app IDs, titles, modules, flags
  ports.csv                   observed TCP ports

evidence/
  README.md                   what evidence is included and what is not
  manifest.csv                hashes of docs/tools/data only
```

---

## Quick start

You must obtain the official firmware yourself from Panasonic. It is not in this repository.

1. Download the official `P161_3040.zip` for your model/region.
2. Extract `SDDL.SEC`.
3. Use the public `theubusu/sddl_dec` tool to unpack it; this repository does not embed the decryption key.
4. Reconstruct `PEAKS.bin`.
5. Run `tools/fma5_decompress.py` on your own `PEAKS.bin` to produce `fma5_ufs.img`.
6. Extract the UFS2 image with `theubusu/ufs-dump` (`-p` for superblock at 8192).
7. Use `tools/app_manifest_analysis.py` on your extracted `local/application` tree.

The tools never execute extracted binaries. They only parse data.

---

## Ground rules

- Use this on **your own device**, or with the owner's explicit authorization.
- Do not redistribute Panasonic firmware, extracted files, service manuals, keys or certificates.
- Do not use this repository to bypass DRM, CI+, PlayReady, Widevine, Netflix or content protection.
- Do not flash or write NAND without a validated full backup and a recovery procedure.
- Respect local law. Reverse engineering is restricted in some jurisdictions and by Panasonic's licence.
- The authors are not responsible for damage, bricking, legal consequences or data loss.

See `NOTICE.md` and `docs/11-what-we-cannot-share.md` before publishing anything derived from this work.

---

## Status

- Static analysis: extensive.
- Live tests: read-only NRC/DMR, TCP scan, browser page/JS launch. No flash, no NAND write, no boot modification.
- Firmware modification: **not achieved**; official signature is verified and the private key is absent.
- Native admin: **path identified** (`target` uid 0, writable JFFS2, `sash`), but no effective write primitive or console was obtained.
- Full backup/restore: **not validated**; USB data copy covers settings only.

---

## Contributing

Read `CONTRIBUTING.md`. In short: original text, no proprietary files, no keys, no personal data, no exploit code, and label every claim as static/live/hypothesis.

## Security

Read `SECURITY.md`. This repository documents defensive facts and research methodology; it does not publish weaponized exploits or DRM circumvention.

## License

Code: MIT. Documentation: CC BY-SA 4.0. Third-party trademarks and copyrights remain with their owners.
