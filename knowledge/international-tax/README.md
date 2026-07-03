# knowledge/international-tax/ — ground truth for the International Tax Manager

Populate this folder from the official sources below. The International Tax Manager states treaty and transfer-pricing law **only** from files here (or an approved lookup), with the exact treaty + article or file + section cited every time.

## What to download, and from where

### India's tax treaties (DTAA)
From **`https://www.incometaxindia.gov.in/dtaa`** — the Income Tax Department's treaty hub, one page per country (the site blocks bots; use your browser). There is also an official **Treaty Comparison** tool at `https://www.incometaxindia.gov.in/treaty-comparison`.

- Download the treaty text for **every country your clients transact with** (start with the usual suspects: USA, UK, UAE, Singapore, Mauritius, Netherlands, Germany, Japan). Save as `dtaa/<country>.pdf`.
- Where a treaty is modified by the **MLI**, also save the synthesised text if published (e.g. the UK–India synthesised text on gov.uk) — the pre-MLI text alone can be wrong.

### OECD materials (free official PDFs — no paywall for these)
| Get | From | Save as |
|---|---|---|
| **OECD Transfer Pricing Guidelines 2022** (659 pp) | `https://www.oecd.org/en/publications/oecd-transfer-pricing-guidelines-for-multinational-enterprises-and-tax-administrations-2022_0e655865-en.html` | `oecd-tpg-2022.pdf` |
| **OECD Model Tax Convention 2017** (full or condensed) | oecd.org publications — "Model Tax Convention on Income and on Capital 2017" | `oecd-mtc-2017.pdf` |
| **MLI text + signatories/positions** (India's position deposited 25 Jun 2019) | `https://www.oecd.org/en/topics/beps-multilateral-instrument.html` (incl. the signatories-and-parties PDF and the MLI Matching Database) | `mli/` |

### Indian TP rules
From incometaxindia.gov.in (Rules + Notifications pages):
- **Transfer pricing rules** (Rules 10A–10E) and the departmental TP page `https://www.incometaxindia.gov.in/transfer-pricing`.
- **Safe Harbour Rules 10TA–10TG** — as amended (most recently CBDT Notification No. 21/2025, which raised the threshold to ₹300 crore). Save as `safe-harbour/`.

## Live lookups that complement this folder

- **Indian Kanoon API** for TP and treaty case law (ITAT, HCs, SC) — see `knowledge/case-law/README.md`.
- What the desk **cannot** verify from files — tax-residency certificates, substance, beneficial ownership — it lists as open items for the firm. That is by design.

## Refresh habit

When a treaty is renegotiated or an MLI position changes: re-download that country's file. Yearly: check for safe-harbour notification updates. Date-stamp everything.
