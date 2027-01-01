import json
import os
import sys
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from shipping.rates import calculate_shipping

REQUESTS_TOTAL = 0


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        global REQUESTS_TOTAL
        parsed = urlparse(self.path)
        if parsed.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok\n")
            return
        if parsed.path == "/stats":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"requests_total": REQUESTS_TOTAL}).encode() + b"\n")
            return
        if parsed.path == "/quote":
            REQUESTS_TOTAL += 1
            qs = parse_qs(parsed.query)
            weight = float(qs.get("weight", ["1.0"])[0])
            zone = qs.get("zone", ["DOMESTIC"])[0]
            try:
                cost = calculate_shipping(weight, zone)
            except Exception as exc:
                tb = traceback.format_exc()
                print(f"ERROR: unhandled exception in shipping.calculate_shipping: {type(exc).__name__}: {exc}\n{tb}", file=sys.stderr, flush=True)
                self.send_response(500)
                self.end_headers()
                self.wfile.write(f"error: {type(exc).__name__}: {exc}\n".encode())
                return
            self.send_response(200)
            self.end_headers()
            self.wfile.write(f"cost={cost:.2f}\n".encode())
            return
        self.send_response(404)
        self.end_headers()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8082"))
    srv = HTTPServer(("", port), Handler)
    print(f"sentinel-fixture-py listening on :{port}", flush=True)
    srv.serve_forever()
