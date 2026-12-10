"""Load the CSVs in a data folder into a local SQLite database (gtm.db).

Usage: python3 scripts/load.py data/example
"""
import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = {
    "customers.csv": "customers",
    "lost_deals.csv": "lost_deals",
    "market.csv": "market",
}


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def read_connections(path):
    """LinkedIn exports start with a few note lines before the header."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("First Name")), 0)
    rows = list(csv.DictReader(lines[start:]))
    owner = path.stem.replace("connections", "").strip("_") or "me"
    out = []
    for r in rows:
        out.append({
            "owner": owner,
            "first_name": r.get("First Name", ""),
            "last_name": r.get("Last Name", ""),
            "url": r.get("URL", ""),
            "email_address": r.get("Email Address", ""),
            "company": r.get("Company", ""),
            "position": r.get("Position", ""),
            "connected_on": r.get("Connected On", ""),
        })
    return out


def insert(con, table, rows):
    if not rows:
        return 0
    cols = [c[1] for c in con.execute(f"PRAGMA table_info({table})")]
    keep = [c for c in rows[0].keys() if c in cols]
    q = f"INSERT OR REPLACE INTO {table} ({','.join(keep)}) VALUES ({','.join('?' * len(keep))})"
    con.executemany(q, [[(r[c] if r[c] != "" else None) for c in keep] for r in rows])
    return len(rows)


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 scripts/load.py data/<folder>")
    folder = Path(sys.argv[1])
    con = sqlite3.connect(ROOT / "gtm.db")
    con.executescript((ROOT / "scripts" / "schema.sql").read_text())
    for name, table in TABLES.items():
        p = folder / name
        if p.exists():
            con.execute(f"DELETE FROM {table}")
            print(f"{table}: {insert(con, table, read_csv(p))} rows")
    con.execute("DELETE FROM connections")
    total = 0
    for p in sorted(folder.glob("connections*.csv")):
        total += insert(con, "connections", read_connections(p))
    print(f"connections: {total} rows")
    con.commit()
    print(f"Loaded into {ROOT / 'gtm.db'}")


if __name__ == "__main__":
    main()
