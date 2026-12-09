# Tools

These scripts parse files **you** supply. They do not contain firmware, keys or certificates.

## Requirements

- Python 3.9+
- `pycryptodome` for `sddl_signature_verify.py`? No: the verifier uses only `hashlib` and integer math.
- `cryptography` for `cert_inventory.py` only.
- `theubusu/ufs-dump` for UFS2 extraction (external).
- `theubusu/sddl_dec` for `SDDL.SEC` unpacking (external; contains its own decryption key).

## Safety

- Read-only by default.
- No extracted binary is executed.
- `browser_probe.py` opens the TV browser; use only on your own TV.
- `tcp_fullscan.py` scans a host; use only with authorization.

## Scripts

### `nrc_probe.py`

```bash
python nrc_probe.py 192.0.2.10
```

Reads `/nrc/ddd.xml` and `X_GetAppList`. No key, no app launch.

### `fma5_decompress.py`

```bash
python fma5_decompress.py PEAKS.bin fma5_ufs.img
```

Decodes the 54 528 zlib blocks of `fma5` into a UFS2 image. Verifies every block is 4 096 bytes.

### `sddl_signature_verify.py`

```bash
python sddl_signature_verify.py SDDL.SEC sig_key
```

`sig_key` must come from your own extracted `fma5:/usr/local/customer_dl/sig_key` (256 bytes: modulus + exponent). The script prints the key fingerprint and verifies RSA-1024/PKCS#1 v1.5/SHA-1. It does not print the key.

### `app_manifest_analysis.py`

```bash
python app_manifest_analysis.py fma5/local/application app_manifest_matrix.csv
```

Parses `Info.plist` files and writes a CSV. No app code is copied.

### `cert_inventory.py`

```bash
python cert_inventory.py fma5/local/ajaxce/cert
```

Lists certificate subjects, issuers, validity, key sizes and SHA-256 fingerprints. It does not print private keys or raw key bytes.

### `tcp_fullscan.py`

```bash
python tcp_fullscan.py 192.0.2.10 --ports 1-65535 --concurrency 200
```

Read-only TCP connect scan. Use only on a device you own or are authorized to test.

### `browser_probe.py`

```bash
python browser_probe.py --tv 192.0.2.10 --pc 192.0.2.20 --http-port 8123 --tcp-port 45679
```

Starts a tiny HTTP server, launches the Viera browser through NRC, and sends a URL. It does not write files to the TV. The TV must be on the same LAN.

## What is not here

- `sddl_dec` and its key
- firmware images
- UFS/JFFS2 extractors
- exploit code
- DRM tools
