# 04 — Boot chain, runtime identity and services

## Boot chain

```text
PEAKSBT (BOOT.bin)
  → FreeBSD kernel
    → /sbin/init (fma4)
      → /etc/initrc
        → TARGET=/usr/target/startrc (fma5, /usr)
          → #!/usr/bin/sash
            → initcfg
            → /usr/pie/bin/pied &
            → exec /usr/local/bin/tvsh
```

## `/etc/initrc`

Observed keys:

```text
NETWORK, NFSCLIENT, NFSSERVER, GATEWAY
HOSTNAME, HOSTADDR, NETMASK, DOMAINNAME, GATEWAYNAME
FSCK, SWAPPER, SWAPDEV, COREDUMPSIZE
RAMDISK, ETH0_DEV, ETH1_DEV
USERNAME=target
TARGET=/usr/target/startrc
#TARGET=/usr/bin/sash
```

`init` recognizes `NETWORK`, `ETH0_DEV`, `ETH1_DEV`, `GATEWAY`, `SASH`, `COREDUMPSIZE`, `HOSTNAME`, `HOSTADDR`, `NETMASK`, `NETDEV`, `DOMAINNAME`, `GATEWAYNAME`, `USERNAME`, `KLDLOAD`, `RAMDISK`, `TARGET`. It can execute `/usr/bin/sash` and prints `cannot exec sash` on failure. It reads `/etc/initrc` or `/etc/initrc_r` and `/etc/fstab` or `/etc/fstab_r`.

## `startrc`

```sh
#!/usr/bin/sash
setenv HOME /usr/target
setenv PATH /usr/local/bin:/sbin:/usr/sbin:/usr/bin:.
setenv LD_LIBRARY_PATH /usr/lib:/usr/lib/nss:/usr/local/lib:/usr/local/platinum/plugins
...
/usr/local/bin/automountd
/usr/local/bin/fifosh &
initcfg
/usr/pie/bin/pied &
exec /usr/local/bin/tvsh
```

`sash` is therefore already the boot interpreter. It is not an interactive login shell.

## Runtime identity

`/etc/pwd.db`:

| Account | uid/gid | Home |
|---|---:|---|
| `target` | 0 / 0 | `/usr/target` |
| `root` | 0 / 0 | `/root` |
| `exapl` | 2000 / 2000 | `/usr/target` |
| `remote` | 3000 / 3000 | `/usr/target` |
| `acr` | 4000 / 4000 | `/usr/target` |

`initrc` sets `USERNAME=target`; `init` uses `getpwnam_r`. The target process is therefore root-equivalent.

Files in `fma4`/`fma5` are owned by uid/gid 1001 with modes 755/644. Root can still write them. `fma4` boot args do not include `ro`; its UFS superblock has `fs_flags=0`. Runtime write access is plausible but was not tested.

## `/etc/fstab`

