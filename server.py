#!/usr/bin/env python3
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from multiprocessing import Process
from pathlib import Path

from services import (
    build_cloze_deletion_csv,
    build_csv,
    chunk_text,
    convert_before_hint,
    convert_bold,
)


PROJECT_ROOT = Path(__file__).resolve().parent


class EchoHandler(BaseHTTPRequestHandler):
    """Simple handler that echoes JSON payloads back to the caller."""

    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

    def _send_csv(self, payload: bytes, filename: str):
        self.send_response(200)
        self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
        self.send_header("Content-Type", "text/csv; charset=utf-8")
        self.end_headers()
        self.wfile.write(payload)

    def _parse_json(self):
        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            content_length = 0

        if content_length <= 0:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Empty request body"}).encode("utf-8"))
            return None

        raw_body = self.rfile.read(content_length)

        try:
            payload = json.loads(raw_body)
        except json.JSONDecodeError:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Body must be valid JSON"}).encode("utf-8"))
            return None

        return payload

    def do_POST(self):
        if self.path not in (
            "/echo",
            "/chunk",
            "/convert-before-hint",
            "/convert-bold",
            "/export",
            "/cloze-deletion",
        ):
            self._set_headers(404)
            self.wfile.write(json.dumps({"error": "Not found"}).encode("utf-8"))
            return

        payload = self._parse_json()
        if payload is None:
            return

        if "text" not in payload:
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "Missing 'text' field"}).encode("utf-8"))
            return

        text_value = payload["text"]
        if not isinstance(text_value, str):
            self._set_headers(400)
            self.wfile.write(json.dumps({"error": "'text' must be a string"}).encode("utf-8"))
            return

        if self.path == "/echo":
            response_body = json.dumps({"text": text_value}).encode("utf-8")
        elif self.path == "/chunk":
            response_body = json.dumps({"chunks": chunk_text(text_value)}).encode("utf-8")
        elif self.path == "/convert-before-hint":
            converted = convert_before_hint(text_value)
            response_body = json.dumps({"text": converted}).encode("utf-8")
        elif self.path == "/convert-bold":
            converted = convert_bold(text_value)
            response_body = json.dumps({"text": converted}).encode("utf-8")
        elif self.path == "/cloze-deletion":
            response_body = build_cloze_deletion_csv(text_value)
            self._send_csv(response_body, "cloze-deletion.csv")
            return
        else:
            response_body = build_csv(text_value)
            self._send_csv(response_body, "cards.csv")
            return

        self._set_headers(200)
        self.wfile.write(response_body)

    def log_message(self, fmt, *args):
        # Mirror default logging but route through print for clarity.
        message = "%s - - [%s] %s" % (self.client_address[0], self.log_date_time_string(), fmt % args)
        print(message)

def run(port=8000):
    server_address = ("", port)
    httpd = HTTPServer(server_address, EchoHandler)
    print(f"Listening on http://localhost:{port}")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
    finally:
        httpd.server_close()


def _snapshot_files(root):
    """Capture modification times for all Python files under root."""
    snapshot = {}
    for path in root.rglob("*.py"):
        try:
            snapshot[path] = path.stat().st_mtime
        except FileNotFoundError:
            continue
    return snapshot


def run_with_reload(port=8000, interval=1.0):
    """Run the server and automatically reload on Python file changes."""
    watched_root = PROJECT_ROOT
    last_snapshot = _snapshot_files(watched_root)
    server_process = Process(target=run, args=(port,), daemon=True)
    server_process.start()

    try:
        while True:
            time.sleep(interval)
            current_snapshot = _snapshot_files(watched_root)
            if not server_process.is_alive():
                exitcode = server_process.exitcode
                print(f"Server stopped (exit code {exitcode}); restarting...")
                server_process.join(timeout=1)
                server_process = Process(target=run, args=(port,), daemon=True)
                server_process.start()
                last_snapshot = current_snapshot
                continue

            if current_snapshot != last_snapshot:
                print("Detected changes, reloading server...")
                server_process.terminate()
                server_process.join(timeout=2)
                last_snapshot = current_snapshot
                server_process = Process(target=run, args=(port,), daemon=True)
                server_process.start()
    except KeyboardInterrupt:
        print("\nStopping auto-reload server...")
    finally:
        if server_process.is_alive():
            server_process.terminate()
        server_process.join(timeout=2)


def main():
    parser = argparse.ArgumentParser(description="Simple API server with optional auto-reload.")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on.")
    parser.add_argument(
        "--watch",
        action="store_true",
        help="Automatically reload the server when Python files change.",
    )
    args = parser.parse_args()
    if args.watch:
        run_with_reload(args.port)
    else:
        run(args.port)


if __name__ == "__main__":
    main()
