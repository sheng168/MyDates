#!/usr/bin/env python3
"""Tests for Date Radar /count countdown, HTML card, and OG PNG."""

from __future__ import annotations

import sys
import threading
import unittest
from datetime import datetime
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))

from card import render_html, render_png
from countdown import CountError, days_until, parse_query
from server import CountHandler

NY_NOW = datetime(2026, 8, 28, 15, 30, tzinfo=__import__("zoneinfo").ZoneInfo("America/New_York"))


class CountdownTests(unittest.TestCase):
    def test_future_days_from_new_york(self):
        result = days_until(__import__("datetime").date(2026, 10, 10), now=NY_NOW)
        self.assertEqual(result.days, 43)
        self.assertEqual(result.status, "future")
        self.assertEqual(result.days_display, "43")
        self.assertEqual(result.label, "Days until")
        self.assertEqual(result.readable_date, "Saturday, October 10, 2026")

    def test_today_is_zero(self):
        result = days_until(__import__("datetime").date(2026, 8, 28), now=NY_NOW)
        self.assertEqual(result.days, 0)
        self.assertEqual(result.status, "today")
        self.assertEqual(result.days_display, "0 / today")

    def test_past_says_passed(self):
        result = days_until(__import__("datetime").date(2026, 8, 1), now=NY_NOW)
        self.assertLess(result.days, 0)
        self.assertEqual(result.status, "past")
        self.assertEqual(result.days_display, "Passed")
        self.assertIn("passed", result.label.lower())

    def test_timezone_still_previous_calendar_day_in_new_york(self):
        # 2026-08-29 01:30 UTC is still Aug 28 evening in America/New_York.
        utc = datetime(2026, 8, 29, 1, 30, tzinfo=__import__("zoneinfo").ZoneInfo("UTC"))
        result = days_until(__import__("datetime").date(2026, 8, 28), now=utc)
        self.assertEqual(result.status, "today")

    def test_rejects_missing_and_invalid(self):
        with self.assertRaises(CountError):
            parse_query(None, "2026-10-10")
        with self.assertRaises(CountError):
            parse_query("Takeover", None)
        with self.assertRaises(CountError):
            parse_query("  ", "2026-10-10")
        with self.assertRaises(CountError):
            parse_query("Takeover", "10/10/2026")
        with self.assertRaises(CountError):
            parse_query("Takeover", "2026-13-40")


class RenderTests(unittest.TestCase):
    def test_html_card_contains_name_days_and_og_tags(self):
        query = parse_query("Takeover", "2026-10-10")
        countdown = days_until(query.target, now=NY_NOW)
        html = render_html(query, countdown, "http://example.test")
        self.assertIn("Takeover", html)
        self.assertIn("Days until", html)
        self.assertIn(">43<", html)
        self.assertIn("Saturday, October 10, 2026", html)
        self.assertIn('name="twitter:card" content="summary_large_image"', html)
        self.assertIn("og:image", html)
        self.assertIn("/count.png?name=Takeover", html)
        self.assertIn('property="og:image"', html)
        self.assertIn("<svg", html)
        self.assertNotIn("application/json", html)

    def test_png_is_real_png(self):
        query = parse_query("Takeover", "2026-10-10")
        countdown = days_until(query.target, now=NY_NOW)
        data = render_png(query, countdown)
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertGreater(len(data), 8000)


class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), CountHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        host, port = cls.server.server_address[:2]
        cls.base = f"http://{host}:{port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_count_page(self):
        qs = urlencode({"name": "Takeover", "date": "2026-10-10"})
        with urlopen(f"{self.base}/count?{qs}") as resp:
            body = resp.read().decode("utf-8")
            self.assertEqual(resp.status, 200)
            self.assertIn("text/html", resp.headers.get("Content-Type", ""))
            self.assertIn("Takeover", body)
            self.assertIn("Days until", body)
            self.assertIn("/count.png?", body)
            self.assertIn("twitter:card", body)

    def test_count_png(self):
        qs = urlencode({"name": "Takeover", "date": "2026-10-10"})
        with urlopen(f"{self.base}/count.png?{qs}") as resp:
            data = resp.read()
            self.assertEqual(resp.status, 200)
            self.assertEqual(resp.headers.get("Content-Type"), "image/png")
            self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))

    def test_missing_params_are_clean_400_html(self):
        with self.assertRaises(HTTPError) as cm:
            urlopen(f"{self.base}/count")
        err = cm.exception
        self.assertEqual(err.code, 400)
        body = err.read().decode("utf-8")
        self.assertIn("<html", body.lower())
        self.assertNotIn("{", body.split("<")[0])

    def test_invalid_date_is_clean_400_html(self):
        with self.assertRaises(HTTPError) as cm:
            urlopen(f"{self.base}/count?name=Takeover&date=not-a-date")
        err = cm.exception
        self.assertEqual(err.code, 400)
        body = err.read().decode("utf-8")
        self.assertIn("<html", body.lower())
        self.assertIn("YYYY-MM-DD", body)


if __name__ == "__main__":
    unittest.main()
