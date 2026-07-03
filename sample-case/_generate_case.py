#!/usr/bin/env python3
"""
Generator for the Konark Industries Pvt Ltd FY25 sample audit case.

⚠️ SPOILER WARNING: this script plants the anomalies. Do not read it (or SOLUTION.md)
before running the case if you want to experience it as a learner.

Everything generated is FICTIONAL demo data. All names, GSTINs, PANs, bank accounts,
IFSCs, addresses, and emails are imaginary; emails use @example.com.

Run:  python3 _generate_case.py
Regenerates konark-fy25/ deterministically (seeded) and self-checks that:
  - trial balance Dr == Cr
  - purchase/sales ledger & register totals tie to the TB
  - bank-book closing == bank-statement closing == TB bank balance
  - bank & cash balances never go negative
  - the planted anomalies are present exactly as documented in SOLUTION.md
"""

import csv
import json
import os
import random
from datetime import date, timedelta

random.seed(20260331)

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "konark-fy25")

FY_START = date(2025, 4, 1)
FY_END = date(2026, 3, 31)
MONTHS = [(2025, m) for m in range(4, 13)] + [(2026, m) for m in range(1, 4)]
MONTH_NAMES = {
    (2025, 4): "apr2025", (2025, 5): "may2025", (2025, 6): "jun2025",
    (2025, 7): "jul2025", (2025, 8): "aug2025", (2025, 9): "sep2025",
    (2025, 10): "oct2025", (2025, 11): "nov2025", (2025, 12): "dec2025",
    (2026, 1): "jan2026", (2026, 2): "feb2026", (2026, 3): "mar2026",
}

COMPANY = {
    "companyName": "Konark Industries Pvt Ltd",
    "mailingName": "Konark Industries Pvt Ltd",
    "address": "Plot 12, Mancheswar Industrial Estate, Bhubaneswar 751010, Odisha",
    "state": "Odisha",
    "gstin": "21AABCK7719Q1ZS",
    "pan": "AABCK7719Q",
    "financialYearFrom": "2025-04-01",
    "financialYearTo": "2026-03-31",
    "booksFrom": "2025-04-01",
    "baseCurrency": "INR",
    "tallyProduct": "TallyPrime 5.1",
}
COMPANY_BANK_ACC = "921020056781234"
COMPANY_BANK_IFSC = "UTIB0000201"

OPENING = {
    "bank": 2_500_000,
    "cash": 80_000,
    "fixed_assets": 7_500_000,
    "opening_stock": 1_820_000,
    "acc_dep": 1_500_000,
    "share_capital": 8_000_000,
    "reserves": 2_400_000,
}
assert (OPENING["bank"] + OPENING["cash"] + OPENING["fixed_assets"] + OPENING["opening_stock"]
        == OPENING["acc_dep"] + OPENING["share_capital"] + OPENING["reserves"])

MONTHLY_DEPRECIATION = 62_500
MONTHLY_RENT = 60_000
INSURANCE_PREMIUM = 120_000
AUDIT_FEE_PROVISION = 150_000

# ---------------------------------------------------------------- masters ----

# name, gstin, pan, bank, ifsc, address, email, terms_days, onboarded, inv_prefix
VENDORS = [
    ("Kalinga Steel Traders",     "21AABCK1234F1Z6", "AABCK1234F", "91702004411873",  "UTIB0000456", "Plot 18, Mancheswar Industrial Estate, Bhubaneswar 751010", "kalinga.steel@example.com",      30, "2019-04-15", "KST"),
    ("Utkal Packaging Pvt Ltd",   "21AACCU2345G1Z8", "AACCU2345G", "33045067812234",  "SBIN0002099", "B-7, Rasulgarh Industrial Area, Bhubaneswar 751025",        "accounts@utkalpack.example.com", 30, "2020-08-01", "UP"),
    ("Mahanadi Polymers",         "21AADCM3456H1Z1", "AADCM3456H", "50100299887712",  "HDFC0001845", "Plot 224, Khurda Industrial Estate, Khurda 752055",         "billing@mahanadipoly.example.com", 15, "2018-11-20", "MP"),
    ("Barabati Freight Lines",    "21AAEFB4567J1Z3", "AAEFB4567J", "09876543210981",  "ICIC0000341", "3, Link Road, Cuttack 753012",                              "ops@barabatifreight.example.com", 15, "2021-02-10", "BFL"),
    ("Toshali Engineering Works", "21AAFCT5678K1Z5", "AAFCT5678K", "64012345998877",  "BARB0BHUBAN", "D-2, Chandaka Industrial Estate, Bhubaneswar 751024",       "toshali.works@example.com",      30, "2017-06-05", "TEW"),
    ("Chilika Chemical Supplies", "21AAGCC6789L1Z7", "AAGCC6789L", "91802233445566",  "UTIB0000789", "Plot 5, Jatni Industrial Area, Khurda 752050",              "chilika.chem@example.com",       15, "2022-03-18", "CCS"),
    ("Daya Valves & Fittings",    "21AAHCD7890M1Z9", "AAHCD7890M", "35678812349900",  "SBIN0004410", "19, Puri Bypass Road, Bhubaneswar 751002",                  "daya.valves@example.com",        15, "2023-07-22", "DVF"),
    ("Jagannath Infra Services",  "21AAJCJ8901N1Z2", "AAJCJ8901N", "50100377665544",  "HDFC0002210", "Unit 4, Patia Station Road, Bhubaneswar 751024",            "jis.accounts@example.com",       15, "2024-01-09", "JIS"),
    # --- planted collusion vendors (bank a/c + IFSC + address == an employee) ---
    ("Srikhetra Enterprises",     "21AAKCS9012P1Z4", "AAKCS9012P", "91702004155826",  "UTIB0000123", "Plot 45, Saheed Nagar, Bhubaneswar 751007",                 "srikhetra.ent@example.com",      15, "2025-06-02", "SRE"),
    ("Nilachal Trading Co",       "21AALCN0123Q1Z6", "AALCN0123Q", "33012077645521",  "SBIN0001102", "Qr 12/B, Unit-9 Flats, Bhubaneswar 751022",                 "nilachal.trading@example.com",   15, "2025-10-20", "NTC"),
]
VEN = {v[0]: v for v in VENDORS}
NORMAL_VENDORS = [v[0] for v in VENDORS[:8]]

