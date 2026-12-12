"""Kunlik hub xulosasi — Martekovka."""

from __future__ import annotations

from storage import Session


def fmt_clock(seconds: int) -> str:
    s = max(0, int(seconds))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"


def session_summary(ws: Session) -> str:
    return f"Markirovka: poz {int(ws.poz or 0)}"


def daily_summary(sessions: list[Session]) -> str:
    if not sessions:
        return "Markirovka: poz 0"
    total_poz = sum(int(s.poz or 0) for s in sessions)
    return f"Markirovka: poz {total_poz}"
