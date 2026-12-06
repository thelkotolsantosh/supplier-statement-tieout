"""Compare two AP open-item snapshots at a common cutoff."""
import argparse
import csv
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path

QUERY = """
SELECT supplier,currency,document,
       MAX(CASE WHEN source='statement' THEN balance END),
       MAX(CASE WHEN source='ledger' THEN balance END)
FROM item GROUP BY supplier,currency,document ORDER BY supplier,currency,document
"""


def import_items(db, source, stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["supplier", "currency", "document", "balance_minor"]:
        raise ValueError(f"{source}: unexpected header")
    for supplier, currency, document, amount in rows:
        if not supplier.strip() or not document.strip() or not re.fullmatch("[A-Z]{3}", currency):
            raise ValueError(f"{source} line {rows.line_num}: invalid item key")
        if not re.fullmatch("-?[0-9]+", amount):
            raise ValueError(f"{source} line {rows.line_num}: expected integer minor units")
        db.execute("INSERT INTO item VALUES (?,?,?,?,?)", (source, supplier, currency, document, int(amount)))


def reconcile(statement, ledger):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(Path(__file__).with_name("migrations").joinpath("001_items.sql").read_text())
        with db:
            import_items(db, "statement", statement)
            import_items(db, "ledger", ledger)
        matched = 0
        findings = []
        for supplier, currency, document, left, right in db.execute(QUERY):
            if left == right:
                matched += 1
                continue
            status = "variance"
            if left is None:
                status = "ledger_only"
            elif right is None:
                status = "statement_only"
            findings.append(dict(supplier=supplier, currency=currency, document=document,
                                 status=status, statement=left, ledger=right, delta=(left or 0)-(right or 0)))
        return dict(matched=matched, exceptions=findings)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("statement")
    parser.add_argument("ledger")
    args = parser.parse_args()
    try:
        with open(args.statement, encoding="utf-8-sig", newline="") as statement, open(
                args.ledger, encoding="utf-8-sig", newline="") as ledger:
            print(json.dumps(reconcile(statement, ledger), indent=2))
    except (OSError, ValueError, OverflowError, sqlite3.Error, csv.Error) as error:
        parser.exit(2, f"Reconciliation failed: {error}\n")


if __name__ == "__main__":
    main()
