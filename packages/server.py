"""Loopback-only studio; serves only explicitly listed assets."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from packages.standards import render, validate, MAX_BYTES

ROOT = Path(__file__).resolve().parents[1]
ASSETS = {"/": ("apps/studio/index.html", "text/html; charset=utf-8"),
          "/studio.js": ("apps/studio/studio.js", "text/javascript; charset=utf-8"),
          "/studio.css": ("apps/studio/studio.css", "text/css; charset=utf-8")}

class Handler(BaseHTTPRequestHandler):
    def allowed_host(self):
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

    def reply(self, status, content, media):
        self.send_response(status)
        self.send_header("Content-Type", media)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-src 'self' about:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(content)

    def json_reply(self, status, data):
        self.reply(status, json.dumps(data).encode(), "application/json")

    def do_GET(self):
        if not self.allowed_host():
            self.send_error(403)
        elif self.path not in ASSETS:
            self.send_error(404)
        else:
            path, media = ASSETS[self.path]
            self.reply(200, (ROOT / path).read_bytes(), media)

    def do_POST(self):
        origin = f"http://127.0.0.1:{self.server.server_port}"
        if not self.allowed_host() or self.headers.get("Origin") != origin:
            self.send_error(403)
            return
        if self.path != "/render" or self.headers.get_content_type() != "application/json":
            self.send_error(415)
            return
        try:
            length = int(self.headers.get("Content-Length", "-1"))
            if not 0 <= length <= MAX_BYTES:
                self.send_error(413)
                return
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("source"), str):
                raise ValueError("source must be text")
            source, mode = data["source"], data.get("mode", "gfm")
            if not isinstance(mode, str):
                raise ValueError("mode must be text")
            self.json_reply(200, {"html": render(source, mode, preview=True),
                                  "diagnostics": validate(source, mode)})
        except (ValueError, UnicodeError, RecursionError):
            self.json_reply(400, {"error": "Invalid Markdown request"})

def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--port", type=int, default=8000)
    args = arg.parse_args()
    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.serve_forever()

if __name__ == "__main__":
    main()
