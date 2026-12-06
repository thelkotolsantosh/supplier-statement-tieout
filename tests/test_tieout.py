import sqlite3
import unittest
from io import StringIO
from tieout import reconcile


def stream(rows):
    return StringIO("supplier,currency,document,balance_minor\n" + rows)


class TieoutTests(unittest.TestCase):
    def test_signed(self):
        r = reconcile(stream("s,INR,c,-200"), stream("s,INR,c,-100"))
        self.assertEqual(r["exceptions"][0]["delta"], -100)

    def test_exact(self):
        self.assertEqual(reconcile(stream("s,USD,i,1"), stream("s,USD,i,1")), dict(matched=1, exceptions=[]))

    def test_zero_missing(self):
        item = reconcile(stream("s,USD,i,0"), stream(""))["exceptions"][0]
        self.assertEqual((item["status"], item["ledger"]), ("statement_only", None))

    def test_currency_isolation(self):
        items = reconcile(stream("s,EUR,i,1"), stream("s,USD,i,1"))["exceptions"]
        self.assertEqual([x["status"] for x in items], ["statement_only", "ledger_only"])

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            reconcile(stream("s,INR,i,1\ns,INR,i,1"), stream(""))

    def test_decimal(self):
        with self.assertRaises(ValueError):
            reconcile(stream("s,USD,i,1.1"), stream(""))
