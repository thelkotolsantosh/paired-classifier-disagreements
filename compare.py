"""Compare paired classification outcomes across evaluation slices."""
import argparse
import csv
import json
from collections import Counter, defaultdict


def compare(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["case", "slice", "truth", "baseline", "candidate"]:
        raise ValueError("expected case,slice,truth,baseline,candidate header")
    totals = Counter()
    slices = defaultdict(Counter)
    changed = []
    seen = set()
    for row in rows:
        if len(row) != 5 or any(not cell.strip() for cell in row):
            raise ValueError(f"line {rows.line_num}: expected five nonempty fields")
        case, group, truth, baseline, candidate = row
        if case in seen:
            raise ValueError(f"line {rows.line_num}: duplicate case ID")
        seen.add(case)
        outcome = {(True, True): "both_correct", (False, False): "both_wrong",
                   (True, False): "regressed", (False, True): "fixed"}[baseline == truth, candidate == truth]
        totals[outcome] += 1
        slices[group][outcome] += 1
        if outcome in ("fixed", "regressed"):
            changed.append({"case": case, "slice": group, "outcome": outcome})
    if not seen:
        raise ValueError("no evaluation cases")
    return {"cases": len(seen), "overall": totals, "slices": dict(slices), "changed": changed}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            print(json.dumps(compare(source), indent=2, sort_keys=True))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Comparison failed: {error}\n")
