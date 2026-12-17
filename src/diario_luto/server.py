"""Local HTTP server (127.0.0.1 only, stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import analyze_json, demo
from .web import PAGE

PORT = 11820


def handle(method, path, body=b""):
    """Pure request handler: returns (status, content_type, bytes)."""
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps(
            {"ok": True, "agente": "ara1182", "porta": PORT}).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(demo()).encode()
    if method == "POST" and path == "/api/journal":
        try:
            return 200, "application/json", json.dumps(analyze_json(body.decode())).encode()
        except Exception as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
    return 404, "application/json", b'{"error":"not found"}'


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        status, ctype, payload = handle(method, self.path, body)
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve():
    print("ARA 1182 at http://127.0.0.1:%d" % PORT)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
