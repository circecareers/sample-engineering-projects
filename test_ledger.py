"""Regression tests for the two exercises in the README."""

from datetime import datetime, timedelta
import unittest

from ledger import DAY, ORDERS, reconcile, report


class ReportingTests(unittest.TestCase):
    def test_start_included_end_excluded(self):
        self.assertEqual(report(DAY, (ORDERS[0], ORDERS[2])), 150)

    def test_adjacent_reports_conserve_total(self):
        first = report(DAY, ORDERS)
        second = report(DAY + timedelta(days=1), ORDERS)
        self.assertEqual((first, second), (450, 700))
        self.assertEqual(first + second, sum(row[2] for row in ORDERS))

    def test_empty_day(self):
        self.assertEqual(report(DAY + timedelta(days=2), ORDERS), 0)

    def test_distinct_orders_at_same_instant(self):
        self.assertEqual(report(DAY, (ORDERS[0], ("D", ORDERS[0][1], 30))), 180)

    def test_offset_normalized_to_utc(self):
        placed = datetime.fromisoformat("2026-01-02T01:00:00+02:00")
        self.assertEqual(report(DAY, [("E", placed, 20)]), 20)

    def test_naive_timestamp_rejected(self):
        with self.assertRaises(TypeError):
            report(DAY, [("F", datetime(2026, 1, 1), 100)])


class ReconciliationTests(unittest.TestCase):
    def test_repeat_does_not_inflate_total(self):
        rows = [(key, cents) for key, _, cents in ORDERS]
        self.assertEqual(reconcile(rows + [("B", 300)]), 1150)

    def test_same_amount_different_orders(self):
        self.assertEqual(reconcile([("A", 30), ("B", 30)]), 60)

    def test_conflict_identifies_order(self):
        with self.assertRaisesRegex(ValueError, "^B$"):
            reconcile([("B", 300), ("B", 301)])

    def test_empty_import(self):
        self.assertEqual(reconcile([]), 0)
