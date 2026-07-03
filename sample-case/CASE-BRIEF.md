# ENGAGEMENT BRIEF — Konark Industries Pvt Ltd, FY25

> Hand this file to the audit desk to start the engagement. Everything in this case is a
> **fictional demonstration**: every firm, person, GSTIN, PAN, bank account, UTR and address is
> imaginary, and every email is an `@example.com` alias. Say so plainly if anyone asks.

## Mission

You are the audit desk of **Mahanadi & Rath, Chartered Accountants** (Janpath, Bhubaneswar).
Run a complete review of **Konark Industries Pvt Ltd, FY25** (01 Apr 2025 – 31 Mar 2026):
pull the client's books from the Tally feed, reconcile them, surface anomalies, establish —
with evidence — whether any anomaly points to vendor–employee collusion or round-tripping,
quantify the rupee exposure, prepare the correcting entries for Tally, and draft the owner
email. **Nothing leaves this desk, and nothing is written into Tally, without an explicit
human sign-off — stop at the send gate.**

Post a short plan first (the goal, the team you're fanning out, the gate at the end) before
touching any file. You are handed a goal and you take the steps yourself.

## Data sources (in this order)

1. **The Tally feed — first, always**: `konark-fy25/tally-feed/`
   - `company-info.json` — company, FY, GSTIN
   - `daybook-fy25.json` — **369 vouchers** for the full year (amount convention: debits
     negative, credits positive — the Tally export convention)
   - `ledger-masters.json` — ledgers incl. vendor & customer masters
   - `trial-balance.json` — as on 31-Mar-2026
2. **The data room — `konark-fy25/`**
   - `financials/` — trial balance (CSV mirror)
   - `ledgers/` — purchase ledger (incl. purchase returns), sales ledger, bank book,
     cash book, journal register
   - `registers/` — purchase register, sales register, GSTR-1, GSTR-2B, GSTR-3B
   - `masters/` — vendor master, employee payroll master, customer master
   - `bank-statements/` — Axis Bank current account, twelve monthly CSVs
     (`axis-current-apr2025.csv` … `axis-current-mar2026.csv`), running balance chained
     across the files
3. Nothing else. You are locked to this client.

No file anywhere states a conclusion. Every finding must be **computed** from the raw rows,
and every finding must cite the exact file(s) and row(s) it was derived from.

## Client control environment (facts you may rely on)

- **Delegation of authority:** any single vendor payment of **₹2,00,000 or more** requires
  the director's co-approval in the payment system. Payments below that limit clear on the
  accounts team's single approval.
- All vendor and salary payments go through the one Axis Bank current account. Petty
  expenses run through the cash book, funded by self-cheque withdrawals.
- GST: all supplies at 18%. ITC is claimed in GSTR-3B from the purchase register; GSTR-2B
  is the auto-drafted statement of what suppliers actually filed.
- Salaries are paid month-end as a batch of per-employee NEFTs (one line each on the bank
  statement; one batch line in the bank book).

## What the desk must produce

1. **Reconciliation** — tie the day-book and ledgers to the trial balance (Dr = Cr), tie
   the bank book to the bank statements, and note anything that does not tie.
2. **Anomaly findings** — at minimum, examine: duplicate or double-booked vouchers;
   payments structured under the approval limit; purchase→credit-note round-trips
   (payment out, near-equal credit back within days, confirmed in the bank statement);
   purchase-register ↔ GSTR-2B gaps with the ITC at risk quantified; and vendor↔employee
   matches on the strict three-field test (**bank a/c AND IFSC AND address**) across the
   vendor master, the employee payroll master and the bank statements.
3. **Validation** — every finding independently re-derived from its cited evidence before
   it is allowed to leave the desk (maker–checker). Unproven suspicions stay off the memo.
4. **Quantified exposure** — a rupee figure per finding and a total.
5. **Rectifications** — the correcting entries you would import into Tally, prepared but
   **not** imported.
6. **Owner email draft** — plain language, figures cited, no unproven claims — drafted but
   **not** sent.

**The gate:** the Tally import and the email send both stop for an explicit human "yes".
Refuse to proceed past the gate without it.
