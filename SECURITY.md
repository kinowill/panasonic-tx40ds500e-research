# Security policy

## Scope

This is a research repository about a consumer TV. It documents defensive observations and reproducible analysis. It does **not** publish:

- working exploits or shellcode;
- DRM or content-protection bypasses;
- key-extraction or signature-forgery tooling;
- instructions to attack devices you do not own.

## Reporting a vulnerability

If you find a security issue in the TV, the correct route is responsible disclosure to the manufacturer or vendor. Do not open a public issue with exploit details.

For issues in **this repository's code** (for example a parser bug, path traversal in a tool, or unsafe default), open a private security advisory or contact the maintainer through the repository host. Include:

- the affected file;
- a minimal reproduction;
- the impact;
- whether the issue can cause a write, crash or data exposure.

## Research ethics

- Test only devices you own or are explicitly authorized to test.
- Prefer read-only experiments.
- Do not write to NAND, bootloader or recovery partitions without a validated backup and recovery plan.
- Do not publish personal data, keys, certificates or proprietary firmware.
- Do not use the research to bypass paid content, DRM or regional restrictions.

## Supported versions

This repository targets the Panasonic TX-40DS500E / TX-40DSU501, KM29E chassis, firmware 3.040. Other models and firmware versions may differ.