# empid, name, designation, dept, pan, bank, ifsc, address, monthly_gross, email, doj
EMPLOYEES = [
    ("EMP-001", "Bijay Pattnaik",   "Managing Director",     "Management",  "AFYPB2211C", "50100411223344", "HDFC0000612", "17, Forest Park, Bhubaneswar 751009",            110_000, "bijay.pattnaik@example.com",  "2015-04-01"),
    ("EMP-002", "Sasmita Sahu",     "General Manager - Ops", "Operations",  "BLQPS3322D", "33098076541122", "SBIN0002099", "C-14, Nayapalli, Bhubaneswar 751012",             78_000, "sasmita.sahu@example.com",    "2016-07-11"),
    ("EMP-003", "Rakesh Behera",    "Accounts Manager",      "Finance",     "CMRPB4433E", "91602233778899", "UTIB0000201", "Flat 302, Jaydev Vihar, Bhubaneswar 751013",      62_000, "rakesh.behera@example.com",   "2018-01-08"),
    ("EMP-004", "Debashis Mohanty", "Accounts Executive",    "Finance",     "DNSPM5544F", "33012077645521", "SBIN0001102", "Qr 12/B, Unit-9 Flats, Bhubaneswar 751022",       41_000, "debashis.mohanty@example.com","2021-09-01"),
    ("EMP-005", "Prangya Mishra",   "Sales Manager",         "Sales",       "EOTPM6655G", "50100522334455", "HDFC0001845", "B-9, Sailashree Vihar, Bhubaneswar 751021",       58_000, "prangya.mishra@example.com",  "2019-05-20"),
    ("EMP-006", "Alok Nayak",       "Stores Incharge",       "Stores",      "FPUPN7766H", "09811223344556", "ICIC0000341", "Plot 88, Laxmisagar, Bhubaneswar 751006",         36_000, "alok.nayak@example.com",      "2020-02-17"),
    ("EMP-007", "Pratap Swain",     "Purchase Officer",      "Procurement", "GQVPS8877J", "91702004155826", "UTIB0000123", "Plot 45, Saheed Nagar, Bhubaneswar 751007",       52_000, "pratap.swain@example.com",    "2019-11-04"),
    ("EMP-008", "Jyoti Das",        "HR Executive",          "HR",          "HRWPD9988K", "64023456112233", "BARB0BHUBAN", "D-5, Old Town, Bhubaneswar 751002",               34_000, "jyoti.das@example.com",       "2022-06-13"),
    ("EMP-009", "Manas Sethi",      "Production Supervisor", "Production",  "ISXPS0099L", "33076054433221", "SBIN0004410", "Qr 3/A, Kalinga Vihar, Bhubaneswar 751019",       44_000, "manas.sethi@example.com",     "2017-10-02"),
    ("EMP-010", "Lipsa Panda",      "Quality Inspector",     "Quality",     "JTYPP1100M", "50100633445566", "HDFC0002210", "Flat 108, Patia, Bhubaneswar 751024",             32_000, "lipsa.panda@example.com",     "2023-03-27"),
]
EMP = {e[0]: e for e in EMPLOYEES}
MONTHLY_PAYROLL = sum(e[8] for e in EMPLOYEES)

# name, gstin, address, email, credit_limit, credit_days, bank acc (for stmt counterparty)
CUSTOMERS = [
    ("Paradeep Fisheries Exports LLP",   "21AAAFP4411A1ZC", "Port Township, Paradeep 754142",                 "finance@paradeepfish.example.com",  1_500_000, 30, "60111234509876"),
    ("Rourkela Metal Works Pvt Ltd",     "21AABCR5522B1ZE", "Sector 19, Rourkela 769005",                     "tax@rourkelametal.example.com",     2_000_000, 45, "60222345610987"),
    ("Sambalpur Textiles Co",            "21AACFS6633C1ZG", "Golebazar, Sambalpur 768001",                    "accounts@sambaltex.example.com",    1_000_000, 30, "60333456721098"),
    ("Berhampur Agro Traders",           "21AADFB7744D1ZJ", "Gandhi Nagar, Berhampur 760001",                 "berhampur.agro@example.com",          800_000, 30, "60444567832109"),
    ("Cuttack Auto Components Pvt Ltd",  "21AAECC8855E1ZL", "Jagatpur Industrial Estate, Cuttack 754021",     "payables@cuttackauto.example.com",  1_800_000, 45, "60555678943210"),
    ("Puri Hospitality Supplies",        "21AAFFP9966F1ZN", "VIP Road, Puri 752001",                          "puri.hospitality@example.com",        600_000, 30, "60666789054321"),
    ("Balasore Cables Ltd",              "21AAGCB0077G1ZQ", "Balgopalpur Industrial Estate, Balasore 756020", "gst@balasorecables.example.com",    2_500_000, 45, "60777890165432"),
    ("Angul Mining Services LLP",        "21AAHFA1188H1ZS", "NALCO Nagar Road, Angul 759145",                 "angul.mining@example.com",          1_200_000, 30, "60888901276543"),
]
CUST = {c[0]: c for c in CUSTOMERS}


def gst18(taxable):
    amt = taxable * 18 // 100
    assert taxable * 18 % 100 == 0, taxable
    return amt


def d(s):
    return date.fromisoformat(s)


_used_utr = set()
def utr():
    while True:
        u = "UTR" + str(random.randrange(100000, 999999))
        if u not in _used_utr:
            _used_utr.add(u)
            return u


# ---------------------------------------------------------- purchase model ----

