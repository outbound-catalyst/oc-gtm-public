"""Apply tier rules to every company in market.csv.

Usage: python3 scripts/tier.py data/example out/tier-rules.json

Rules file (written by the best-customers skill):
  situation: rules that describe who the best customers are
  evidence:  rules that show the pain or trigger is there (signals)
  tier3:     the loose version: industry and size only

Tier 1 = all situation rules + at least one evidence rule
Tier 2 = all situation rules, no evidence yet
Tier 3 = all tier3 rules
Out    = none of the above
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def check(row, rule):
    """Return (passed, text). Missing data never passes."""
    f = rule["field"]
    v = (row.get(f) or "").strip()
    if not v:
        return False, f"{f} missing"
    if "in" in rule:
        ok = v.lower() in [x.lower() for x in rule["in"]]
        return ok, f"{f} = {v}"
    if "min" in rule or "max" in rule:
        n = num(v)
        if n is None:
            return False, f"{f} not a number"
        ok = (n >= rule.get("min", float("-inf"))) and (n <= rule.get("max", float("inf")))
        return ok, f"{f} = {v:g}" if isinstance(v, float) else f"{f} = {v}"
    if "contains_any" in rule:
        hits = [x for x in rule["contains_any"] if x.lower() in v.lower()]
        return bool(hits), f"{f}: {', '.join(hits) or 'no match'}"
    return False, f"unknown rule on {f}"


def all_pass(row, rules):
    results = [check(row, r) for r in rules]
    return all(ok for ok, _ in results) and bool(rules), [t for ok, t in results if ok]


def main():
    if len(sys.argv) < 3:
        sys.exit("Usage: python3 scripts/tier.py data/<folder> out/tier-rules.json")
    folder, rules_path = Path(sys.argv[1]), Path(sys.argv[2])
    rules = json.loads(rules_path.read_text())
    with open(folder / "market.csv", newline="", encoding="utf-8-sig") as f:
        market = list(csv.DictReader(f))

    out = []
    for row in market:
        sit_ok, sit_why = all_pass(row, rules.get("situation", []))
        ev = [check(row, r) for r in rules.get("evidence", [])]
        ev_hits = [t for ok, t in ev if ok]
        t3_ok, t3_why = all_pass(row, rules.get("tier3", []))
        if sit_ok and ev_hits:
            tier, why = "1", sit_why + ev_hits
        elif sit_ok:
            tier, why = "2", sit_why + ["no pain or trigger signal yet"]
        elif t3_ok:
            tier, why = "3", t3_why
        else:
            tier, why = "Out", ["does not match the tier 3 rules"]
        out.append({**row, "tier": tier, "reason": "; ".join(why)})

    Path("out").mkdir(exist_ok=True)
    with open("out/tiers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    counts = Counter(r["tier"] for r in out)
    print(f"{len(out)} companies tiered ({rules.get('confidence', 'confidence not set')})")
    for t in ["1", "2", "3", "Out"]:
        print(f"  Tier {t}: {counts.get(t, 0)}" if t != "Out" else f"  Out: {counts.get(t, 0)}")
    in_crm = Counter(r["tier"] for r in out if (r.get("crm_status") or "").strip())
    if in_crm:
        print("Already in the CRM per tier: " + ", ".join(f"{k} {v}" for k, v in sorted(in_crm.items())))
    print("Written to out/tiers.csv")


if __name__ == "__main__":
    main()
