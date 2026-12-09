# 11 — What we cannot share, and why

This is the explicit boundary of the repository. “Complete” here means complete about method, formats, evidence and limits — not complete about redistributing proprietary material or publishing an exploit.

## 1. Firmware images and extracted files

Not included:

- `P161_3040.zip`, `SDDL.SEC`
- `PEAKS.bin`, `BOOT.bin`, `STM.bin`
- `fma4`, `fma5`, `fma18`, `fma22` images
- extracted UFS2/JFFS2 trees
- binaries, libraries, fonts, images, app packages

Why:

- Panasonic copyright and licence.
- The files contain device-specific keys and identifiers.
- Repacking them can create a bricking or fraud risk.
- Redistribution is not necessary to reproduce the analysis.

What is included instead:

- sizes, offsets, hashes, filesystem geometry;
- parsers that run on **your** copy;
- public tool references (`sddl_dec`, `ufs-dump`).

## 2. Service manual

Not included:

- the PDF or Scribd pages;
- long verbatim extracts;
- scanned schematics;
- page images.

Why: copyrighted service documentation.

What is included instead:

- original summaries of procedures;
- page references;
- net names and test-point names where needed for safety;
- warnings about high voltage and destructive operations.

## 3. Keys and certificates

Not included:

- `customer_dl/sig_key` contents
- `customer_dl/crypto_key`
- `customer_dl/cacert.pem`
- `ajaxce/cert/appinfo.pub.der`
- `ajaxce/cert/app_upd_cacert.pem`
- `ajaxce/cert/master_key`
- `ajaxce/cert/sig_key`
- `ajaxce/cert/vc_sec_param.dat`
- `ssl/ssu/public_key.pem`
- any private key

Why:

- Private keys would be a severe security issue. None was found.
- Even public key files can enable impersonation, signature confusion or targeted attacks if combined with a verifier bug.
- `master_key` and `crypto_key` are secret material.
- Certificates can contain device or service identity.

What is included instead:

- key type and size;
- certificate subject/issuer/validity;
- SHA-256 fingerprints of the files;
- a verifier that reads the key from **your** extraction.

## 4. DRM and content protection

Not included:

- CI+, DTCP-IP, HDCP, PlayReady, Widevine, Netflix, Freetime bypasses;
- key extraction from protected storage;
- certificate spoofing;
- instructions to decrypt paid content.

Why: circumvention of technical protection measures is illegal in many jurisdictions and violates service terms. It is outside the project scope.

## 5. Exploit code and 0-days

Not included:

- memory-corruption exploits;
- WebKit/Chrome 23 exploit chains;
- local privilege escalation;
- signature-verifier bypass;
- shellcode or phishing pages.

Why:

- Publishing a working exploit can harm real users.
- The browser engine is old; a public exploit would be irresponsible.
- Responsible disclosure is the correct route (`SECURITY.md`).

What is included instead:

- the fact that the engine is old;
- the attack surface;
- defensive recommendations;
- a read-only browser probe.

## 6. NAND dumps and unique device data

Not included:

- full or partial NAND dumps;
- `PEAKS_NANDALL`;
- EEPROM dumps;
- MAC addresses, IP addresses, UDNs, serial numbers;
- CI+ device keys or certificates;
- logs containing a real device identity.

Why: a NAND dump can contain keys, DRM material and personal data. It is also large and device-specific.

What is included instead:

- partition map and sizes;
- commands a researcher can run on their own device;
- a warning that a full dump is required before any write.

## 7. App packages and store content

Not included:

- Netflix, YouTube, BBC iPlayer, ARTE, etc. binaries or packages;
- `app_loader.js` from `fma18`;
- downloaded app caches;
- market tokens or account data.

Why: copyright, service terms and account privacy.

What is included instead:

- the 121 `Info.plist` **facts** (product ID, title, module, flags);
- the app lifecycle and `app_upd` paths;
- the NRC mapping.

## 8. Service passwords

Included with a warning:

- `2770`/`2771` for `boardreplace.pwd`
- `4850`/`4851` for `hotel.pwd`

Why included: they are documented service procedures needed to back up settings, not DRM keys. They only work on the owner's TV and do not unlock paid content.

Why the warning: they are service-level operations. A wrong restore can overwrite settings. Use only on your own device, with the official procedure.

## 9. UART pinout

Partially included:

- SoC net names `P_TXD1`, `P_RXD1`;
- the fact that no service connector is documented;
- safety requirements.

Not included:

- a guessed pinout;
- a solder procedure;
- voltage/baud values that were not measured.

Why: a wrong pinout can damage the SoC or power rail. A guessed procedure is worse than no procedure.

## 10. Public key modulus/exponent

Not included as bytes. The fingerprint is included.

Why: the public key is not a secret, but publishing raw key material adds little to the research and can enable impersonation or verifier-confusion tests that are out of scope. The verifier script reads the key from the user's own firmware.

## 11. Logs with personal data

Not included:

- real IP/MAC/UDN;
- HTTP headers with local addresses;
- file paths containing a username;
- screenshots of the owner's network.

What is included instead:

- redacted logs;
- placeholder `<TV_IP>`;
- hashes and counts.

## 12. How to contribute a finding that depends on restricted material

Describe:

- the file name and its role;
- its hash;
- the offset/format/field;
- the command or script;
- the conclusion;
- what you cannot share and why.

Do **not** attach the file, key, certificate, dump or exploit. A reproducible description is more valuable than a leaked binary.