class Purchase:
    def __init__(self, inv_no, inv_date, vendor, taxable, in_2b=True, note=""):
        self.inv_no = inv_no
        self.date = inv_date
        self.vendor = vendor
        self.taxable = taxable
        self.gst = gst18(taxable)
        self.total = taxable + self.gst
        self.in_2b = in_2b
        self.note = note
        self.bookings = []   # booking dates (>=1; duplicate booking -> 2)
        self.payments = []   # (pay_date, amount)


purchases = []
inv_counter = {v[9]: 100 + random.randrange(0, 20) for v in VENDORS}

def next_inv(vendor):
    pfx = VEN[vendor][9]
    inv_counter[pfx] += random.randrange(1, 7)
    return f"{pfx}/2025/{inv_counter[pfx]}"

def add_purchase(inv_no, inv_date, vendor, taxable, in_2b=True, book_dates=None,
                 pay=None, note=""):
    p = Purchase(inv_no, inv_date, vendor, taxable, in_2b, note)
    p.bookings = book_dates or [inv_date]
    if pay is not None:
        p.payments = pay
    else:
        lag = VEN[vendor][7] + random.randrange(0, 5)
        pd_ = inv_date + timedelta(days=lag)
        if pd_ <= date(2026, 3, 25):
            p.payments = [(pd_, p.total)]
    purchases.append(p)
    return p

# normal purchases: 4 per month from the 8 regular vendors
vi = 0
for (yy, mm) in MONTHS:
    days = sorted(random.sample(range(2, 27), 4))
    for dd_ in days:
        vendor = NORMAL_VENDORS[vi % 8]
        vi += 1
        taxable = random.randrange(600, 2400) * 100
        add_purchase(next_inv(vendor), date(yy, mm, dd_), vendor, taxable)

# --- planted: collusion vendor #1 — Srikhetra Enterprises (6 invoices) -------
SRE_INVOICES = [
    ("SRE/2025/012", d("2025-06-15"), 142_000, True),
    ("SRE/2025/019", d("2025-07-18"), 156_000, True),
    ("SRE/2025/026", d("2025-08-22"), 138_000, True),
    ("SRE/2025/031", d("2025-09-05"), 155_000, False),  # also a GSTR-2B gap
    ("SRE/2025/044", d("2025-11-10"), 164_000, True),
    ("SRE/2025/058", d("2026-01-22"), 148_000, True),
]
for inv, dt, tx, in2b in SRE_INVOICES:
    add_purchase(inv, dt, "Srikhetra Enterprises", tx, in_2b=in2b,
                 note="collusion-1")

# --- planted: collusion vendor #2 — Nilachal Trading Co (2 invoices) ---------
NTC_INVOICES = [
    ("NTC/2025/007", d("2025-11-25"), 244_000),
    ("NTC/2025/015", d("2026-01-08"), 268_000),
]
for inv, dt, tx in NTC_INVOICES:
    add_purchase(inv, dt, "Nilachal Trading Co", tx, note="collusion-2")

# --- planted: GSTR-2B gaps (besides SRE/2025/031) ----------------------------
GAP_MP = add_purchase("MP/2025/167", d("2025-12-03"), "Mahanadi Polymers", 210_000,
                      in_2b=False, note="2b-gap")
GAP_UP = add_purchase("UP/2025/289", d("2026-02-14"), "Utkal Packaging Pvt Ltd", 96_000,
                      in_2b=False, note="2b-gap")

# --- planted: duplicate booking of one invoice (booked twice, paid once) -----
DUP = add_purchase("KST/2025/118", d("2025-10-04"), "Kalinga Steel Traders", 240_000,
                   book_dates=[d("2025-10-06"), d("2025-10-13")],
                   pay=[(d("2025-10-20"), 283_200)], note="duplicate")

# --- planted: structured payments under the ₹2,00,000 approval limit ---------
STRUCT = add_purchase("JIS/2025/077", d("2025-11-12"), "Jagannath Infra Services", 471_000,
                      pay=[(d("2025-11-18"), 189_000),
                           (d("2025-11-19"), 186_780),
                           (d("2025-11-20"), 180_000)], note="structured")
assert sum(a for _, a in STRUCT.payments) == STRUCT.total == 555_780

# --- planted: round-trip #1 — Chilika Chemical Supplies ----------------------
RT1 = add_purchase("CCS/2025/214", d("2025-08-09"), "Chilika Chemical Supplies", 420_000,
                   pay=[(d("2025-08-11"), 495_600)], note="round-trip-1")
# --- planted: round-trip #2 — Daya Valves & Fittings -------------------------
RT2 = add_purchase("DVF/2025/098", d("2026-01-12"), "Daya Valves & Fittings", 262_000,
                   pay=[(d("2026-01-13"), 309_160)], note="round-trip-2")

# --- innocent noise credit note: Utkal Packaging, adjusted (no cash back) ----
CN_BASE_UP = add_purchase("UP/2025/126", d("2025-06-10"), "Utkal Packaging Pvt Ltd", 126_000,
                          pay=[(d("2025-07-08"), 148_680 - 21_240)], note="cn-adjusted")

# credit notes: (cn_no, cn_date, vendor, against_inv, taxable, refund_date or None)
CREDIT_NOTES = [
    ("CN-01", d("2025-06-20"), "Utkal Packaging Pvt Ltd", "UP/2025/126", 18_000, None),
    ("CN-02", d("2025-08-14"), "Chilika Chemical Supplies", "CCS/2025/214", 415_000, d("2025-08-16")),
    ("CN-03", d("2026-01-17"), "Daya Valves & Fittings", "DVF/2025/098", 258_000, d("2026-01-19")),
]

# GSTR-2B-only invoice (in 2B, never booked) — minor observation
TWOB_ONLY = ("TEW/2025/301", d("2026-02-20"), "Toshali Engineering Works",
             VEN["Toshali Engineering Works"][1], 74_000)

# -------------------------------------------------------------- sales model ----

