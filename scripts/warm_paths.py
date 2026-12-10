"""Find target accounts where someone on the team has a 1st-degree connection.

Usage: python3 scripts/warm_paths.py data/example

Reads out/tiers.csv and every connections*.csv (LinkedIn export) in the folder.
Writes out/warm-paths.csv.
"""
import csv
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

SUFFIXES = r"\b(nv|bv|bvba|srl|sa|sprl|vof|cv|comm\.?v|gmbh|ag|ltd|limited|llc|inc|sas|sarl|group|groep|holding|belgium|belgie|nederland)\b"
BUYER_WORDS = ["ceo", "founder", "owner", "zaakvoerder", "director", "directeur", "head of", "vp", "chief", "coo", "cfo"]


def norm(name):
    n = (name or "").lower()
    n = re.sub(r"[^\w\s&-]", " ", n)
    n = re.sub(SUFFIXES, " ", n)
    return re.sub(r"\s+", " ", n).strip()


def read_connections(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("First Name")), 0)
    owner = path.stem.replace("connections", "").strip("_") or "me"
    for r in csv.DictReader(lines[start:]):
        r["owner"] = owner
        yield r


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 scripts/warm_paths.py data/<folder>")
    folder = Path(sys.argv[1])
    tiers_path = Path("out/tiers.csv")
    if not tiers_path.exists():
        sys.exit("Run the fit-tiers step first (out/tiers.csv is missing).")
    with open(tiers_path, newline="", encoding="utf-8") as f:
        accounts = [a for a in csv.DictReader(f) if a["tier"] in ("1", "2")]
    conns = [c for p in sorted(folder.glob("connections*.csv")) for c in read_connections(p)]
    if not conns:
        sys.exit("No connections*.csv found. Export yours from LinkedIn first.")

    index = {}
    for a in accounts:
        index.setdefault(norm(a["name"]), a)

    rows = []
    for c in conns:
        cn = norm(c.get("Company"))
        if not cn:
            continue
        match, how = index.get(cn), "exact"
        if not match:
            best = max(index, key=lambda k: SequenceMatcher(None, k, cn).ratio(), default=None)
            if best and SequenceMatcher(None, best, cn).ratio() >= 0.88:
                match, how = index[best], "check"
        if not match:
            continue
        pos = (c.get("Position") or "").lower()
        senior = any(w in pos for w in BUYER_WORDS)
        rows.append({
            "tier": match["tier"],
            "account": match["name"],
            "connection": f"{c.get('First Name', '')} {c.get('Last Name', '')}".strip(),
            "position": c.get("Position", ""),
            "known_by": c["owner"],
            "match": how,
            "play": "direct message" if senior else "ask for a warm intro",
            "linkedin": c.get("URL", ""),
        })

    rows.sort(key=lambda r: (r["tier"], r["account"]))
    Path("out").mkdir(exist_ok=True)
    with open("out/warm-paths.csv", "w", newline="", encoding="utf-8") as f:
        fields = ["tier", "account", "connection", "position", "known_by", "match", "play", "linkedin"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    reached = {(r["tier"], r["account"]) for r in rows}
    for t in ("1", "2"):
        total = sum(1 for a in accounts if a["tier"] == t)
        warm = sum(1 for tt, _ in reached if tt == t)
        print(f"Tier {t}: {warm} of {total} accounts have a warm path")
    checks = sum(1 for r in rows if r["match"] == "check")
    if checks:
        print(f"{checks} fuzzy matches marked 'check': confirm them by hand")
    print("Written to out/warm-paths.csv")


if __name__ == "__main__":
    main()
