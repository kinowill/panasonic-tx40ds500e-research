# 07 — Applications, manifests and `app_upd`

## Manifest inventory

`fma5:/usr/local/application/*/Info.plist` contains **121 manifests**. `target/apps/all.dat` contains **119 product IDs**.

| Indicator | Count |
|---|---:|
| Manifests | 121 |
| IDs in `all.dat` | 119 |
| `all.dat` IDs without manifest | 2 (`home`, `0387878700000031`) |
| Manifests outside `all.dat` | 4 (`coming_soon`, `installer`, `installing`, `nv_full`) |
| `removable=true` | 77 |
| `removable=false` | 21 |
| `removable` absent | 23 |
| `restricted=true` | 0 |
| `lockable=true` | 84 |
| `ignore_app=true` | 14 |
| `latest_check=true` | 94 |
| `priority=3001` | 91 |
| Country rows in `apps_list.dfl` | 35 |
| Home screens (`screen*.dfl`) | 5 |

## Modules

| Module | Apps |
|---|---:|
| `ajaxceplay` | 90 |
| none | 15 |
| `btop` | 4 |
| `mplayer` | 3 |
| `multi_screen` | 2 |
| `netflix` | 1 |
| `tvplayer` | 1 |
| `epg_pal` | 1 |
| `menu` | 1 |
| `viera_link` | 1 |
| `csearch` | 1 |
| `mcast_player` | 1 |

## Non-removable apps (`removable=false`, 21)

Netflix, BBC iPlayer, maxdome, Web Browser, the market/disclaimer/ad entries, Dates, Calendar, Bookmarks, `coming_soon`, `installer`, `installing`, `nv_full`.

14 of these are `ignore_app=true` (hidden from the normal UI): markets, ad, disclaimer, installer, Dates, Calendar, one Bookmarks entry.

## Removable apps (`removable=true`, 77)

Mostly AjaxCE market apps: Amazon Instant Video, Dailymotion, Wuaki.tv, MEGOGO, Viewster, CHILI, Pathé Thuis, Videociety, Zoomby, tvzavr, ivi.ru, TuneIn, AUPEO!, Deezer, tagesschau, Bild, euronews, FRANCE 24, RTVE, Meteonews, AccuWeather, Associated Press, YouTube, etc.

`removable=true` is a policy flag, not proof that the app is installed on a given TV. `all.dat` and country lists select the actual set.

## Native apps without a `removable` flag (23)

TV (`tvplayer`), TV Guide (`epg_pal`), Main Menu (`menu`), Recorded TV/Media Server/Media Player (`mplayer`), VIERA Link, Picture in Picture/Multi Window (`multi_screen`), Search (`csearch`), Mirroring (`mcast_player`), Freetime apps (`btop`), Clock, Photo Frame, Notes, Timer, Event Timer, World Clock, Bookmarks.

These are structurally tied to the TV UI; the flag is absent rather than false.

## Country selection

`apps_list.dfl` has 35 country rows. Examples:

- `UK,OTHER`: Apps Market, Screen Market, VIERA Link, Media Player, Media Server, TV Guide, Web Browser, Netflix, BBC iPlayer, BBC News, BBC Sport, YouTube, Wuaki.tv, Meteonews, Amazon, Recorded TV, Multi Window…
- `FR,OTHER`: same base + YouTube, Wuaki.tv, Meteonews, Deezer, aufeminin.TV, ARTE, Univers NRJ, CineTrailer…
- `DE,OTHER`: maxdome, Wuaki.tv, YouTube, Meteonews, Eurosport, ARTE, Amazon, tagesschau, WATCHEVER…

`screen0.dfl`–`screen4.dfl` define the home screens: full TV, zapping, Freetime, lifestyle, info.

## NRC mapping (11 apps observed on the TV)

| NRC app | Product ID | Module |
|---|---|---|
| Apps Market | `0387878700000062` | `ajaxceplay` |
| Screen Market | `0387878700000064` | `ajaxceplay` |
| VIERA Link | `0387878700000016` | `viera_link` |
| Media Player | `0387878700000032` | `mplayer` |
| Media Server | `0387878700000014` | `mplayer` |
| TV Guide | `0387878700000003` | `epg_pal` |
| Web Browser | `0077777700140002` | none (`surfer`) |
| Netflix | `0010000200000001` | `netflix` |
| Mirroring | `0387878700000049` | `mcast_player` |
| Main Menu | `0387878700000009` | `menu` |
| TV | `0387878700000001` | `tvplayer` |

## `app_upd`

`/usr/local/bin/app_upd` (93 212 bytes) handles app updates:

- sockets `/tmp/app_upd_sock`, `/tmp/app_upd_rsock`, `/tmp/app_upd_oneshotsock`;
- journal `/usr/local/apps_nv/app_upd/journal/`;
- HTTPS with `format_version`, `sha1_id`, `error_no`;
- `appinfo.pub.der`, `app_upd_cacert.pem`;
- AES-128 `Salted__`;
- `Info.plist`, `apps_list`, `apps_nv_version.txt`.

No unsigned local sideload path was observed.

## App framework

- Built-in apps: `/usr/local/application/<product_id>/Info.plist`.
- Installed apps: `/usr/local/apps_nv` → `/auto/apps_nv` (fma20, rw).
- AjaxCE apps are HTML/JS, loaded by `ajaxceplay` with `boot_url=/data/startup/ssl/app_loader.js?product_id=...`.
- Native modules: `netflix`, `tvplayer`, `epg_pal`, `mplayer`, `viera_link`, `multi_screen`, `csearch`, `mcast_player`, `btop`.
- GLISP UI: `/usr/local/glisp`, `/usr/local/slisp`.

No public SDK was found. `app_loader.js` lives in `fma18` (`/data`), which is not in the public update payload.

## Data

`data/app_manifest_matrix.csv` contains the 121 rows: product ID, title, module, priority, removable, restricted, lockable, ignore_app, latest_check, boot_url, arg.

No app code or package is included.