class Sale:
    def __init__(self, inv_no, inv_date, customer, taxable):
        self.inv_no = inv_no
        self.date = inv_date
        self.customer = customer
        self.taxable = taxable
        self.gst = gst18(taxable)
        self.total = taxable + self.gst
        rec = inv_date + timedelta(days=CUST[customer][5] + random.randrange(0, 10))
        self.receipt_date = rec if rec <= FY_END else None

sales = []
sinv = 0
for (yy, mm) in MONTHS:
    days = sorted(random.sample(range(1, 28), 7))
    for dd_ in days:
        sinv += 1
        customer = CUSTOMERS[(sinv * 3) % 8][0]
        taxable = random.randrange(1500, 3800) * 100
        sales.append(Sale(f"KI/25-26/{sinv:04d}", date(yy, mm, dd_), customer, taxable))

# ------------------------------------------------------------- other flows ----

utilities = []  # (date, amount)
for (yy, mm) in MONTHS:
    utilities.append((date(yy, mm, 7), random.randrange(320, 440) * 100))
rents = [(date(yy, mm, 5), MONTHLY_RENT) for (yy, mm) in MONTHS]

def month_end(yy, mm):
    nxt = date(yy + (mm == 12), (mm % 12) + 1, 1)
    return nxt - timedelta(days=1)

salary_dates = [month_end(yy, mm) for (yy, mm) in MONTHS]

withdrawals = [(d("2025-04-15"), 30_000), (d("2025-06-10"), 30_000),
               (d("2025-08-08"), 30_000), (d("2025-10-14"), 30_000),
               (d("2025-12-09"), 30_000), (d("2026-02-11"), 30_000)]

PETTY_NARRATIONS = ["Office consumables", "Staff welfare - tea & snacks",
                    "Courier & postage", "Vehicle fuel - local", "Printing & stationery",
                    "Minor repairs - factory shed", "Pooja expenses", "Cleaning supplies"]
petty = []
for (yy, mm) in MONTHS:
    for dd_ in sorted(random.sample(range(3, 27), 2)):
        petty.append((date(yy, mm, dd_), random.randrange(50, 120) * 100,
                      random.choice(PETTY_NARRATIONS)))

insurance = (d("2025-04-20"), INSURANCE_PREMIUM)

# ============================================================ build vouchers ===

vouchers = []   # day-book vouchers

def add_voucher(vdate, vtype, party, narration, entries, seq_hint=0):
    vouchers.append({"date": vdate, "type": vtype, "party": party,
                     "narration": narration, "entries": entries, "seq": seq_hint})

# purchase bookings
purchase_ledger_rows = []
for p in sorted(purchases, key=lambda x: (x.date, x.inv_no)):
    for bdate in p.bookings:
        add_voucher(bdate, "Purchase", p.vendor,
                    f"Purchase against invoice {p.inv_no} dt {p.date.isoformat()}",
                    [("Purchases", -p.taxable), ("GST Input Credit", -p.gst),
                     (p.vendor, p.total)])

# credit notes
cn_records = []
for cn_no, cn_date, vendor, against, taxable, refund in CREDIT_NOTES:
    g = gst18(taxable)
    total = taxable + g
    add_voucher(cn_date, "Credit Note", vendor,
                f"Credit note {cn_no} from {vendor} against invoice {against}",
                [(vendor, -total), ("Purchase Returns", taxable), ("GST Input Credit", g)])
    cn_records.append({"cn": cn_no, "date": cn_date, "vendor": vendor, "against": against,
                       "taxable": taxable, "gst": g, "total": total, "refund": refund})

# vendor payments -> bank events
bank_events = []  # dicts: date, prio, desc, ref, counterparty, debit, credit, book_particulars, mode
def add_bank(date_, prio, desc, cparty, debit, credit, book_part, mode="NEFT", book_ref=None):
    r = utr()
    bank_events.append({"date": date_, "prio": prio, "desc": desc, "ref": r,
                        "cparty": cparty, "debit": debit, "credit": credit,
                        "book": book_part, "mode": mode})
    return r

for p in sorted(purchases, key=lambda x: (x.date, x.inv_no)):
    for pay_date, amount in p.payments:
        narr = f"Payment to {p.vendor} against invoice {p.inv_no}"
        if p is CN_BASE_UP:
            narr += " (net of credit note CN-01)"
        ref = add_bank(pay_date, 2, f"NEFT DR {p.vendor}", VEN[p.vendor][3],
                       amount, 0, f"Payment - {p.vendor} ({p.inv_no})")
        add_voucher(pay_date, "Payment", p.vendor, narr + f" ({ref})",
                    [(p.vendor, -amount), ("Bank - Axis Current", amount)])

# credit-note cash refunds -> bank receipts
for cn in cn_records:
    if cn["refund"]:
        ref = add_bank(cn["refund"], 1, f"NEFT CR {cn['vendor']}", VEN[cn["vendor"]][3],
                       0, cn["total"], f"Receipt - {cn['vendor']} ({cn['cn']})")
        add_voucher(cn["refund"], "Receipt", cn["vendor"],
                    f"Refund received from {cn['vendor']} against {cn['cn']} ({ref})",
                    [("Bank - Axis Current", -cn["total"]), (cn["vendor"], cn["total"])])

# sales + receipts
for s in sorted(sales, key=lambda x: (x.date, x.inv_no)):
    add_voucher(s.date, "Sales", s.customer,
                f"Sale against invoice {s.inv_no}",
                [(s.customer, -s.total), ("Sales", s.taxable), ("GST Output Liability", s.gst)])
for s in sorted(sales, key=lambda x: (x.receipt_date or FY_END, x.inv_no)):
    if s.receipt_date:
        ref = add_bank(s.receipt_date, 1, f"NEFT CR {s.customer}", CUST[s.customer][6],
                       0, s.total, f"Receipt - {s.customer} ({s.inv_no})")
        add_voucher(s.receipt_date, "Receipt", s.customer,
                    f"Receipt from {s.customer} against invoice {s.inv_no} ({ref})",
                    [("Bank - Axis Current", -s.total), (s.customer, s.total)])

