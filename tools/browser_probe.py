#!/usr/bin/env python3
"""Launch the Viera browser through NRC and send it a URL.

Confirmed on TX-40DS500E firmware 3040:
  1. X_LaunchApp resource_id=1063
  2. X_ConnectApp with a TCP address
  3. wait ~2 s after accept
  4. send F4 01 01 00 00 00 00 <len> <url> 00

Use only on your own TV. This script does not write files to the TV.
"""

import argparse
import http.server
import re
import socket
import socketserver
import sys
import threading
import time
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

URN = "urn:panasonic-com:service:p00NetworkControl:1"

PAGE = b"""<!doctype html><html><head><meta charset="utf-8"></head><body>
<h1>Viera research probe</h1>
<script>
new Image().src='/hit?type=load&ua='+encodeURIComponent(navigator.userAgent)+'&href='+encodeURIComponent(location.href);
</script></body></html>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        print("HTTP", self.path, self.headers.get("User-Agent", "")[:120], flush=True)
        body = PAGE if self.path.startswith("/probe") else b"ok"
        self.send_response(200)
        self.send_header("Content-Type", "text/html" if body is PAGE else "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


def soap(host, action, params="", port=55000, timeout=10):
    body = (
        '<?xml version="1.0" encoding="utf-8"?>'
        '<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" '
        's:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/">'
        "<s:Body>"
        f'<u:{action} xmlns:u="{URN}">{params}</u:{action}>'
        "</s:Body></s:Envelope>"
    ).encode("utf-8")
    req = urllib.request.Request(
        f"http://{host}:{port}/nrc/control_0",
        data=body,
        method="POST",
        headers={
            "Content-Type": 'text/xml; charset="utf-8"',
            "SOAPACTION": f'"{URN}#{action}"',
            "User-Agent": "tx40ds500e-research/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser(description="Launch a URL in the Viera browser")
    ap.add_argument("--tv", required=True, help="TV IPv4/hostname")
    ap.add_argument("--pc", required=True, help="PC IPv4 reachable by the TV")
    ap.add_argument("--http-port", type=int, default=8123)
    ap.add_argument("--tcp-port", type=int, default=45679)
    ap.add_argument("--url", help="URL to open; if omitted, serve /probe")
    ap.add_argument("--keep-open", action="store_true", help="do not send RETURN at the end")
    args = ap.parse_args()

    httpd = Server((args.pc, args.http_port), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    print("HTTP", args.pc, args.http_port, flush=True)

    try:
        resp = soap(args.tv, "X_LaunchApp",
                    "<X_AppType>vc_app</X_AppType>"
                    "<X_LaunchKeyword>resource_id=1063</X_LaunchKeyword>")
        match = re.search(r"<X_SessionId>(.*?)</X_SessionId>", resp)
        session = match.group(1) if match else ""
        print("session:", session, flush=True)

        srv = socket.socket()
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind(("0.0.0.0", args.tcp_port))
        srv.listen(1)
        srv.settimeout(20)

        connect = soap(
            args.tv, "X_ConnectApp",
            "<X_AppType>vc_app</X_AppType>"
            f"<X_SessionId>{session}</X_SessionId>"
            "<X_ConnectKeyword>tx40ds500e-research</X_ConnectKeyword>"
            f"<X_ConnectAddr>{args.pc}:{args.tcp_port}</X_ConnectAddr>",
        )
        print("connect:", re.sub(r"\s+", " ", connect)[:300], flush=True)

        conn, addr = srv.accept()
        print("TV connected:", addr, flush=True)
        time.sleep(2.0)
        url = args.url or f"http://{args.pc}:{args.http_port}/probe"
        packet = bytes([0xF4, 0x01, 0x01, 0x00, 0x00, 0x00, 0x00, len(url)]) + url.encode() + b"\x00"
        conn.sendall(packet)
        print("sent:", url, flush=True)
        try:
            ack = conn.recv(4096)
            print("ack:", ack.hex(), flush=True)
        except Exception:
            pass
        conn.close()
        srv.close()

        time.sleep(5)
        if not args.keep_open:
            try:
                soap(args.tv, "X_SendKey", "<X_KeyEvent>NRC_RETURN-ONOFF</X_KeyEvent>")
            except Exception as exc:
                print("return key error:", exc, flush=True)
    except Exception as exc:
        print("error:", type(exc).__name__, exc, flush=True)
        return 2
    finally:
        httpd.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
