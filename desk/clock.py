"""The desk's clock. Use clock.now(), never datetime.now(): tests (yours and Darbni's) set the
time with the app's NOW setting, to try a morning, an embargo or the next day."""

from datetime import datetime, timedelta, timezone

from flask import current_app

# Asia/Bahrain: UTC+3 all year (Bahrain has no summer time).
BAHRAIN = timezone(timedelta(hours=3), "Asia/Bahrain")


def now() -> datetime:
    """The time in Bahrain now, or app.config["NOW"] if it is set (Bahrain time, written like
    "2026-11-24T10:00")."""
    fixed = current_app.config.get("NOW")
    if fixed:
        return datetime.fromisoformat(fixed).replace(tzinfo=BAHRAIN)
    return datetime.now(BAHRAIN)


def utc_stamp() -> str:
    """clock.now() in UTC as the database stores times, to the minute: "2026-11-24T07:00"."""
    return now().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M")


def from_utc(text: str) -> datetime:
    """A time the database stored ("2026-11-23T21:40", UTC) as Bahrain time."""
    return datetime.fromisoformat(text).replace(tzinfo=timezone.utc).astimezone(BAHRAIN)