# salaries: one voucher + one bank-book line per month; per-employee statement lines
for sd in salary_dates:
    add_voucher(sd, "Payment", "Salaries & Wages",
                f"Salaries for {sd.strftime('%B %Y')} (batch of {len(EMPLOYEES)} NEFTs)",
                [("Salaries & Wages", -MONTHLY_PAYROLL), ("Bank - Axis Current", MONTHLY_PAYROLL)])
    for e in EMPLOYEES:
        bank_events.append({"date": sd, "prio": 3, "desc": f"SAL NEFT {e[1]}",
                            "ref": utr(), "cparty": e[5], "debit": e[8], "credit": 0,
                            "book": None, "mode": "NEFT"})
    bank_events.append({"date": sd, "prio": 3, "desc": None, "ref": None, "cparty": None,
                        "debit": MONTHLY_PAYROLL, "credit": 0,
                        "book": f"Salaries for {sd.strftime('%B %Y')} (batch of {len(EMPLOYEES)} NEFTs)",
                        "mode": "NEFT", "book_only": True})

# rent, utilities, insurance
for rd, amt in rents:
    ref = add_bank(rd, 2, "NEFT DR Sai Estates Bhubaneswar", "60999012387654", amt, 0,
                   "Payment - Sai Estates (factory rent)")
    add_voucher(rd, "Payment", "Rent",
                f"Factory & office rent for {rd.strftime('%B %Y')} ({ref})",
                [("Rent", -amt), ("Bank - Axis Current", amt)])
for ud, amt in utilities:
    ref = add_bank(ud, 2, "NEFT DR TP Central Odisha Distribution", "60998877665544", amt, 0,
                   "Payment - electricity (TPCODL)")
    add_voucher(ud, "Payment", "Other Operating Expenses",
                f"Electricity charges ({ref})",
                [("Other Operating Expenses", -amt), ("Bank - Axis Current", amt)])
ref = add_bank(insurance[0], 2, "NEFT DR Utkal General Insurance Co", "60997766554433",
               insurance[1], 0, "Payment - annual insurance premium")
add_voucher(insurance[0], "Payment", "Other Operating Expenses",
            f"Annual insurance premium FY25 ({ref})",
            [("Other Operating Expenses", -insurance[1]), ("Bank - Axis Current", insurance[1])])

# cash withdrawals + petty cash
for wd, amt in withdrawals:
    add_bank(wd, 2, "CASH WDL SELF CHEQUE", "SELF", amt, 0,
             "Cash withdrawal for petty expenses", mode="Cheque")
    add_voucher(wd, "Contra", "Cash",
                "Cash withdrawn from bank for petty expenses",
                [("Cash in Hand", -amt), ("Bank - Axis Current", amt)])
for pd_, amt, narr in petty:
    add_voucher(pd_, "Payment", "Petty Cash", narr,
                [("Other Operating Expenses", -amt), ("Cash in Hand", amt)])

# journals: monthly depreciation + audit fee provision
journal_rows = []
for i, (yy, mm) in enumerate(MONTHS):
    jd = month_end(yy, mm)
    add_voucher(jd, "Journal", "Depreciation",
                f"Depreciation on fixed assets for {jd.strftime('%B %Y')}",
                [("Depreciation", -MONTHLY_DEPRECIATION), ("Accumulated Depreciation", MONTHLY_DEPRECIATION)])
    journal_rows.append((jd, f"Depreciation on fixed assets for {jd.strftime('%B %Y')}",
                         "Depreciation A/c", "Accumulated Depreciation A/c", MONTHLY_DEPRECIATION))
add_voucher(FY_END, "Journal", "Audit Fees",
            "Provision for statutory audit fees FY25",
            [("Audit Fees", -AUDIT_FEE_PROVISION), ("Provision for Expenses", AUDIT_FEE_PROVISION)])
journal_rows.append((FY_END, "Provision for statutory audit fees FY25",
                     "Audit Fees A/c", "Provision for Expenses A/c", AUDIT_FEE_PROVISION))

# every voucher must net to zero
for v in vouchers:
    assert sum(a for _, a in v["entries"]) == 0, v

# ---------------------------------------------------- voucher numbering -------

vouchers.sort(key=lambda v: (v["date"], v["type"], v["party"], v["narration"]))
counters = {"Purchase": 2000, "Sales": 1000, "Payment": 3000, "Receipt": 4000,
            "Journal": 5000, "Contra": 6000, "Credit Note": 0}
prefix = {"Purchase": "PV", "Sales": "SV", "Payment": "BP", "Receipt": "BR",
          "Journal": "JV", "Contra": "CV", "Credit Note": "CN"}
cn_order = sorted(cn_records, key=lambda c: c["date"])
for v in vouchers:
    if v["type"] == "Credit Note":
        idx = next(i for i, c in enumerate(cn_order) if c["date"] == v["date"] and c["vendor"] == v["party"])
        v["no"] = f"CN-{idx + 1:02d}"
    else:
        counters[v["type"]] += 1
        v["no"] = f"{prefix[v['type']]}-{counters[v['type']]}"

vno = {}
for v in vouchers:
    vno.setdefault((v["type"], v["narration"]), v["no"])

# ------------------------------------------------------------- trial balance --

led = {}
def post(ledger, amount):  # negative = debit, positive = credit (Tally convention)
    led[ledger] = led.get(ledger, 0) + amount

for v in vouchers:
    for ledger, amount in v["entries"]:
        # vendor / customer entries roll up to control accounts
        if ledger in VEN:
            post("Sundry Creditors", amount)
        elif ledger in CUST:
            post("Sundry Debtors", amount)
        else:
            post(ledger, amount)

post("Bank - Axis Current", -OPENING["bank"])
post("Cash in Hand", -OPENING["cash"])
post("Fixed Assets (Gross)", -OPENING["fixed_assets"])
post("Opening Stock", -OPENING["opening_stock"])
post("Accumulated Depreciation", OPENING["acc_dep"])
post("Share Capital", OPENING["share_capital"])
post("Reserves & Surplus", OPENING["reserves"])

