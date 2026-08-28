#!/usr/bin/env python3
"""Date Radar web companion: GET /count share card and /count.png Open Graph image."""

from __future__ import annotations

import os
import sys
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))

from card import render_error_html, render_html, render_png
from countdown import CountError, days_until, parse_query

DEFAULT_PORT = 8080


def request_origin(handler: BaseHTTPRequestHandler) -> str:
    forwarded_proto = handler.headers.get("X-Forwarded-Proto")
    forwarded_host = handler.headers.get("X-Forwarded-Host")
    host = forwarded_host or handler.headers.get("Host") or "localhost"
    scheme = forwarded_proto or "http"
    return f"{scheme}://{host}"


def first_param(params: dict[str, list[str]], key: str) -> str | None:
    values = params.get(key)
    if not values:
        return None
    return values[0]


class CountHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query, keep_blank_values=True)
        path = parsed.path.rstrip("/") or "/"

        if path in ("/count", "/count.png"):
            self._handle_count(path, params)
            return
        if path == "/":
            self._redirect("/count?name=Takeover&date=2026-10-10")
            return
        self._send(404, "text/html; charset=utf-8", render_error_html("This page is not here.").encode("utf-8"))

    def _handle_count(self, path: str, params: dict[str, list[str]]) -> None:
        try:
            query = parse_query(first_param(params, "name"), first_param(params, "date"))
        except CountError as exc:
            body = render_error_html(str(exc)).encode("utf-8")
            self._send(400, "text/html; charset=utf-8", body)
            return

        countdown = days_until(query.target)
        if path.endswith(".png"):
            self._send(200, "image/png", render_png(query, countdown), cache=True)
            return

        origin = request_origin(self)
        html = render_html(query, countdown, origin)
        self._send(200, "text/html; charset=utf-8", html.encode("utf-8"))

    def _redirect(self, location: str) -> None:
        payload = b""
        self.send_response(302)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()
        if payload:
            self.wfile.write(payload)

    def _send(self, status: int, content_type: str, body: bytes, cache: bool = False) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        if cache:
            self.send_header("Cache-Control", "public, max-age=300")
        else:
            self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    port = int(os.environ.get("PORT", DEFAULT_PORT))
    server = ThreadingHTTPServer(("0.0.0.0", port), CountHandler)
    print(f"Date Radar count server on http://127.0.0.1:{port}/count?name=Takeover&date=2026-10-10", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