| Device | Mount | FS | Options | Size |
|---|---|---|---:|---:|
| `fma5` | `/usr` | UFS | `ro,noatime` | 109 056 KiB |
| `fma6` | `/lsidata` | UFS | `ro,noatime` | 512 KiB |
| `fma7` | `/auto/ajax_misc` | JFFS2 | `rw,noatime,noauto` | 1 280 KiB |
| `fma8` | `/auto/si` | JFFS2 | `rw,noatime,noauto` | 12 288 KiB |
| `fma9` | `/auto/transient` | JFFS2 | `rw,noatime,noauto` | 44 288 KiB |
| `fma10` | `/auto/apps_transient` | JFFS2 | `rw,noatime,noauto` | 19 200 KiB |
| `fma11` | `/auto/gemstar` | JFFS2 | `rw,noatime,noauto` | 4 096 KiB |
| `fma12` | `/auto/vcbnr` | JFFS2 | `rw,noatime,noauto` | 3 072 KiB |
| `fma13` | `/auto/resume` | JFFS2 | `rw,noatime,noauto` | 10 240 KiB |
| `fma14` | `/auto/platinum_transient` | JFFS2 | `rw,noatime,noauto` | 25 600 KiB |
| `fma16` | `/work` | JFFS2 | `rw,noatime` | 8 192 KiB |
| `fma17` | `/auto/nv` | JFFS2 | `rw,noatime,noauto` | 2 048 KiB |
| `fma18` | `/data` | UFS | `ro,noatime` | 90 112 KiB |
| `fma19` | `/auto/edata` | JFFS2 | `rw,noauto` | 1 280 KiB |
| `fma20` | `/auto/apps_nv` | JFFS2 | `rw,noatime,noauto` | 40 960 KiB |
| `fma22` | `/auto/ajaxce` | JFFS2 | `rw,noatime,noauto` | 4 096 KiB |
| `fma23` | `/auto/platinum_nv` | JFFS2 | `rw,noatime,noauto` | 20 480 KiB |
| `tmpfs` | `/tmp` | tmpfs | `rw` | RAM |
| `tmpfs` | `/usr/jail/tmp` | tmpfs | `rw,size=65536` | 64 MiB |

`fma15`, `fma21`, `fma24`, `fma25` are declared but not mounted by this fstab.

## Services

`tvsh` references and can start:

`pied`, `surfer`, `gserver`, `gtsvr2`, `gtsvr3`, `mini_sh`, `ciplus`, `usbd`, `ipnetd`, `satipc`, `dlnad`, `camerad`, `sppa`, `dsmcc`, `dsmcc2`, `logger`, `satips`, `freetimed`, `streamd`, `bluetoothd`, `customer_download`, `sync_time`, `rsvcron`, `oadlcron`, `ssu`, `bg_scan`, `sat_scan_cont`, `copy_proc`, `gpploader`, `adjmode`, `factory`, `adjust`, `bidicomd`, `factory_acaging`, `shipment`, `init_format`, `sd_download`, `logget`, `auto_setup`, `freesat_scan`, `lsp_mgr`, `thttpd`, `app_upd`, `nmbd`, `smbd`, `smbfsd`, `user_agentd`, `csearch_srv`, `platinum`, `rcmlogup`, `syncusr`, `infobar`, `minidom`, `mcastd`.

Static roles:

| Service | Role | Required? |
|---|---|---|
| `pied` | image/audio/PEAKS/ADAMA | yes |
| `tvsh` | main TV application | yes |
| `surfer` | UI/GLISP/browser | yes for UI |
| `gserver` | graphics/HTTP/apps | yes for UI |
| `mini_sh` | UI shell | yes for UI |
| `dlnad` | DLNA/UPnP, NRC | optional network |
| `streamd` | DLNA/DTCP streaming | optional network |
| `ipnetd` | network/P2P | optional network |
| `usbd` | USB/SD | optional |
| `app_upd` | app updates | optional |
| `ssu` | firmware update | optional |
| `customer_download` | network firmware update | optional |
| `sd_download` | SD firmware update | optional |
| `netflix` | Netflix | optional |
| `freetimed`/`btop` | Freetime | optional |
| `mcastd`/`mcast_player` | mirroring | optional |
| `satipc` | SAT>IP | optional |
| `ciplus` | CI+ | optional |
| `smbd`/`nmbd`/`smbfsd` | SMB | optional |
| `thttpd` | local HTTP | optional |
| `logger` | logs | optional |
| `adjust`/`factory`/`shipment`/`init_format` | service/factory | service only |

No service was disabled. The table is a static map, not a tested optimization.

## Optimization notes

Possible reductions (not tested):

- disable DLNA/streaming if unused;
- disable Wi-Fi if wired;
- disable Netflix/Freetime/BTOP if unused;
- disable update daemons if the TV is offline;
- disable SMB/CI+ if unused;
- reduce logging;
- clean `/work` and `/auto/transient`.

Any change requires a write primitive and a backup. Do not edit `initrc` without a NAND restore path.
