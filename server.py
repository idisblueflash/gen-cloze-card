#!/usr/bin/env python3
import argparse
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer


def chunk_text(text):
    """Split incoming text into non-empty, trimmed lines for chunk-ready cards."""
    lines = []
    for line in text.splitlines():
        trimmed = line.strip()
        if trimmed:
            lines.append(trimmed)
    return lines


def convert_before_hint(text):
    """Wrap the word immediately preceding hint parentheses in Anki cloze syntax."""
    counter = 0

    def replacer(match):
        nonlocal counter
        word = match.group(1)
        spacing = match.group(2)
        hint = match.group(3)

        # Ensure spacing defaults to a single space for readability.
        spacing = spacing if spacing else " "

        counter += 1
        return f"{{{{c{counter}::{word}}}}}{spacing}({hint})"

    pattern = re.compile(r"(\b(?!{{)[^\s(]+)(\s*)\(([^)]+)\)")
    return pattern.sub(replacer, text)


class EchoHandler(BaseHTTPRequestHandler):
    """Simple handler that echoes JSON payloads back to the caller."""

    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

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
        if self.path not in ("/echo", "/chunk", "/convert-before-hint"):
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
        else:
            converted = convert_before_hint(text_value)
            response_body = json.dumps({"text": converted}).encode("utf-8")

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


def main():
    parser = argparse.ArgumentParser(description="Simple echo API server.")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on.")
    args = parser.parse_args()
    run(args.port)


if __name__ == "__main__":
    main()
