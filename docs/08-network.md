# 08 — Network services and the Viera browser

All tests described here were read-only on an owned TV. Use `<TV_IP>` in place of a real address when reproducing.

## Ports

A full TCP connect scan (1–65535) on firmware 3040 found:

| Port | State | Role |
|---:|---|---|
| 7501 | open | DLNA/media |
| 55000 | open | NRC, DMS, DMR |
| 55100 | open | application/vector socket |
| 55101 | open | new, sends `00 00 00 01` on connect; role unknown |
| 55200 | open | event server |

Ports 80, 443, 8080, 9080 were closed.

`55101` is not a shell. It sends a 4-byte value and waits. No authentication banner was observed.

## NRC

`GET /nrc/ddd.xml` returns:

- friendlyName `40DS500_Series`
- modelName `Panasonic VIErA`
- modelNumber `S500`
- `X_VERSION` `NRC-3.00`
- `X_DEVICE_TYPE` `DTV`
- `X_KEY_TYPE` `PAL-41,PAL-21,PAL-1`
- capabilities include `VR_DMR,VR_DMS,VR_VECTOR,VR_BROWSER,VR_LAUNCH,VR_MEDIADMS,VR_LVDMS,VR_UPDMS,VR_TUNER1,VR_TVMUTE,VR_MES,VR_UPBROWSER`

SCPD actions:

`X_SendKey`, `X_SendString`, `X_GetInputMode`, `X_GetKeyboardType`, `X_GetVectorInfo`, `X_GetGamepadInfo`, `X_GetAppInfo`, `X_GetAppList`, `X_LaunchApp`, `X_ConnectApp`, `X_QueryApp`, `X_GetEventServerUrl`.

`X_GetEncryptSessionId` is absent on this 2016 model: NRC is unencrypted.

Read-only examples:

- `X_GetInputMode` → `rc-mode`
- `X_GetKeyboardType` → `none`
- `X_GetVectorInfo` → `X_PortNumber=55100`
- `X_GetEventServerUrl` → `http://<TV_IP>:55200/event`
- DMR `GetMute` → `0`
- DMR `GetVolume` → `20`
- `X_GetAppList` → 11 apps

NRC is application control, not a shell.

## Viera browser launch

Confirmed protocol:

```text
1. X_LaunchApp
   X_AppType=vc_app
   X_LaunchKeyword=resource_id=1063

2. X_ConnectApp
   X_AppType=vc_app
   X_SessionId=<from response>
   X_ConnectKeyword=<any label>
   X_ConnectAddr=<PC_IP>:<TCP_PORT>

3. The TV opens a TCP connection to the PC.

4. Wait ~2 seconds after accept.

5. Send:
   F4 01 01 00 00 00 00 <len(url)> <url ASCII> 00

6. The TV replies:
   F4 01 02 01 00 00 00 00
```

The browser loads the URL and executes JavaScript. User-Agent:

```text
Mozilla/5.0 (X11; FreeBSD; U; Viera; fr-FR)
AppleWebKit/537.11 (KHTML, like Gecko)
Viera/3.18.1 Chrome/23.0.1271.97 Safari/537.11
```

### Local file access

An HTTP page that tries XHR to:

- `file:///etc/passwd`
- `file:///data/startup/ssl/app_loader.js`
- `file:///nv/demo/home-screen.js`
- `file:///proc/self/cmdline`
- `file:///usr/target/version.txt`

gets `NETWORK_ERR: XMLHttpRequest Exception 101`. No local file read was obtained.

The browser is therefore a **personalization surface** (dashboard, kiosk, information page), not a file browser or shell.

## DMS/DMR

- `/dms/ddd.xml`: MediaServer, `DMS-1.00`, capabilities `MEDIA_FILE_1_0,LIVEVIEW_1_0`.
- `/dmr/ddd.xml`: MediaRenderer.
- `/dmr/control_0`: `GetMute`/`GetVolume` work.
- `/dms/control_0`: `GetSystemUpdateID`/`GetProtocolInfo` return `403` without a session/authorization.

`CreateObject` is in the SCPD. It was not tested because it is a write operation.

## Security notes

- NRC is unencrypted on this model; anyone on the LAN can send keys/app commands.
- The browser engine is old (WebKit 537.11 / Chrome 23).
- Default update metadata URLs use HTTP.
- Do not expose the TV to the public internet.
- Do not use these interfaces on a device you do not own.

## Tools

- `tools/nrc_probe.py` — read-only ddd.xml + app list.
- `tools/browser_probe.py` — launch a URL on your own TV; no file writes.
- `tools/tcp_fullscan.py` — authorized read-only scan.
