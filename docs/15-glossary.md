# 15 — Glossary

| Term | Meaning |
|---|---|
| **A-board** | Main board: SoC, NAND, EEPROM, tuner, USB, Ethernet, CI. |
| **ADAMA** | Panasonic image/audio microcode block used by `pied`. |
| **AjaxCE** | Panasonic HTML/JS application runtime used by market apps. |
| **BTOP** | Freetime/Freeview UI stack. |
| **CI+** | Common Interface Plus, pay-TV CAM. |
| **DMS** | UPnP/DLNA Media Server. |
| **DMR** | UPnP/DLNA Media Renderer. |
| **DTCP-IP** | DLNA content protection. |
| **ELF `e_machine=0x1040`** | Panasonic proprietary CPU architecture; no public disassembler. |
| **`fma`** | Panasonic NAND partition naming (`fma4`, `fma5`, etc.). |
| **`fma4`** | Root filesystem, UFS2 big-endian. |
| **`fma5`** | `/usr`, UFS2 compressed as 54 528 zlib blocks of 4 KiB. |
| **`fma18`** | `/data`, 90 112 KiB `:c`, absent from the public update payload. |
| **GLISP** | Panasonic in-house Lisp UI language (`.lsp`). |
| **JFFS2 `0x911A`** | Panasonic variant of JFFS2 (standard magic is `0x1985`). |
| **KM29E** | Panasonic chassis for TX-40DS500E / TX-40DSU501. |
| **NRC** | Network Remote Control, SOAP on TCP 55000. |
| **PEAKS** | Panasonic Picture Enhancement Accelerator with Kinetic System; also the platform name. |
| **`pied`** | PEAKS/ADAMA/panel daemon. |
| **sLD8A** | Panasonic SoC family (`MN2WS0275PBS`). |
| **`sash`** | Standalone shell with built-in utilities (`dd`, `mount`, `tar`, etc.). |
| **SDDL.SEC** | Panasonic firmware update container. |
| **`SDBOOT.SEC`** | Bootloader/SD recovery image name found in `BOOT.bin`. |
| **`sig_key`** | RSA public key used to verify `SDDL.SEC` (modulus + exponent). |
| **`PEAKS_NANDALL`** | Referenced full-NAND update component; no public signed package. |
| **UFS2** | Berkeley Fast File System v2, big-endian here. |
| **`target`** | Account in `pwd.db` with uid/gid 0; used by `initrc`. |
