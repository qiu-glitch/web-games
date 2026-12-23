#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""同一个 Wi-Fi 一起玩用的小服务器（只用 Python 自带功能，不用安装别的）
   用法:  python3 server.py        结束: Ctrl + C
   換端口: python3 server.py 9000"""
import json, os, queue, re, socket, sys, threading, time, webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
from socketserver import ThreadingMixIn     # works on every Python 3, old ones too
from urllib.parse import parse_qs, urlsplit

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8000)
LOCK, ROOMS = threading.Lock(), {}      # game -> {player id: {"s": state, "q": queue, "t": last seen}}
MAX_BODY, MAX_PLAYERS = 4096, 16


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))     # nothing is sent; this only asks which address would be used
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def tell(app):
    with LOCK:
        room = ROOMS.get(app, {})
        for k in [k for k, v in room.items() if time.time() - v["t"] > 20]:
            room.pop(k)["q"].put(None)
        data = json.dumps({"peers": [{"id": k, "s": v["s"]} for k, v in room.items()]}, ensure_ascii=False).encode()
        for v in room.values():
            v["q"].put(data)


class Handler(SimpleHTTPRequestHandler):
    server_version = "KanjiGame"
    extensions_map = {"": "application/octet-stream", ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
                      ".json": "application/json", ".webmanifest": "application/manifest+json", ".txt": "text/plain; charset=utf-8", ".png": "image/png", ".woff2": "font/woff2"}

    def log_message(self, *a):
        pass

    def list_directory(self, path):
        self.send_error(404)

    def who(self):
        u = urlsplit(self.path)
        q = parse_qs(u.query)
        app, me = q.get("app", [""])[0], q.get("id", [""])[0]
        ok = re.fullmatch(r"[a-z]{1,12}", app) and re.fullmatch(r"[a-z0-9]{6,20}", me)
        return u.path, app, me, bool(ok)

    def reply(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path, app, me, ok = self.who()
        if path == "/api/hello":
            host = self.headers.get("Host", "")
            if not host or re.match(r"(localhost|127\.|\[)", host):
                host = "%s:%d" % (lan_ip(), PORT)
            return self.reply({"kanji": 1, "url": "http://" + host})
        if path == "/api/live":
            return self.live(app, me) if ok else self.send_error(400)
        if not re.fullmatch(r"/([\w\-]+/)?([\w\-]+(\.(html|js|json|webmanifest|png|woff2|txt))?)?", path):
            return self.send_error(404)
        super().do_GET()

    def do_POST(self):
        path, app, me, ok = self.who()
        n = int(self.headers.get("Content-Length") or 0)
        if path != "/api/state" or not ok or not 0 < n <= MAX_BODY:
            return self.send_error(400)
        try:
            s = json.loads(self.rfile.read(n).decode("utf-8"))
            assert isinstance(s, dict)
        except (ValueError, AssertionError):
            return self.send_error(400)
        with LOCK:
            p = ROOMS.get(app, {}).get(me)
            new = bool(p) and p["s"] != s
            if p:
                p["s"], p["t"] = s, time.time()
        self.reply({"ok": bool(p)})
        if new:
            tell(app)

    def live(self, app, me):
        q = queue.Queue()
        with LOCK:
            room = ROOMS.setdefault(app, {})
            if me not in room and len(room) >= MAX_PLAYERS:
                return self.send_error(503)
            room[me] = {"s": room.get(me, {}).get("s", {}), "q": q, "t": time.time()}
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(b"retry: 1000\n\n")
            tell(app)
            while True:
                try:
                    data = q.get(timeout=4)
                    while data is not None and not q.empty():
                        data = q.get_nowait()   # only the newest picture of the room matters
                    if data is None:
                        break
                    self.wfile.write(b"data: " + data + b"\n\n")
                except queue.Empty:
                    self.wfile.write(b": still here\n\n")
                self.wfile.flush()
        except OSError:
            pass
        finally:
            with LOCK:
                r = ROOMS.get(app, {})
                if r.get(me, {}).get("q") is q:
                    del r[me]
            tell(app)


class Server(ThreadingMixIn, HTTPServer):
    daemon_threads = True
    allow_reuse_address = os.name != "nt"

    def handle_error(self, *a):
        pass                                    # phones that walk away are not errors


if __name__ == "__main__":
    os.chdir(ROOT)                              # files are served from this folder
    for PORT in range(PORT, PORT + 20):
        try:
            srv = Server(("0.0.0.0", PORT), Handler)
            break
        except OSError:
            continue
    else:
        sys.exit("找不到可用的端口。换一个试试: python3 server.py 9000")
    print("\n  这台电脑:        http://localhost:%d\n  手机和其他电脑:  http://%s:%d   （连同一个 Wi-Fi）\n\n  结束: Ctrl + C\n" % (PORT, lan_ip(), PORT), flush=True)
    if "--quiet" not in sys.argv:
        threading.Timer(.6, lambda: webbrowser.open("http://localhost:%d" % PORT)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  已停止")
