# 14 — FAQ for the next researcher

## Is this an Android TV?

No. The TX-40DS500E is a Panasonic IPP/PEAKS set with an embedded FreeBSD userland, not Android/Linux ARM. `e_machine=0x1040` is a proprietary Panasonic core. There is no public toolchain or disassembler for it.

## Can I install a custom firmware?

Not through the official update path. `SDDL.SEC` is signed with RSA-1024/PKCS#1 v1.5/SHA-1, and the private key is not in the firmware. A modified container is rejected.

A direct NAND write is a different problem: it bypasses the update signature but requires physical access, a full dump and a tested restore. It is not recommended without a spare device.

## Can I root it?

The runtime is root-equivalent: `pwd.db` gives `target` uid 0, and `initrc` uses `USERNAME=target`. `sash` is a full shell and is the interpreter of `startrc`. But no interactive shell or network login is exposed. You need a console or a root write primitive to activate it.

## Can I use `sash` over the network?

No. `sash` is local. NRC/DLNA/browser are application interfaces. No telnet/ssh/ftp service is present.

## Can I use the browser to read files?

Not via XHR. `http://` → `file:///...` returns `NETWORK_ERR 101`. The browser is useful for a custom dashboard/kiosk, not for file access.

## Can I use a universal remote?

Yes, if it has Panasonic codes (e.g., One For All, RCA, GE; common codes 0051, 0250, 0226). A Toshiba or Thomson remote is not universal for Panasonic.

## Can I use my phone?

Only if the phone has an IR emitter and a universal-remote app. Wi-Fi apps need the TV network to be up; the Data Copy screen disables it. Bluetooth is not available for this screen.

## Why is `fma18` missing?

`fma18` (`/data`, 90 112 KiB `:c`) is not in the public update payload. It contains `/data/startup/ssl/app_loader.js`. A full NAND dump or a service package is needed.

## Why no firmware in the repo?

Copyright, licence, device-specific keys and safety. The repository gives hashes, offsets, formats and parsers; you supply your own official firmware.

## Why no exploit?

This is a research repository, not a weapon. The browser engine is old; publishing an exploit would harm users. Report vulnerabilities responsibly.

## What is the most useful next step?

Find a root write primitive or a UART console, then dump NAND, restore it to a spare device, and only then modify `/etc/initrc`. See `12-next-steps.md`.

## Is the information legal?

Laws differ. Read `NOTICE.md`. Use it on your own device, do not redistribute proprietary material, and do not bypass DRM.
