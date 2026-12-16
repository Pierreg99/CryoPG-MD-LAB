"""Loopback HTTP contract; no external network or browser dependency."""
import http.client
import json
import threading
import unittest
from http.server import HTTPServer
from packages.server import Handler

class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.host = f"127.0.0.1:{cls.server.server_port}"
        cls.origin = "http://" + cls.host

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join(timeout=5)
        cls.server.server_close()

    def request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            conn.request(method, path, body=body, headers=headers or {})
            response = conn.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            conn.close()

    def post(self, payload, **overrides):
        headers = {"Content-Type": "application/json", "Origin": self.origin}
        headers.update(overrides)
        return self.request("POST", "/render", json.dumps(payload).encode(), headers)

    def test_assets_and_csp(self):
        for path in ("/", "/studio.js", "/studio.css"):
            status, headers, body = self.request("GET", path)
            self.assertEqual(status, 200)
            self.assertTrue(body)
            self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
            self.assertIn("default-src 'none'", headers["Content-Security-Policy"])

    def test_path_allowlist(self):
        for path in ("/requirements.txt", "/../README.md", "/%2e%2e/README.md"):
            self.assertEqual(self.request("GET", path)[0], 404)

    def test_foreign_host(self):
        self.assertEqual(self.request("GET", "/", headers={"Host": "example.com"})[0], 403)

    def test_foreign_origin(self):
        self.assertEqual(self.post({"source": "# x"}, Origin="https://example.com")[0], 403)

    def test_missing_origin(self):
        self.assertEqual(self.request("POST", "/render", b"{}", {"Content-Type": "application/json"})[0], 403)

    def test_invalid_payloads(self):
        for payload in ([], {"source": 1}, {"source": "x", "mode": "bad"}, {"source": "x", "mode": []}):
            self.assertEqual(self.post(payload)[0], 400)

    def test_preview_contract(self):
        status, _, body = self.post({"source": "# Title\n\n### Jump\n\n[link](https://example.com)\n\n<script>x</script>"})
        self.assertEqual(status, 200)
        result = json.loads(body)
        self.assertIn("<h1>Title</h1>", result["html"])
        self.assertNotIn("href=", result["html"])
        self.assertNotIn("<script>", result["html"])
        self.assertEqual(result["diagnostics"][0]["line"], 3)

    def test_size_rejection(self):
        self.assertEqual(self.post({"source": "x" * 1_000_001})[0], 413)

    def test_media_rejection(self):
        self.assertEqual(self.post({"source": "x"}, **{"Content-Type": "text/plain"})[0], 415)