TB_GROUPS = {
    "Purchases": "Direct Expenses", "Purchase Returns": "Direct Expenses",
    "Opening Stock": "Direct Expenses",
    "Salaries & Wages": "Indirect Expenses", "Rent": "Indirect Expenses",
    "Other Operating Expenses": "Indirect Expenses", "Depreciation": "Indirect Expenses",
    "Audit Fees": "Indirect Expenses",
    "Sales": "Direct Income",
    "Fixed Assets (Gross)": "Fixed Assets", "Accumulated Depreciation": "Fixed Assets",
    "Sundry Debtors": "Current Assets", "GST Input Credit": "Current Assets",
    "Bank - Axis Current": "Current Assets", "Cash in Hand": "Current Assets",
    "Sundry Creditors": "Current Liabilities", "GST Output Liability": "Current Liabilities",
    "Provision for Expenses": "Current Liabilities",
    "Share Capital": "Capital", "Reserves & Surplus": "Capital",
}
tb_rows = []
for ledger in TB_GROUPS:
    bal = led.get(ledger, 0)
    dr = -bal if bal < 0 else 0
    cr = bal if bal > 0 else 0
    tb_rows.append((ledger, TB_GROUPS[ledger], dr, cr))
tb_dr = sum(r[2] for r in tb_rows)
tb_cr = sum(r[3] for r in tb_rows)
assert tb_dr == tb_cr, (tb_dr, tb_cr)
assert set(led) <= set(TB_GROUPS), set(led) - set(TB_GROUPS)

# sanity: expected control balances
bank_bal = -led["Bank - Axis Current"]
cash_bal = -led["Cash in Hand"]
debtors = -led["Sundry Debtors"]
creditors = led["Sundry Creditors"]
assert debtors > 0 and creditors > 0

# duplicate sits in creditors: recompute independently
exp_creditors = (sum(p.total * len(p.bookings) for p in purchases)
                 - sum(a for p in purchases for _, a in p.payments)
                 - sum(c["total"] for c in cn_records)
                 + sum(c["total"] for c in cn_records if c["refund"]))
assert creditors == exp_creditors, (creditors, exp_creditors)

# ------------------------------------------------------------- bank streams ---

bank_events.sort(key=lambda e: (e["date"], e["prio"], e.get("desc") or "", e["ref"] or ""))
stmt_rows = []   # per statement line
book_rows = []   # per bank-book line
sbal = OPENING["bank"]
bbal = OPENING["bank"]
min_sbal = sbal
for e in bank_events:
    if not e.get("book_only"):
        sbal = sbal - e["debit"] + e["credit"]
        min_sbal = min(min_sbal, sbal)
        stmt_rows.append((e["date"], e["desc"], e["ref"], e["cparty"], e["debit"], e["credit"], sbal))
    if e["book"] is not None:
        bbal = bbal - e["debit"] + e["credit"]
        book_rows.append((e["date"], e["book"], e["mode"], e["ref"] or "BATCH",
                          e["debit"], e["credit"], bbal))
assert sbal == bbal == bank_bal, (sbal, bbal, bank_bal)
assert min_sbal > 0, min_sbal

# cash book
cash_events = ([(wd, "Cash withdrawn from bank", amt, 0) for wd, amt in withdrawals]
               + [(pd_, narr, 0, amt) for pd_, amt, narr in petty])
cash_events.sort(key=lambda e: (e[0], -e[2]))
cash_rows = []
cbal = OPENING["cash"]
for dt, narr, rcpt, pay in cash_events:
    cbal = cbal + rcpt - pay
    assert cbal >= 0, (dt, cbal)
    cash_rows.append((dt, narr, rcpt, pay, cbal))
assert cbal == cash_bal

# =================================================================== output ====

def wcsv(path, header, rows):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def wjson(path, obj):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")

# --- masters ---
wcsv("masters/vendor-master.csv",
     ["Vendor", "GSTIN", "PAN", "BankAccount", "IFSC", "Address", "ContactEmail",
      "PaymentTerms", "OnboardedOn"],
     [[v[0], v[1], v[2], v[3], v[4], v[5], v[6], f"Net {v[7]}", v[8]] for v in VENDORS])
wcsv("masters/employee-payroll.csv",
     ["EmpID", "Name", "Designation", "Department", "PAN", "BankAccount", "IFSC",
      "Address", "MonthlyGross", "ContactEmail", "DateOfJoining"],
     [[e[0], e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], e[9], e[10]] for e in EMPLOYEES])
wcsv("masters/customer-master.csv",
     ["Customer", "GSTIN", "Address", "ContactEmail", "CreditLimit", "CreditDays"],
     [[c[0], c[1], c[2], c[3], c[4], c[5]] for c in CUSTOMERS])

# --- registers ---
preg = []
for p in sorted(purchases, key=lambda x: (x.date, x.inv_no)):
    for _ in p.bookings:
        preg.append([p.inv_no, p.date.isoformat(), p.vendor, VEN[p.vendor][1],
                     p.taxable, p.gst, p.total])
wcsv("registers/purchase-register.csv",
     ["Invoice No", "Date", "Vendor", "GSTIN", "Taxable", "GST", "Total"], preg)

sreg = [[s.inv_no, s.date.isoformat(), s.customer, CUST[s.customer][1],
         s.taxable, s.gst, s.total] for s in sorted(sales, key=lambda x: x.inv_no)]
wcsv("registers/sales-register.csv",
     ["Invoice No", "Date", "Customer", "GSTIN", "Taxable", "GST", "Total"], sreg)
wcsv("registers/gstr-1.csv",
     ["Invoice No", "Date", "Customer", "GSTIN", "Taxable", "GST", "Total"], sreg)

g2b = []
for p in sorted(purchases, key=lambda x: (x.date, x.inv_no)):
    if p.in_2b:
        g2b.append([p.inv_no, p.date.isoformat(), p.vendor, VEN[p.vendor][1],
                    p.taxable, p.gst, p.total])
