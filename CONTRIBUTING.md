# Contributing

Contributions are welcome if they improve reproducible knowledge without crossing the legal/safety boundary.

## What you may contribute

- Original documentation, diagrams, tables and summaries.
- New parsers or analysis tools that operate on user-supplied files.
- Corrections backed by evidence (offset, hash, command output, public source).
- Reproducible experiments with clear authorization and safety notes.
- Hashes, sizes, offsets, port numbers, manifest flags and other factual data.

## What you must not contribute

- Firmware images, extracted root filesystems, app packages, binaries, fonts, images or manuals.
- Private keys, public key files from the device, certificates, `master_key`, `crypto_key`, `sig_key` or `vc_sec_param.dat`.
- Real MAC addresses, IP addresses, UDNs, serial numbers or personal logs.
- Working exploits, shellcode, phishing pages or DRM/CI+/PlayReady/Widevine bypasses.
- Instructions that would let someone flash or write NAND without a validated backup.

If a finding depends on such material, describe **where it is** and **what it proves**, not the material itself.

## Evidence standard

Every claim should be labelled:

| Label | Meaning |
|---|---|
| **Verified** | Reproduced from a file/hash or a live read-only test |
| **Static** | Observed in extracted code/data, not tested on hardware |
| **Hypothesis** | Consistent with evidence but not proven |
| **Failed** | Attempted and did not work; document it so others do not repeat it |

Include the command or script, the input hash, and the output. Do not paste secrets.

## Safety

- Do not modify boot parameters, `/etc/initrc`, NAND or recovery partitions in a contribution.
- Do not include a procedure that could brick a device without a recovery path.
- Prefer read-only tools. If a tool writes, make it explicit, reversible and opt-in.

## Legal attestation

By contributing, you confirm that:

- you created the contribution or have the right to submit it;
- it contains no proprietary firmware, manual text, key material or personal data;
- it does not violate the manufacturer's licence or local law;
- you understand that the maintainers may remove anything that crosses the boundary.

## Style

- English for code and repository docs; French is acceptable in issue discussions.
- Keep tools dependency-light and CLI-based.
- Use `argparse`, no hardcoded paths or personal IPs.
- Add a short docstring and a `--help` example.
- Do not log secrets or full file contents by default.
