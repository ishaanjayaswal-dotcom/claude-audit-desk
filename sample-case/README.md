# Sample case — Konark Industries Pvt Ltd, FY25

A self-contained practice engagement for the Claude audit desk. **Everything here is
fictional demo data**: the company, every vendor, employee, customer, GSTIN, PAN, bank
account, IFSC, UTR and address is imaginary, and every email is an `@example.com` alias.

## What it is

A full-year data room for a fictional Bhubaneswar manufacturer — Tally-style JSON feed
(369-voucher day-book, trial balance, ledger masters), CSV ledgers, purchase/sales
registers, GSTR-1 / 2B / 3B, vendor & payroll masters, and twelve monthly bank statements.
The books **tie end to end** (TB Dr = Cr = ₹4,07,27,288; bank book = bank statements = TB),
and seven anomalies are buried in the raw rows. No file states a conclusion — every finding
must be computed.

## How tough is it

Tougher than the keynote demo. The anomalies are layered and partly cross-linked: **two**
vendor–employee collusion pairs (one needs a three-file join across masters *and* multiple
bank-statement months), **two** purchase→credit-note round-trips plus an innocent
credit-note decoy, payments structured under the stated ₹2,00,000 approval limit,
GSTR-2B ITC gaps, and a duplicate booking that also poisons the ITC and creditors figures.
One planted invoice belongs to *two* findings at once.

## How to run it

Hand the desk the brief and let it work:

```
Read sample-case/CASE-BRIEF.md and run the engagement it describes.
```

The desk should reconcile the books, surface and validate the anomalies with cited
evidence, quantify the rupee exposure, prepare (not import) Tally rectifications, draft
(not send) the owner email, and **stop at the send gate**.

## Checking your run

The answer key is in [`SOLUTION.md`](SOLUTION.md) — **spoiler: don't open it until you've
run the case.** It lists every planted anomaly, the exact evidence files/vouchers/rows, the
exposure figures, and the tie-out totals a reviewer can verify independently.

`_generate_case.py` (also a spoiler) regenerates `konark-fy25/` deterministically and
re-asserts every tie-out and every planted anomaly.
