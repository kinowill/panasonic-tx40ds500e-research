# 00 — Scope, method and evidence levels

## Target

- Model: Panasonic TX-40DS500E (and close sibling TX-40DSU501)
- Chassis: KM29E
- Firmware: 3.040 (build `GBL16SLD8A`)
- Platform: Panasonic IPP / PEAKS, sLD8A
- OS: embedded FreeBSD, big-endian
- Architecture: ELF32, `e_machine=0x1040`, `e_flags=0x00034000`
- NAND: 4 Gbit (512 MiB)

## Goals

1. Map the real boot chain and runtime.
2. Identify native administration and maintenance interfaces.
3. Understand app installation and the 121 app manifests.
4. Understand firmware formats, integrity and update conditions.
5. Determine what is safely modifiable on an owned device.
6. Leave reproducible evidence for the next researcher.

## Non-goals

- No DRM, CI+, PlayReady, Widevine or Netflix bypass.
- No redistribution of Panasonic firmware, manuals or keys.
- No weaponized exploit.
- No instruction to flash or write NAND without a validated backup.

## Method

- Acquire the official firmware archive from Panasonic.
- Unpack `SDDL.SEC` with the public `theubusu/sddl_dec` tool.
- Reconstruct `PEAKS.bin`.
- Extract UFS2 (`fma4`) and JFFS2 (`fma22`) images.
- Decode `fma5` from its zlib block table.
- Parse strings, ELF headers, manifests, certificates and partition tables.
- Run only read-only network tests on an owned TV.
- Keep every result tied to a hash, a log or a script.

## Evidence levels

| Level | Meaning |
|---|---|
| **Verified** | Reproduced from a hash, a parser, or a live read-only test |
| **Static** | Observed in extracted code/data, not executed on hardware |
| **Hypothesis** | Consistent with evidence, not proven |
| **Failed** | Tried and rejected; documented to avoid repetition |

## Core principle

**Presence ≠ accessibility.** A binary, a key path, a command name or a partition mount does not prove that the function is reachable on the retail TV. The repository always says which one it is.

## Safety invariants

- No boot modification before a validated NAND backup.
- No NAND write before a validated restore.
- No flash of a modified image.
- No use of extracted binaries on the host.
- No redistribution of proprietary artifacts.
