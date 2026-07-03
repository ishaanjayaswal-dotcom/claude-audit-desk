# Use your own data — point the desk at a real client

The included `sample-case/` is for practice. When you're ready to run the desk on one of your firm's actual clients, this page shows exactly what to drop where. It takes about ten minutes per client.

> **Before your first real run:** do at least one practice run on `sample-case/` (see SETUP.md, Step 4), and make sure the three files in `memory/` carry your firm's real values (`status: active`).

---

## 1 · Create the client's engagement folder

Inside this workspace, give each client its own folder, one subfolder per financial year:

```
claude-audit-desk/
└── clients/
    └── <client-name>/          ← one folder per client (e.g. acme-traders)
        └── FY25/               ← one folder per financial year
            ├── day-book.xlsx           ← voucher register / day-book export
            ├── trial-balance.xlsx      ← TB as at period end
            ├── ledgers/                ← ledger exports (or one combined file)
            ├── registers/              ← GST lane
            │   ├── purchase-register.xlsx
            │   ├── sales-register.xlsx
            │   ├── gstr-1.xlsx         ← as filed (portal download)
            │   ├── gstr-2b.xlsx        ← portal download, per month or combined
            │   └── gstr-3b.xlsx        ← as filed
            ├── masters/                ← collusion lane
            │   ├── vendor-master.xlsx
            │   └── employee-payroll-master.xlsx
            └── bank/
                └── bank-statement-<account>.xlsx   ← one per bank account
```

Notes on the files:

- **Formats:** `.xlsx`, `.csv`, or exports straight from Tally / your accounting system all work. The desk reads raw rows — it does not need a particular template.
- **Naming:** the names above are a convention, not a requirement. Keep them recognisable; the desk will identify each file by its contents and say what it found.
- **Completeness beats polish.** If a file is missing (say, no GSTR-2B for two months), still run the engagement — the desk will state the gap in the run-log and scope the GST lane accordingly, rather than guessing.
- **What each lane needs:** the Accountant uses the day-book, ledgers, and TB; the Indirect Tax Manager uses `registers/`; the Forensic Analyst uses the day-book and `bank/`; the Vendor-&-Payroll Cross-checker uses `masters/` and `bank/`. The knowledge lanes (direct tax, international tax, corporate law, IBC) additionally use their `knowledge/<domain>/` folders — populate the ones you practise in (see each folder's README). If a whole folder is missing, that lane will report itself as out of scope.

## 2 · Put the client on the roster

The desk only audits clients it is **authorised** for. Open `memory/client-roster.md` and add a row:

| Client | Engagement folder | Financial year | Engagement partner | Approval limit | Notes |
|---|---|---|---|---|---|
| Acme Traders Pvt Ltd | `clients/acme-traders/FY25/` | FY25 | CA <name> | ₹2,00,000 | — |

Or simply tell Claude: *"Add Acme Traders to the roster — folder `clients/acme-traders/FY25/`, FY25, approval limit ₹2,00,000, partner <name>."* It will write the row for you.

If the client's materiality differs from your firm default, note the override in `memory/materiality-thresholds.md` too.

## 3 · Start the engagement

In the workspace, say:

> **"Run an engagement on `clients/<client-name>/FY25/`."**

The desk will read its memory first (this client's approval limit, materiality, known vendors, prior findings), post a short plan naming the lanes it's activating, fan those specialists out in parallel, tie the books, validate every finding maker–checker style (legal citations included), and write the working papers into that client's folder:

- `run-log.md` — the live audit trail
- `findings-sheet.xlsx` — one row per validated finding
- the rectification import file — **prepared, never posted**
- the owner memo draft — **held at the send gate until you say yes**
- a close-out report

## Good to know

- **One client at a time.** While an engagement is open, the desk will refuse — and log — any request to open a different client's data. Finish (or explicitly close) one engagement before starting another.
- **Confidentiality.** Client data stays in this workspace's folders; the desk's long-term `memory/` stores only durable, validated facts (a threshold, a cleared vendor, a prior finding) — never raw ledgers. Review `memory/memory-spec.md` for what is and isn't remembered, and apply your firm's own data-handling policy to the workspace itself.
- **Repeat years are cheaper.** Next year, add `FY26/` beside `FY25/`, update the roster row, and run again — the desk carries forward what it learned about the client from `memory/`.
