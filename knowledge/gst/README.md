# knowledge/gst/ — ground truth for the Indirect Tax Manager

Populate this folder from the official sources below. The Indirect Tax Manager states GST law — rates, sections, blocked credits, time limits — **only** from files here (or an approved lookup), with the exact file + section cited every time.

## What to download, and from where

The canonical source is **CBIC's Tax Information Portal — `https://taxinformation.cbic.gov.in/`** (Acts, Rules, Notifications, Circulars, Instructions, all as PDFs). Note: the portal has a TLS certificate-chain quirk that trips some automated clients — use your browser. The older `cbic-gst.gov.in` is a legacy portal whose rates pages now just redirect here; don't build on it.

| Get | From (taxinformation.cbic.gov.in section) | Save as |
|---|---|---|
| **CGST Act, 2017** (as amended) | Acts | `cgst-act.pdf` |
| **IGST Act, 2017** | Acts | `igst-act.pdf` |
| **CGST Rules, 2017** | Rules | `cgst-rules.pdf` |
| **Rate notifications** — Notification 1/2017-Central Tax (Rate) and 11/2017-CT(R) *as amended* (goods and services rate schedules), plus exemption notifications | Notifications → Central Tax (Rate) / Integrated Tax (Rate) | `rates/` |
| **Circulars** for the periods under audit (ITC, e-invoicing, RCM clarifications) | Circulars | `circulars/<year>/` |
| Key **non-rate notifications** (e-invoice thresholds, GSTR due-date changes, late-fee waivers) | Notifications → Central Tax | `notifications/<year>/` |

## What is API and what is not (be honest with yourself)

- **GSTN's APIs** (returns, ledgers, e-invoice) are real but **not public**: production access flows through GSTN-empanelled **GSPs** (GST Suvidha Providers — ClearTax, MasterGST, Cygnet and ~60 others), i.e. commercial. The official documentation lives at `https://developer.gst.gov.in/apiportal`.
- **Free GSTIN check**: `https://services.gst.gov.in/services/searchtp` works pre-login but is **captcha-gated** — fine for a human, not for the desk. Programmatic GSTIN verification = a commercial GSP-backed API.
- The client's own **GSTR-1 / 2B / 3B** are portal downloads the client (or you, with their login) exports — they go in the *client's* engagement folder (`registers/`), not here. This folder holds the *law*, not the client's filings.

Full detail and options: `docs/DATA-SOURCES.md`.

## Refresh habit

After every GST Council meeting that changes rates: re-download the amended rate notifications. Monthly: new circulars. Date-stamp everything (e.g. `rates/nn-01-2017-ctr-as-amended-2026-06.pdf`).