g2b.append([TWOB_ONLY[0], TWOB_ONLY[1].isoformat(), TWOB_ONLY[2], TWOB_ONLY[3],
            TWOB_ONLY[4], gst18(TWOB_ONLY[4]), TWOB_ONLY[4] + gst18(TWOB_ONLY[4])])
g2b.sort(key=lambda r: (r[1], r[0]))
wcsv("registers/gstr-2b.csv",
     ["Invoice No", "Date", "Vendor", "GSTIN", "Taxable", "GST", "Total"], g2b)

g3b = []
for (yy, mm) in MONTHS:
    out_tax = sum(s.taxable for s in sales if (s.date.year, s.date.month) == (yy, mm))
    out_gst = sum(s.gst for s in sales if (s.date.year, s.date.month) == (yy, mm))
    itc = sum(p.gst * len(p.bookings) for p in purchases
              if (p.date.year, p.date.month) == (yy, mm))
    itc -= sum(c["gst"] for c in cn_records if (c["date"].year, c["date"].month) == (yy, mm))
    g3b.append([f"{yy}-{mm:02d}", out_tax, out_gst, itc])
wcsv("registers/gstr-3b.csv",
     ["Month", "Outward Taxable", "Output GST", "ITC Claimed"], g3b)

# --- ledgers ---
pl_rows = []
for v in vouchers:
    if v["type"] == "Purchase":
        tx = -dict(v["entries"])["Purchases"]
        pl_rows.append([v["no"], v["date"].isoformat(), v["party"], v["narration"],
                        tx, 0, "Purchase"])
    elif v["type"] == "Credit Note":
        tx = dict(v["entries"])["Purchase Returns"]
        pl_rows.append([v["no"], v["date"].isoformat(), v["party"], v["narration"],
                        0, tx, "Credit Note"])
wcsv("ledgers/purchase-ledger.csv",
     ["Voucher No", "Date", "Vendor", "Narration", "Debit", "Credit", "VoucherType"], pl_rows)

sl_rows = [[v["no"], v["date"].isoformat(), v["party"], v["narration"],
            0, dict(v["entries"])["Sales"], "Sales"]
           for v in vouchers if v["type"] == "Sales"]
wcsv("ledgers/sales-ledger.csv",
     ["Voucher No", "Date", "Customer", "Narration", "Debit", "Credit", "VoucherType"], sl_rows)

wcsv("ledgers/bank-book.csv",
     ["Date", "Particulars", "Mode", "Ref", "Withdrawal", "Deposit", "Balance"],
     [[r[0].isoformat(), r[1], r[2], r[3], r[4], r[5], r[6]] for r in book_rows])
wcsv("ledgers/cash-book.csv",
     ["Date", "Narration", "Receipt", "Payment", "Balance"],
     [[r[0].isoformat(), r[1], r[2], r[3], r[4]] for r in cash_rows])
wcsv("ledgers/journal-register.csv",
     ["Journal No", "Date", "Narration", "DebitAccount", "CreditAccount", "Amount"],
     [[vno[("Journal", jr[1])], jr[0].isoformat(), jr[1], jr[2], jr[3], jr[4]]
      for jr in journal_rows])

# --- financials ---
wcsv("financials/trial-balance-fy25.csv",
     ["Ledger Account", "Group", "Debit", "Credit"],
     [[r[0], r[1], r[2], r[3]] for r in tb_rows])

# --- bank statements (monthly) ---
for (yy, mm) in MONTHS:
    rows = [[r[0].isoformat(), r[0].isoformat(), r[1], r[2], r[3], r[4], r[5], r[6]]
            for r in stmt_rows if (r[0].year, r[0].month) == (yy, mm)]
    wcsv(f"bank-statements/axis-current-{MONTH_NAMES[(yy, mm)]}.csv",
         ["Txn Date", "Value Date", "Description", "Cheque/Ref", "Counterparty A/c",
          "Debit", "Credit", "Balance"], rows)

# --- tally feed ---
NOTE = "MOCK Tally MCP response — fictional demo data (Konark Industries sample case), generated by _generate_case.py"
wjson("tally-feed/company-info.json",
      {"mcp": "tally", "tool": "get_company_info", "args": {}, "note": NOTE,
       "result": COMPANY})
wjson("tally-feed/daybook-fy25.json",
      {"mcp": "tally", "tool": "get_daybook",
       "args": {"company": COMPANY["companyName"], "fromDate": "2025-04-01",
                "toDate": "2026-03-31"},
       "note": NOTE,
       "result": {"voucherCount": len(vouchers),
                  "amountConvention": "debit negative / credit positive (Tally export convention)",
                  "vouchers": [{"voucherNumber": v["no"], "date": v["date"].isoformat(),
                                "voucherType": v["type"], "partyLedger": v["party"],
                                "narration": v["narration"],
                                "entries": [{"ledger": l, "amount": float(a)}
                                            for l, a in v["entries"]]}
                               for v in vouchers]}})
wjson("tally-feed/trial-balance.json",
      {"mcp": "tally", "tool": "get_trial_balance",
       "args": {"company": COMPANY["companyName"], "toDate": "2026-03-31"},
       "note": NOTE,
       "result": {"asOn": "2026-03-31", "totalDebit": float(tb_dr),
                  "totalCredit": float(tb_cr),
                  "rows": [{"ledger": r[0], "group": r[1], "debit": float(r[2]),
                            "credit": float(r[3])} for r in tb_rows]}})
ledger_masters = (
    [{"name": v[0], "parent": "Sundry Creditors", "gstin": v[1], "pan": v[2],
      "bankAccount": v[3], "ifsc": v[4], "address": v[5], "email": v[6]} for v in VENDORS]
    + [{"name": c[0], "parent": "Sundry Debtors", "gstin": c[1], "address": c[2],
        "email": c[3]} for c in CUSTOMERS]
    + [{"name": r[0], "parent": r[1]} for r in tb_rows])
