"""Recompute the three teaching features from the workbench exports (Python 3.10+)."""

import csv
from decimal import Decimal
from pathlib import Path


def series(case):
    path = Path(__file__).with_name(case + ".csv")
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if [int(row["period"]) for row in rows] != list(range(-44, 25)):
        raise ValueError("Expected the complete, ordered P-44 to P24 demonstration")
    # P0 is the observation anchor. Never read following_width as a feature.
    bars = []
    for row in rows[44:]:
        if row["synthetic"] != "true" or row["product"] != case:
            raise ValueError("Unexpected case")
        low, high, close = (Decimal(row[k]) for k in ("low", "high", "close"))
        if not all(v.is_finite() for v in (low, high, close)) or not 0 < low <= close <= high:
            raise ValueError("Invalid bar")
        bars.append((close, high - low))
    return bars


def main():
    a = [close for close, _ in series("A")]
    b = [close for close, _ in series("B")]
    c = [width for _, width in series("C")]
    if min(a) >= a[0]:
        raise ValueError("No drop from P0 to measure")
    recovery = (a[-1] - min(a)) / (a[0] - min(a))
    drawdown = (max(b) - b[-1]) / max(b)
    print(f"A  Recovery from the trough   {recovery:.1%}")
    print(f"B  Drawdown from the peak     {drawdown:.1%}")
    print(f"C  Range change               {c[-1] - c[-2]:+f} points")
    # The alternate previous bar in the workbench has a high of 124 and a low of 112.
    control_previous_width = Decimal(124) - Decimal(112)
    print(f"C  Flat-range control         {c[-1] - control_previous_width:+f} points")


if __name__ == "__main__":
    main()
