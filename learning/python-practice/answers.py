"""Reference answers. Try my_answers.py first, then compare."""
import csv
import re
from pathlib import Path

LEADS = Path(__file__).resolve().parents[2] / "day-01" / "leads.csv"


def count_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def conversion_rate(from_count, to_count):
    if from_count == 0:
        return 0.0
    return round(to_count / from_count * 100, 1)


def bad_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        return [n for n, row in enumerate(reader, start=2) if len(row) != len(header)]


def normalize_company(name):
    return re.sub(r"[^a-z0-9]", "", (name or "").casefold())
