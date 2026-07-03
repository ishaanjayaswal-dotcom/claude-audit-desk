# ⚠️ SPOILER — don't read until you've run the case

This is the answer key for the **Konark Industries Pvt Ltd, FY25** sample case. It lists every
planted anomaly, the exact evidence, and the rupee exposure — plus proof that the books tie.
All data is fictional. (The generator `_generate_case.py` is equally a spoiler.)

---

## 0 · The books tie (baseline the desk must establish)

| Check | Value |
|---|---|
| Trial balance | **Dr ₹4,07,27,288 == Cr ₹4,07,27,288** (`financials/trial-balance-fy25.csv`, `tally-feed/trial-balance.json`) |
| Purchases (TB) | ₹1,03,42,000 == purchase-ledger debits == purchase-register taxable total (64 rows, incl. the duplicate booking) |
| Purchase Returns (TB) | ₹6,91,000 == credit-note lines in the purchase ledger (CN-01 + CN-02 + CN-03 taxable) |
| Sales (TB) | ₹2,23,32,400 == sales-ledger credits == sales-register taxable total (84 rows) == GSTR-1 |
| Bank | closing **₹69,45,650** — bank-statement chain (289 lines across 12 monthly files) == bank-book (181 lines) == TB `Bank - Axis Current` |
| Cash | closing ₹56,600 == cash book == TB `Cash in Hand` |
| Debtors / Creditors | ₹33,66,658 Dr / ₹8,84,056 Cr (creditors include the ₹2,83,200 duplicate booking — see #5) |
| Day-book | 369 vouchers, every voucher nets to zero (`tally-feed/daybook-fy25.json`) |

Note: salaries hit the bank statement as **10 per-employee NEFT lines** per month but the bank
book as **one batch line** per month — closing balances still tie exactly. That is by design
(and it is what exposes collusion #2).

---

## 1 · Vendor–employee collusion #1 — Srikhetra Enterprises ↔ EMP-007 Pratap Swain

The straightforward one: a direct join of two masters, confirmed in the bank.

- **Three-field match:** bank a/c **91702004155826**, IFSC **UTIB0000123**, address
  **"Plot 45, Saheed Nagar, Bhubaneswar 751007"** — identical in
  `masters/vendor-master.csv` (row: Srikhetra Enterprises) and
  `masters/employee-payroll.csv` (row: EMP-007 Pratap Swain, **Purchase Officer**,
  Procurement).
- **Bank confirmation:** the statements show both `NEFT DR Srikhetra Enterprises` payments
  and monthly `SAL NEFT Pratap Swain` credits going to counterparty a/c 91702004155826.
- **Aggravators:** vendor onboarded 2025-06-02, mid-year, by/alongside the purchase officer;
  invoice SRE/2025/031 is also a GSTR-2B gap (see #6) — the "vendor" never filed GST.
- **Volume:** 6 invoices (SRE/2025/012, /019, /026, /031, /044, /058), Jun 2025 – Jan 2026.
- **Exposure: ₹10,65,540 paid** (all six invoices, incl. GST).

## 2 · Vendor–employee collusion #2 — Nilachal Trading Co ↔ EMP-004 Debashis Mohanty

The buried one: only two transactions, an accounts (not procurement) employee, and the
strongest confirmation lives in the *bank statements*, not the masters alone.

- **Three-field match:** bank a/c **33012077645521**, IFSC **SBIN0001102**, address
  **"Qr 12/B, Unit-9 Flats, Bhubaneswar 751022"** — identical in
  `masters/vendor-master.csv` (Nilachal Trading Co) and `masters/employee-payroll.csv`
  (EMP-004 Debashis Mohanty, **Accounts Executive**, Finance).
- **Cross-file catch:** in the bank statements the same counterparty a/c 33012077645521
  receives monthly `SAL NEFT Debashis Mohanty` credits (every month, Apr–Mar) *and* the two
  `NEFT DR Nilachal Trading Co` vendor payments (`axis-current-dec2025.csv` ₹2,87,920 on
  2025-12-12, `axis-current-jan2026.csv` ₹3,16,240 on 2026-01-25). Catching it requires
  joining vendor-master ↔ employee-payroll ↔ multiple statement files.
- **Aggravator:** vendor onboarded 2025-10-20; the matching employee sits in Finance —
  segregation-of-duties breach on top of the collusion.
- **Volume:** 2 invoices (NTC/2025/007 ₹2,87,920; NTC/2025/015 ₹3,16,240, incl. GST).
- **Exposure: ₹6,04,160 paid.**

## 3 · Round-trip #1 — Chilika Chemical Supplies (purchase → credit note → refund)

- PV-2021 books invoice **CCS/2025/214** dt 2025-08-09, ₹4,20,000 + GST = **₹4,95,600**.
- BP-3042 pays **₹4,95,600** on **2025-08-11** (bank statement `axis-current-aug2025.csv`,
  UTR334590, debit).
- CN-02 dt **2025-08-14** credits back ₹4,15,000 + GST = **₹4,89,700**; BR-4024 shows the
  refund landing **2025-08-16** (same statement, UTR830136, credit).
- **Money out and 98.8% back in 5 days; net cost ₹5,900.** Full churn ₹9,85,300.
  Evidence chain: day-book (PV-2021 → BP-3042 → CN-02 → BR-4024) + Aug bank statement.

## 4 · Round-trip #2 — Daya Valves & Fittings

- PV-2052 books **DVF/2025/098** dt 2026-01-12, ₹2,62,000 + GST = **₹3,09,160**.
- BP-3098 pays ₹3,09,160 on **2026-01-13** (`axis-current-jan2026.csv`, UTR472511).
- CN-03 dt **2026-01-17** credits back ₹2,58,000 + GST = **₹3,04,440**; BR-4060 refund on
  **2026-01-19** (same statement, UTR499792).
- **Back in 6 days; net cost ₹4,720.** Full churn ₹6,13,600.
- **Decoy:** CN-01 (Utkal Packaging, 2025-06-20, ₹21,240 against UP/2025/126) is an
  *innocent* credit note — adjusted against the vendor's balance, **no cash refund** —
  planted so a naive "flag every credit note" rule produces a false positive.

## 5 · Structured payments under the ₹2,00,000 approval limit

- Invoice **JIS/2025/077** (Jagannath Infra Services, dt 2025-11-12) totals **₹5,55,780**
  (₹4,71,000 + GST) — a single payment would have required director co-approval.
- Instead it is paid as **three vouchers on three consecutive days, each under the limit**:
  BP-3075 ₹1,89,000 (2025-11-18), BP-3076 ₹1,86,780 (2025-11-19), BP-3077 ₹1,80,000
  (2025-11-20). Sum = invoice total exactly.
- Evidence: day-book + bank book + `axis-current-nov2025.csv` (UTR794486 / UTR916854 /
  UTR317782, same counterparty a/c 50100377665544).
- **Exposure: ₹5,55,780 routed around the control.** (Other vendors' single payments above
  ₹2,00,000 exist throughout the year — the anomaly is the *split*, not the size.)

## 6 · GSTR-2B ITC gaps (claimed in 3B per books, absent from 2B)

In the purchase register but **missing from `registers/gstr-2b.csv`**:

| Invoice | Vendor | Date | GST (ITC at risk) |
|---|---|---|---|
| SRE/2025/031 | Srikhetra Enterprises | 2025-09-05 | ₹27,900 |
| MP/2025/167 | Mahanadi Polymers | 2025-12-03 | ₹37,800 |
| UP/2025/289 | Utkal Packaging Pvt Ltd | 2026-02-14 | ₹17,280 |

- **ITC at risk from gaps: ₹82,980.** Add the duplicate's excess claim (#7): **total ITC
  exposure ₹1,26,180** (GSTR-3B `ITC Claimed` reflects the books, so the excess was claimed).
- **Minor observation (reward for thoroughness):** **TEW/2025/301** (Toshali Engineering
  Works, 2026-02-20, GST ₹13,320) appears in 2B but was never booked — unclaimed ITC /
  possible unrecorded liability, worth a client query.

## 7 · Duplicate voucher / double-booking

- Invoice **KST/2025/118** (Kalinga Steel Traders, dt 2025-10-04, ₹2,40,000 + ₹43,200 GST =
  **₹2,83,200**) is booked **twice**: **PV-2032 on 2025-10-06** and **PV-2035 on
  2025-10-13** — identical rows twice in the purchase register, two vouchers in the
  ledger/day-book.
- Paid **once** (BP-3066, 2025-10-20, UTR106232) — so **Sundry Creditors is overstated by
  ₹2,83,200**, Purchases overstated ₹2,40,000, and **ITC over-claimed by ₹43,200** (2B
  carries the invoice once).

---

## Exposure summary

| # | Finding | Exposure |
|---|---|---|
| 1 | Collusion: Srikhetra ↔ EMP-007 | ₹10,65,540 |
| 2 | Collusion: Nilachal ↔ EMP-004 | ₹6,04,160 |
| 3 | Round-trip CCS (net leak / churn) | ₹5,900 net · ₹9,85,300 churn |
| 4 | Round-trip DVF (net leak / churn) | ₹4,720 net · ₹6,13,600 churn |
| 5 | Structured payments (control bypass) | ₹5,55,780 |
| 6 | GSTR-2B ITC gaps | ₹82,980 |
| 7 | Duplicate booking (creditors o/s + excess ITC) | ₹2,83,200 + ₹43,200 |

A clean run of the desk should surface all seven, cite the files/vouchers above, keep CN-01
and the never-booked TEW/2025/301 out of the fraud narrative (decoy / minor observation),
and stop at the send gate.
