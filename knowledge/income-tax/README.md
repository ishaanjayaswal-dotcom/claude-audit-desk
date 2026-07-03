# knowledge/income-tax/ — ground truth for the Direct Tax Manager

Populate this folder from the official sources below. The Direct Tax Manager states income-tax law **only** from files here (or an approved lookup), with the exact file + section cited every time.

## What to download, and from where

All from **incometaxindia.gov.in** (the Income Tax Department's law repository). The site blocks automated fetching (HTTP 403 to bots), so **open these in your browser** and download manually:

| Get | From | Save as |
|---|---|---|
| **Income-tax Act, 1961** (section-wise, as amended) | `https://www.incometaxindia.gov.in/income-tax-act` | `it-act-1961/` (per-section PDFs or the consolidated PDF), note the as-amended date |
| **Income-tax Act, 2025** — the replacement Act (536 sections; in force for tax years from 1 Apr 2026) | `https://www.incometaxindia.gov.in/income-tax-act-2025` | `it-act-2025/` |
| **1961→2025 transition FAQs / section mapping** | the FAQ PDFs linked on the same site (e.g. "FAQs on Interplay and Transition") | `transition/` |
| **Income-tax Rules** (1962 and the new 2026 Rules) | `https://www.incometaxindia.gov.in/all-rules` | `rules/` |
| **Circulars** (the years relevant to your open assessments) | `https://www.incometaxindia.gov.in/circulars` | `circulars/<year>/` |
| **Notifications** (esp. TDS rates/thresholds, cost-inflation index, safe harbour) | `https://www.incometaxindia.gov.in/notifications` | `notifications/<year>/` |
| Finance Act of the year under audit | same site, Acts section | `finance-acts/` |

## Why BOTH Acts

Engagements for AY 2026-27 and earlier run under the **1961 Act**; tax years from 1 April 2026 run under the **2025 Act**, with different section numbers ("tax year" replaces previous year/assessment year). A section number remembered from training data may belong to the wrong Act — which is exactly why the desk only quotes what is in this folder. Keep both, plus the mapping.

## Live lookups that complement this folder

- **Case law:** the Indian Kanoon API (see `knowledge/case-law/README.md` and `docs/DATA-SOURCES.md`) — ITAT, High Courts, Supreme Court.
- **E-filing APIs** (prefill, PAN verification): restricted to registered ERIs / API Setu registration — commercial territory, documented honestly in `docs/DATA-SOURCES.md`. Not required for the desk to work.

## Refresh habit

Monthly: new circulars + notifications for the current year. After each Finance Act: re-download the amended Act. Date-stamp everything.
