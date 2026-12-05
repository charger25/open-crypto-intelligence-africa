#!/usr/bin/env python3
"""Summarize user-labelled trade outcomes from CSV; no live trading connection."""
from __future__ import annotations
import argparse
import csv
import sys
from pathlib import Path

VALID_OUTCOMES = {"win", "loss", "open", "invalid"}

def summarize(path: Path) -> dict[str, int | float]:
    counts = {name: 0 for name in VALID_OUTCOMES}
    skipped = 0
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "outcome" not in reader.fieldnames:
            raise ValueError("CSV must contain an 'outcome' column.")
        for row in reader:
            outcome = (row.get("outcome") or "").strip().lower()
            if outcome not in VALID_OUTCOMES:
                skipped += 1
            else:
                counts[outcome] += 1
    closed = counts["win"] + counts["loss"]
    rate = counts["win"] / closed * 100.0 if closed else 0.0
    return {"wins": counts["win"], "losses": counts["loss"], "open": counts["open"], "invalid": counts["invalid"], "skipped": skipped, "closed": closed, "win_rate_pct": round(rate, 2)}

def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize win/loss outcomes from a CSV file.")
    parser.add_argument("csv_file", type=Path, help="Path to input CSV")
    args = parser.parse_args()
    try:
        result = summarize(args.csv_file)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print("Outcome summary (user-supplied labels; not independently verified)")
    for label, key in [("Wins", "wins"), ("Losses", "losses"), ("Open (excluded)", "open"), ("Invalid (excluded)", "invalid"), ("Skipped", "skipped"), ("Closed", "closed")]:
        print(f"{label}: {result[key]}")
    print(f"Win rate: {result['win_rate_pct']:.2f}%")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
