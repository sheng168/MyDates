"""America/New_York day-count for Date Radar share cards."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime
from typing import Literal
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
DATE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")

Status = Literal["future", "today", "past"]


@dataclass(frozen=True)
class CountQuery:
    name: str
    target: date
    date_param: str


@dataclass(frozen=True)
class Countdown:
    days: int
    status: Status
    readable_date: str

    @property
    def days_display(self) -> str:
        if self.status == "today":
            return "0 / today"
        if self.status == "past":
            return "Passed"
        return str(self.days)

    @property
    def label(self) -> str:
        if self.status == "past":
            return "This date has passed"
        return "Days until"


class CountError(ValueError):
    """Invalid or missing name/date query params."""


def parse_date_param(value: str | None) -> date:
    if value is None or not value.strip():
        raise CountError("Missing date. Use YYYY-MM-DD, for example 2026-10-10.")
    raw = value.strip()
    match = DATE_RE.fullmatch(raw)
    if not match:
        raise CountError("Date must be YYYY-MM-DD, for example 2026-10-10.")
    year, month, day = (int(part) for part in match.groups())
    try:
        return date(year, month, day)
    except ValueError as exc:
        raise CountError("That calendar date is not valid.") from exc


def parse_name_param(value: str | None) -> str:
    if value is None:
        raise CountError("Missing name.")
    name = " ".join(value.split())
    if not name:
        raise CountError("Missing name.")
    if len(name) > 80:
        raise CountError("Name is too long.")
    return name


def parse_query(name: str | None, date_param: str | None) -> CountQuery:
    parsed_name = parse_name_param(name)
    target = parse_date_param(date_param)
    return CountQuery(name=parsed_name, target=target, date_param=target.isoformat())


def today_in_ny(now: datetime | None = None) -> date:
    current = now if now is not None else datetime.now(NY)
    if current.tzinfo is None:
        current = current.replace(tzinfo=NY)
    return current.astimezone(NY).date()


def readable_date(target: date) -> str:
    return target.strftime("%A, %B ") + str(target.day) + target.strftime(", %Y")


def days_until(target: date, now: datetime | None = None) -> Countdown:
    remaining = (target - today_in_ny(now)).days
    if remaining > 0:
        status: Status = "future"
    elif remaining == 0:
        status = "today"
    else:
        status = "past"
    return Countdown(days=remaining, status=status, readable_date=readable_date(target))
