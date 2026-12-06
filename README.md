# Supplier Statement Tieout

An offline month-end review for accounts payable teams. Match supplier statement balances to the AP open-item ledger, then investigate missing invoices, unapplied credits and amount differences.

## Quick start

Download the source and keep the migrations directory beside tieout.py. From the repository root, use Python 3.9+ with its bundled SQLite module:

    python tieout.py examples/statement.csv examples/ledger.csv
    python -m unittest discover -s tests -v

The sample matches INV-101. INV-102 is 3,000 paise higher on the statement. Credit CR-7 appears only on the statement, and INV-103 appears only in the ledger.

## Data contract and review

Use two UTF-8 CSV files with the exact sample header. Use the same cutoff, legal entity, supplier mapping and sign convention. Each source has one outstanding balance per supplier, three-letter uppercase currency code and document ID. IDs match exactly. Convert amounts to signed integer minor units, e.g. 12.50 INR becomes 1250. Credits are negative. The importer validates both inputs in one transaction against migrations/001_items.sql.

The report counts equal balances and lists every exception with both source amounts. Null indicates absence. Delta is statement minus ledger, treating an absent side as zero for arithmetic. Even a zero-balance item present on just one side is reported. Review against original documents before adjusting the ERP. This module performs reconciliation only.

## Operations

Inputs stay local in a temporary in-memory database. Redirect stdout to retain the JSON report. Archive the program version and both snapshots with matching cutoff metadata to reproduce it. Restrict exports and reports using filesystem permissions. See [FAQ](faq.md) for troubleshooting.
