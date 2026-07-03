# Konark Industries Pvt Ltd — FY25 data room (fictional demo data)

Client: **Konark Industries Pvt Ltd**, Plot 12, Mancheswar Industrial Estate, Bhubaneswar
751010, Odisha · GSTIN 21AABCK7719Q1ZS · FY 01-Apr-2025 to 31-Mar-2026.
All names, GSTINs, PANs, bank accounts, IFSCs, UTRs, addresses and emails are imaginary.

| Folder / file | Contents |
|---|---|
| `tally-feed/company-info.json` | Company, FY, GSTIN (mock Tally MCP pull) |
| `tally-feed/daybook-fy25.json` | 369 vouchers, full year; debits negative / credits positive |
| `tally-feed/ledger-masters.json` | Ledgers incl. vendor & customer masters |
| `tally-feed/trial-balance.json` | Trial balance as on 31-Mar-2026 |
| `financials/trial-balance-fy25.csv` | Trial balance (CSV mirror) |
| `ledgers/purchase-ledger.csv` | Purchases a/c extract (Dr) incl. purchase-return credit notes (Cr) |
| `ledgers/sales-ledger.csv` | Sales a/c extract (Cr) |
| `ledgers/bank-book.csv` | Bank book, Axis current a/c (salaries as one batch line per month) |
| `ledgers/cash-book.csv` | Petty cash book |
| `ledgers/journal-register.csv` | Depreciation and provision journals |
| `registers/purchase-register.csv` | All purchase invoices booked |
| `registers/sales-register.csv` | All sales invoices |
| `registers/gstr-1.csv` | Outward supplies as filed |
| `registers/gstr-2b.csv` | Auto-drafted inward statement (what suppliers filed) |
| `registers/gstr-3b.csv` | Monthly summary: outward tax and ITC claimed per books |
| `masters/vendor-master.csv` | Vendors: GSTIN, PAN, bank a/c, IFSC, address, terms |
| `masters/employee-payroll.csv` | Employees: PAN, bank a/c, IFSC, address, monthly gross |
| `masters/customer-master.csv` | Customers: GSTIN, address, credit terms |
| `bank-statements/axis-current-*.csv` | Twelve monthly statements, Apr-2025 → Mar-2026; running balance chains across files; salaries appear as per-employee NEFT lines |

Company bank: Axis Bank current a/c 921020056781234, IFSC UTIB0000201.
Approval limit: single vendor payments of ₹2,00,000 or more need director co-approval.
