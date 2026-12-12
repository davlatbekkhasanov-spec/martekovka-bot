"""Kunlik hub xulosasi — Martekovka."""

from __future__ import annotations

from storage import Session


def session_summary(ws: Session) -> str:
    return f"Markirovka: poz {int(ws.poz or 0)}"


def daily_summary(sessions: list[Session]) -> str:
    if not sessions:
        return "Markirovka: poz 0"
    total_poz = sum(int(s.poz or 0) for s in sessions)
    return f"Markirovka: poz {total_poz}"
