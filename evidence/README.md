# Evidence

This folder contains **metadata**, not firmware.

Included:

- `manifest.csv` — SHA-256 of every file in this repository (docs, tools, data).
- `findings.json` — machine-readable summary of verified/static/hypothesis findings.

Not included:

- firmware images;
- extracted rootfs;
- keys, certificates, `master_key`, `crypto_key`;
- service manual pages;
- personal data or live logs.

Why: see `docs/11-what-we-cannot-share.md`.

## Reproduce a hash

```bash
sha256sum README.md docs/*.md tools/*.py data/*.csv
```

## Reproduce the firmware hash

Obtain the official archive yourself and run:

```bash
sha256sum P161_3040.zip
# expected 1C746F43B13D49F7AE4CFF5837674060FA82922E2DA1DB1AB0A4735DFD2BE179
```

Do not upload the archive to this repository.