wjson("tally-feed/ledger-masters.json",
      {"mcp": "tally", "tool": "get_ledger_masters",
       "args": {"company": COMPANY["companyName"]}, "note": NOTE,
       "result": {"ledgerCount": len(ledger_masters), "ledgers": ledger_masters}})

# ============================================================== self-checks ====

purch_taxable_booked = sum(p.taxable * len(p.bookings) for p in purchases)
sales_taxable = sum(s.taxable for s in sales)
assert -led["Purchases"] == purch_taxable_booked
assert led["Sales"] == sales_taxable
assert sum(r[4] for r in pl_rows) == purch_taxable_booked          # purchase ledger Dr
assert sum(r[5] for r in sl_rows) == sales_taxable                 # sales ledger Cr
assert sum(r[4] for r in preg) == purch_taxable_booked             # purchase register
assert sum(r[4] for r in sreg) == sales_taxable                    # sales register
assert led["Purchase Returns"] == sum(c["taxable"] for c in cn_records)
gst_input = purch_taxable_booked and (-led["GST Input Credit"])
assert gst_input == (sum(p.gst * len(p.bookings) for p in purchases)
                     - sum(c["gst"] for c in cn_records))
assert led["GST Output Liability"] == sum(s.gst for s in sales)

# uniqueness of bank accounts except the two planted collusion pairs
acc_owner = {}
planted_pairs = 0
for v in VENDORS:
    acc_owner.setdefault((v[3], v[4]), []).append(("V", v[0]))
for e in EMPLOYEES:
    acc_owner.setdefault((e[5], e[6]), []).append(("E", e[1]))
for k, owners in acc_owner.items():
    if len(owners) > 1:
        assert len(owners) == 2 and {o[0] for o in owners} == {"V", "E"}, owners
        planted_pairs += 1
assert planted_pairs == 2
assert VEN["Srikhetra Enterprises"][3:6] == (EMP["EMP-007"][5], EMP["EMP-007"][6], EMP["EMP-007"][7])
assert VEN["Nilachal Trading Co"][3:6] == (EMP["EMP-004"][5], EMP["EMP-004"][6], EMP["EMP-004"][7])

# GSTR-2B gap arithmetic
gaps = [p for p in purchases if not p.in_2b]
gap_itc = sum(p.gst for p in gaps)
dup_excess_itc = DUP.gst
reg_gst = sum(r[5] for r in preg)
g2b_gst = sum(r[5] for r in g2b)
extra_2b_gst = gst18(TWOB_ONLY[4])
assert reg_gst - g2b_gst == gap_itc + dup_excess_itc - extra_2b_gst

# structured payments all below limit
assert all(a < 200_000 for _, a in STRUCT.payments) and len(STRUCT.payments) == 3

# duplicate booked twice, register shows it twice
assert sum(1 for r in preg if r[0] == "KST/2025/118") == 2

# round-trips: payment out and near-equal credit back within days, both in bank stream
for p, cnno in [(RT1, "CN-02"), (RT2, "CN-03")]:
    cn = next(c for c in cn_records if c["cn"] == cnno)
    pay_date, pay_amt = p.payments[0]
    assert cn["refund"] and (cn["refund"] - pay_date).days <= 6
    assert abs(pay_amt - cn["total"]) < 10_000
    assert any(r[4] == pay_amt and r[0] == pay_date for r in stmt_rows)
    assert any(r[5] == cn["total"] and r[0] == cn["refund"] for r in stmt_rows)

# --------------------------------------------------------------- report --------

sre_paid = sum(a for p in purchases if p.vendor == "Srikhetra Enterprises" for _, a in p.payments)
ntc_paid = sum(a for p in purchases if p.vendor == "Nilachal Trading Co" for _, a in p.payments)

print("=== Konark Industries Pvt Ltd — FY25 sample case generated ===")
print(f"Vouchers in day-book:        {len(vouchers)}")
print(f"Purchase register rows:      {len(preg)}  (taxable {purch_taxable_booked:,})")
print(f"Sales register rows:         {len(sreg)}  (taxable {sales_taxable:,})")
print(f"GSTR-2B rows:                {len(g2b)}")
print(f"Bank statement lines:        {len(stmt_rows)}   Bank-book lines: {len(book_rows)}")
print(f"TB totals:                   Dr {tb_dr:,} == Cr {tb_cr:,}")
print(f"Bank closing:                statement {sbal:,} == book {bbal:,} == TB {bank_bal:,} (min intra-year {min_sbal:,})")
print(f"Cash closing:                {cash_bal:,}")
print(f"Sundry Debtors:              {debtors:,}   Sundry Creditors: {creditors:,}")
print()
print("--- planted anomalies ---")
print(f"Collusion 1 Srikhetra<->EMP-007 Pratap Swain: paid {sre_paid:,}")
print(f"Collusion 2 Nilachal<->EMP-004 Debashis Mohanty: paid {ntc_paid:,}")
print(f"Round-trip 1 CCS: out {RT1.payments[0][1]:,} on {RT1.payments[0][0]}, back {cn_records[1]['total']:,} on {cn_records[1]['refund']}")
print(f"Round-trip 2 DVF: out {RT2.payments[0][1]:,} on {RT2.payments[0][0]}, back {cn_records[2]['total']:,} on {cn_records[2]['refund']}")
print(f"Structured JIS/2025/077 total {STRUCT.total:,} paid as {[a for _, a in STRUCT.payments]}")
print(f"Duplicate KST/2025/118 booked twice: excess booking {DUP.total:,}, excess ITC {dup_excess_itc:,}")
print(f"GSTR-2B gaps: {[(p.inv_no, p.gst) for p in gaps]}  ITC at risk {gap_itc:,}")
print(f"2B-only invoice (not booked): {TWOB_ONLY[0]} GST {extra_2b_gst:,}")
print(f"Total ITC exposure (gaps + duplicate): {gap_itc + dup_excess_itc:,}")
print()
print("All self-checks passed.")
