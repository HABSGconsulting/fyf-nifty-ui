"""Official release dates (config/release_calendar.json), copied from MoSPI's and the RBI's own calendars."""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "config", "release_calendar.json")


def load(path=PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def upcoming(cal, today, n=6):
    """Next `n` events on or after `today`, soonest first. Never invents a date; returns fewer when the file runs out."""
    ev = [e for e in cal["events"] if date.fromisoformat(e["date"]) >= today]
    ev.sort(key=lambda e: e["date"])
    return ev[:n]


def covered_until(cal):
    return max(e["date"] for e in cal["events"])
