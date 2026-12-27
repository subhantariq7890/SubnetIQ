"""Run SubnetIQ locally: python main.py"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from subnet_calculator import analyze_subnet

STATIC = Path(__file__).resolve().parent / "static"
ROUTES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, payload):
        self.respond(status, json.dumps(payload).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        route = ROUTES.get(self.path)
        if not route:
            self.send_json(404, {"error": "Not found."})
            return
        filename, content_type = route
        self.respond(200, (STATIC / filename).read_bytes(), content_type)

    def do_POST(self):
        if self.path != "/api/analyze":
            self.send_json(404, {"error": "Not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 4096:
                raise ValueError("Invalid request size.")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict) or not isinstance(data.get("ip"), str) or not isinstance(data.get("mask"), str):
                raise ValueError("IP address and subnet must be text.")
            self.send_json(200, analyze_subnet(data["ip"], data["mask"]))
        except (ValueError, UnicodeError) as exc:
            self.send_json(400, {"error": str(exc) if not isinstance(exc, json.JSONDecodeError) else "Invalid JSON."})


def main():
    parser = argparse.ArgumentParser(description="SubnetIQ IPv4 subnet analyzer")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--cli", metavar="IP/PREFIX", help="Calculate a subnet in the terminal")
    args = parser.parse_args()
    if args.cli:
        try:
            ip, mask = args.cli.split("/", 1)
            print(json.dumps(analyze_subnet(ip, mask), indent=2))
        except ValueError as exc:
            parser.error(str(exc))
        return

    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except (OSError, OverflowError) as exc:
        parser.error(f"Could not start the server: {exc}. Try --port 8766.")
    print(f"SubnetIQ is running at http://127.0.0.1:{args.port}", flush=True)
    print("Open this address in your browser. Press Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nSubnetIQ stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
