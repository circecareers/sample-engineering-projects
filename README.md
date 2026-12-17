# Sample engineering projects

Two small exercises share a fictional order ledger. Paste each example into a separate Python 3 session. Both use only the standard library.

## 1. Build a daily report

The store reports in UTC. A sale at midnight belongs to the day that just started. All amounts are integer cents.

```python
from datetime import datetime, timedelta, timezone

day = datetime(2026, 1, 1, tzinfo=timezone.utc)
orders = [
    ("A", day, 150),
    ("B", day + timedelta(hours=23, minutes=59), 300),
    ("C", day + timedelta(days=1), 700),
]

def report(start, rows):
    end = start + timedelta(days=1)
    return sum(cents for _, placed, cents in rows if start <= placed < end)

totals = [report(day + timedelta(days=i), orders) for i in range(3)]
assert totals == [450, 700, 0]
assert sum(totals) == sum(row[2] for row in orders)
print(totals)
```

Expected output is `[450, 700, 0]`. Try making the upper bound inclusive. The first assertion catches the midnight order being counted twice.

## 2. Reconcile an import

A file import can repeat an order. Count an identical repeat once and flag conflicting amounts for review.

```python
def reconcile(rows):
    ledger = {}
    for order_id, cents in rows:
        if order_id in ledger and ledger[order_id] != cents:
            raise ValueError(order_id)
        ledger[order_id] = cents
    return sum(ledger.values())

rows = [("A", 150), ("B", 300), ("C", 700)]
assert reconcile(rows + [("B", 300)]) == 1150
try:
    reconcile(rows + [("B", 301)])
except ValueError as error:
    print("Review order", error)
else:
    raise AssertionError("Conflicting amount went unnoticed")
```

Expected output is `Review order B`. For a follow-up, collect all conflicts in a single pass and return their IDs separately from the total.

See the [review checklist](https://github.com/circecareers/engineering-standards) for handoff guidance. Learn about [Circe Careers](https://circecareer.com) and our engineering pods.
