"""Daily reporting and import reconciliation for a fictional order ledger."""

from datetime import date, datetime, timedelta, timezone

UTC = timezone.utc
DAY = date(2026, 1, 1)
ORDERS = (
    ("A", datetime(2026, 1, 1, tzinfo=UTC), 150),
    ("B", datetime(2026, 1, 1, 23, 59, tzinfo=UTC), 300),
    ("C", datetime(2026, 1, 2, tzinfo=UTC), 700),
)


def report(day, orders):
    """Sum integer cents for one UTC calendar date, excluding the next midnight."""
    start = datetime.combine(day, datetime.min.time(), tzinfo=UTC)
    end = start + timedelta(days=1)
    return sum(cents for _, placed, cents in orders if start <= placed < end)


def reconcile(rows):
    """Count identical (ID, cents) pairs once and reject conflicting amounts."""
    ledger = {}
    for order_id, cents in rows:
        if order_id in ledger and ledger[order_id] != cents:
            raise ValueError(order_id)
        ledger[order_id] = cents
    return sum(ledger.values())


if __name__ == "__main__":
    rows = [(key, cents) for key, _, cents in ORDERS]
    print("Daily cents", [report(DAY + timedelta(days=i), ORDERS) for i in range(3)])
    print("Imported cents", reconcile(rows + [("B", 300)]))
    try:
        reconcile(rows + [("B", 301)])
    except ValueError as error:
        print("Review order", error)
