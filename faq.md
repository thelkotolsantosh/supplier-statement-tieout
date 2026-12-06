# Frequently asked questions

## 1. Who uses this report?

An AP reviewer comparing a supplier's open balances with the ledger at month end.

## 2. Which export goes first?

Pass the supplier statement first so positive deltas mean the supplier reports more outstanding.

## 3. Which columns do I need?

Use supplier,currency,document,balance_minor in that order.

## 4. How should I encode exports?

Save CSV as UTF-8. The CLI also accepts a UTF-8 byte order mark.

## 5. Can an ID contain a comma?

Yes. Quote the field using standard CSV rules.

## 6. Do leading zeros matter?

Yes. Document 001 and document 1 remain separate keys.

## 7. Does letter case matter?

Yes. Align supplier and document identifiers across the two exports.

## 8. Can currencies mix?

Yes. Each currency has its own matching group.

## 9. Are currency codes verified?

The importer checks for three uppercase letters. Verify the actual currency in your source system.

## 10. How do I represent paise?

Enter 1250 for INR 12.50.

## 11. How are credits represented?

Use negative integers on both sides for credit balances.

## 12. Can I enter decimal values?

Convert each balance to integer minor units before importing.

## 13. How should I handle duplicate invoice lines?

Aggregate to one open balance per supplier, currency and document before running.

## 14. Can I compare separate entities?

Run each legal entity separately if identifiers overlap.

## 15. What cutoff should I choose?

Export both sources as of the same accounting date.

## 16. What counts as a match?

The full key exists in both snapshots and both balances are equal.

## 17. What does variance mean?

Both sources contain the key but report different balances.

## 18. How is delta calculated?

Subtract the ledger balance from the statement balance, using zero for an absent item.

## 19. What does null mean?

That side has no row for the key.

## 20. Can a zero delta be an exception?

Yes. A zero balance on one side with no corresponding row still requires review.

## 21. What if both files contain only headers?

The report shows zero matches and an empty exceptions list.

## 22. Where is the data stored?

SQLite holds the working data in memory for the duration of the run.

## 23. How do I retain the result?

Redirect standard output to a JSON file and retain both input snapshots.

## 24. Does an exception fail the command?

A valid comparison with exceptions succeeds. Inspect the exceptions array in automation.

## 25. What happens on invalid input?

The CLI reports the error on standard error and exits with status 2 without printing a partial report.
