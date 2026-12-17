# Which day owns a midnight order?

[Circe Careers](https://circecareer.com) · [Review checklist](https://github.com/circecareers/engineering-standards) · [CI runs](https://github.com/circecareers/sample-engineering-projects/actions)

Two Python exercises use the same fictional store. All amounts are integer cents. The examples contain no client records and need no external services.

## Run both exercises

From the repository root, use Python 3.9 or newer. The standard library is sufficient.

```sh
python3 ledger.py
python3 -m unittest -v
```

Expected output from the first command

```text
Daily cents [450, 700, 0]
Imported cents 1150
Review order B
```

## 1. Split orders by UTC date

| Order | Time in UTC | Cents | Report |
| --- | --- | ---: | --- |
| A | Jan 1, 00:00 | 150 | Jan 1 |
| B | Jan 1, 23:59 | 300 | Jan 1 |
| C | Jan 2, 00:00 | 700 | Jan 2 |

In [ledger.py](ledger.py), `report` includes the start of a day and excludes the next midnight. Order C belongs to January 2 alone. The totals for both days must add up to 1,150 cents. Pass timestamps with a time zone so the comparison is unambiguous.

## 2. Reconcile a repeated import

The import contains order B twice. When both copies say 300 cents, `reconcile` counts B once. When the second says 301, the function raises `ValueError` with the order ID so a reviewer can resolve the conflict. The report expects clean rows, so resolve duplicates before reporting.

## Check a change

[The tests](test_ledger.py) cover midnight boundaries, offsets, empty inputs, matching timestamps and duplicate IDs. Try changing the upper bound to `<=` locally. The adjacent-day test should fail because order C now appears twice. Restore `<` and rerun the suite.

[Engineering standards](https://github.com/circecareers/engineering-standards) · [Careers](https://github.com/circecareers/careers) · [Organization](https://github.com/circecareers)
