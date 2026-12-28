#!/usr/bin/env python3
"""What happens to a coin a month after Upbit or Bithumb lists it.

Reads the open dataset from this repository (no dependencies, Python 3.9+):

    python3 examples/korea_listings_after_a_month.py

Data: web3coverage (https://web3coverage.com), CC BY 4.0.
"""
import csv
import io
import statistics
import urllib.request

URL = "https://raw.githubusercontent.com/web3coverage/web3-open-data/main/korea-exchange-listings/listings.csv"


def load(url=URL):
    with urllib.request.urlopen(url, timeout=30) as response:
        return list(csv.DictReader(io.StringIO(response.read().decode("utf-8"))))


def summary(rows):
    """Change from the average first-day price to day 30, for listings old enough to have it."""
    values = [float(r["day30_pct"]) for r in rows if r["day30_pct"]]
    if not values:
        return "no listings older than 30 days"
    up = sum(v > 0 for v in values)
    return f"{len(values):>4} listings, {up:>3} above the first-day price, median {statistics.median(values):+.1f}%"


if __name__ == "__main__":
    rows = load()
    print("All       ", summary(rows))
    for exchange in sorted({r["exchange"] for r in rows}):
        print(f"{exchange:<10}", summary([r for r in rows if r["exchange"] == exchange]))
