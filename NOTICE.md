# Legal notice and scope

This repository is **research documentation** about a device owned by the researcher. It is not legal advice. Laws on reverse engineering, firmware analysis, circumvention and redistribution differ by country. You are responsible for verifying that your use is lawful.

## What this repository contains

- Original English/French documentation written by the authors.
- Public factual observations: offsets, sizes, hashes, file-format descriptions, port numbers, command names, manifest flags.
- Original Python tools that parse files supplied by the user.
- SHA-256 hashes of public artifacts for reproducibility.
- Summaries of procedures described in publicly available manuals, without reproducing the manuals.

## What this repository does **not** contain

- Panasonic firmware images (`SDDL.SEC`, `PEAKS.bin`, `fma4`, `fma5`, `fma18`, `fma22`, `BOOT.bin`, `STM.bin`, etc.).
- Extracted root filesystems, applications, binaries, fonts, images or app packages.
- Service manuals, scanned pages, PDFs or long verbatim excerpts.
- Private keys. No private key was found.
- Public key files, certificates, `master_key`, `crypto_key`, `sig_key` or `vc_sec_param.dat` contents.
- DRM/CI+/PlayReady/Widevine/Netflix secrets or bypass instructions.
- Personal data: real MAC addresses, IP addresses, UDNs, serial numbers, logs or account identifiers.
- Weaponized exploits, shellcode, phishing pages or step-by-step signature-bypass instructions.

The repository explains **where** such material lives and **why it is omitted**, without providing it.

## Reverse engineering and licence

Panasonic's software licence restricts modification, reverse engineering, decompilation and disassembly. Some jurisdictions provide exceptions for interoperability, security research or repair; others do not. The authors do not claim that any particular exception applies to your situation.

If you use this repository, you are expected to:

- work on a device you own or are explicitly authorized to test;
- keep the device offline where possible;
- avoid redistributing proprietary code or content;
- avoid circumventing technical protection measures;
- comply with local law and the manufacturer's terms.

## No DRM circumvention

This repository does not describe how to bypass CI+, DTCP-IP, HDCP, PlayReady, Widevine, Netflix, Freetime or any other content-protection system. Do not use it for that purpose.

## No warranty

The information is provided "as is", without warranty of any kind. Flashing, writing NAND, modifying boot parameters or restoring experimental images can brick the device. The authors are not liable for damage, data loss, legal consequences or loss of warranty.

## Trademarks

Panasonic, VIERA, PEAKS and related marks are trademarks of their respective owners. This repository is independent and not affiliated with or endorsed by Panasonic.

## Takedown and corrections

If you believe content here infringes your rights, open an issue with the specific file and the legal basis. The maintainers will review and remove or replace the material where appropriate. Do not include confidential material in the issue itself.

## What "complete" means here

The repository aims to be complete about **method, formats, evidence and boundaries**. It deliberately stops at the line where completeness would require redistributing proprietary material, exposing secrets, or publishing an exploit. That boundary is documented in `docs/11-what-we-cannot-share.md`.
