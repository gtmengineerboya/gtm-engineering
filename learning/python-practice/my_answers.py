"""Python practice, Day 1. Fill in each function, then run:  python check.py
Replace the `raise NotImplementedError` line with your code."""
import csv
from pathlib import Path

LEADS = Path(__file__).resolve().parents[2] / "day-01" / "leads.csv"


def count_rows(path):
    """Return how many data rows (not counting the header) the CSV has."""
    raise NotImplementedError


def conversion_rate(from_count, to_count):
    """Return to_count / from_count as a percent rounded to 1 decimal.
    Return 0.0 if from_count is 0.  Example: (100, 20) -> 20.0"""
    if from_count ==0:
        return 0.0
    return round(to_count/from_count*100,1)
# if from_count == 0: means “if there are 0 people at this stage”.
# return 0.0 means “then give back 0.0 as the answer, and stop here”.
# Because we return early, Python never reaches the division. So it never crashes.
# Without round, the (..., 1) is just two values side by side. Python gives back the pair (20.0, 1), not the number 20.0.

def bad_rows(path):

    """Return the line numbers (header is line 1) of rows whose number of
    columns differs from the header. (Rows can have the right count and
    still be in the wrong columns; that is a different check, see Day 1.)"""
    raise NotImplementedError


def normalize_company(name):
    """Lowercase and remove everything except letters and digits.
    'Northstar Labs, Inc.' -> 'northstarlabsinc'. None -> ''."""
    raise NotImplementedError
