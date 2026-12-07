# 🛰️ Project Orbit: Iridium Communications Inc. (NASDAQ: IRDM) Take-Private LBO & Valuation Model

[![Financial Model](https://img.shields.io/badge/Excel_LBO_Model-1,470_Dynamic_Formulas-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](./Project_Orbit_IRDM_LBO.xlsx)
[![Monte Carlo](https://img.shields.io/badge/Python_Monte_Carlo-10,000_Trials-3776AB?style=for-the-badge&logo=python&logoColor=white)](./orbit_monte_carlo.py)
[![IC Memo](https://img.shields.io/badge/Investment_Committee_Memo-PDF_Report-B30B00?style=for-the-badge&logo=adobe-acrobat-reader&logoColor=white)](./Project_Orbit_Investment_Memo.pdf)
[![Data Source](https://img.shields.io/badge/Data_Source-SEC_EDGAR_10K%2F10Q-003366?style=for-the-badge)](https://www.sec.gov/edgar/browse/?CIK=0001418819)

An institutional-grade **Leveraged Buyout (LBO)**, **Take-Private Valuation**, and **Stochastic Risk Simulation** repository evaluating **Iridium Communications Inc. (NASDAQ: IRDM)** as a Private Equity buyout target—benchmarked against Rocket Lab’s competing strategic merger proposal (~$8.0B EV).

Designed at the intersection of **Telecommunications Systems Engineering (LEO L-Band / 5G NTN)** and **Corporate Finance (M&A / Private Equity)**, this project models Iridium’s post-NEXT capital expenditure cash-harvesting phase, debt paydown capacity, and sponsor return sensitivity.

---

## 📂 Repository Deliverables & Direct Access

| Deliverable | File Link | Description |
| :--- | :--- | :--- |
| **Dynamic 6-Tab LBO Model** | [`Project_Orbit_IRDM_LBO.xlsx`](./Project_Orbit_IRDM_LBO.xlsx) | Full 3-statement operating model, debt schedule with cash sweep, TSM dilution, and sensitivity matrices (1,470 live formulas, 0 errors). |
| **Investment Committee Memo** | [`Project_Orbit_Investment_Memo.pdf`](./Project_Orbit_Investment_Memo.pdf) | Executive PE Investment Committee memorandum covering deal thesis, L-band spectrum moat, Starlink/D2C threat analysis, and bid ceiling discipline. |
| **Monte Carlo & Audit Script** | [`orbit_monte_carlo.py`](./orbit_monte_carlo.py) | Automated workbook formula auditor and 10,000-trial stochastic IRR simulation engine comparing credit-constrained vs. target leverage structures. |
| **IC Valuation & Risk Charts** | [`orbit_ic_charts.png`](./orbit_ic_charts.png) | High-resolution visualization of 10,000-trial IRR distributions and Enterprise Value benchmarking. |

---

## 📊 Executive Transaction & Valuation Summary

* **Target Company:** Iridium Communications Inc. ([NASDAQ: IRDM](https://finance.yahoo.com/quote/IRDM))
* **Baseline Market Price:** `$46.00 / share` (`110.52M` fully diluted shares via Treasury Stock Method)
* **Proposed LBO Offer Price:** `$58.65 / share` (**+27.5% Control Premium**)
* **Implied Entry Enterprise Value:** **`$8,543.56M`** (**18.11x** LTM Sep-2026 Adjusted EBITDA of `$471.87M`; **9.46x** LTM Revenue of `$902.97M`)
* **Strategic Benchmark:** Rocket Lab Strategic Merger Proposal at **`$8,000.00M` EV** (`~$53.73 / share` implied cash-equivalent value)

### Capitalization & Returns Comparison (2027E – 2031E)

| Metric | Mode 1: Credit-Market Leverage (5.75x) | Mode 2: Target Capital Structure (57.5% Debt) |
| :--- | :---: | :---: |
| **Total New Debt Raised** | `$2,713.27M` (4.25x TLB + 1.50x Senior Notes) | `$5,067.06M` (~10.74x LTM Adj. EBITDA) |
| **Sponsor Equity Contribution** | `$6,051.16M` (68.7% of Sources) | `$3,697.37M` (42.0% of Sources) |
| **2031E Exit Adjusted EBITDA** | `$623.51M` (55.2% Margin) | `$623.51M` (55.2% Margin) |
| **2031E Exit Net Debt** | `$1,516.26M` (2.43x Net Leverage) | `$4,578.00M` (7.34x Net Leverage) |
| **Base Case 5-Year IRR / MoIC** | **10.06% IRR** (`1.62x MoIC`) | **12.57% IRR** (`1.78x MoIC`) |
| **Monte Carlo Mean IRR (10k Trials)** | **9.85%** (P10–P90: `5.1% – 14.5%`) | **12.16%** (P10–P90: `4.9% – 19.1%`) |
| **PE Bid Ceiling (for 20.0% IRR)** | **`$39.81 / share`** (`$6,461M EV`) | **`$43.15 / share`** (`$6,830M EV` at +1.5x exit) |

> **Investment Committee Takeaway:** At an entry valuation of `18.11x` LTM Adjusted EBITDA (`$58.65/share`), a standalone financial sponsor cannot reach a standard **20.0% PE IRR hurdle** without significant multiple expansion or aggressive leverage, demonstrating why a strategic acquirer like **Rocket Lab (`$8.0B EV`)** can justify a control premium through vertical launch and payload integration synergies.

---

## 📈 Stochastic Risk Analysis & Valuation Benchmark

![Project Orbit Monte Carlo IRR Distribution and Enterprise Value Comparison](./orbit_ic_charts.png)

---

## 🏗️ Workbook Architecture (`Project_Orbit_IRDM_LBO.xlsx`)

1. **`Executive_Summary`**: Transaction overview, Sources & Uses bridge, credit statistics at close, live scenario returns (`IRR` & `MoIC`), and Bid Ceiling summary.
2. **`Assumptions_Drivers`**: Centralized control center featuring a live `CHOOSE()` Scenario Switch (`1 = Base`, `2 = Bull`, `3 = Bear`), circularity Circuit Breaker, and Financing Mode toggle.
3. **`Historical_LTM`**: Audited historical financials (`FY2023–FY2025` & `LTM Sep-2026`) extracted directly from SEC filings, including segment breakdowns (Voice/Data, IoT, Broadband, Hosted Payload/Aireon, Government) and Adjusted EBITDA reconciliations.
4. **`Operating_Model`**: Integrated 3-statement financial forecast (`2027E–2031E`) capturing post-Iridium NEXT CapEx moderation (`12.5%` $\rightarrow$ `7.5%` of revenue) and full balance sheet balancing (`Assets - [Liabilities + Equity] = 0.00` across all periods).
5. **`Debt_Schedule`**: Multi-tranche debt waterfall modeling the `$150M` Revolving Credit Facility (`SOFR + 275 bps`), Term Loan B (`SOFR + 325 bps`, `1.0%` mandatory amortization, `100%` excess cash sweep), and `8.50%` Senior High-Yield Notes.
6. **`Returns_Sensitivity`**: 5-year sponsor cash flow vectors and two-dimensional sensitivity matrices across Offer Premium (`25.0%–30.0%`), Exit EV/EBITDA Multiples (`16.61x–19.61x`), Exit Horizon (`Years 3–5`), and Target IRR Bid Ceilings.

---

## 🔍 Official SEC EDGAR Data Sources

All historical financial statements, share counts, and debt footnotes are sourced directly from official filings with the U.S. Securities and Exchange Commission:

* **FY2025 Annual Report (Form 10-K, Period Ended Dec 31, 2025):** [SEC EDGAR Filing Index](https://www.sec.gov/Archives/edgar/data/0001418819/000141881926000009/0001418819-26-000009-index.htm) | [Direct iXBRL Document](https://www.sec.gov/Archives/edgar/data/0001418819/000141881926000009/irdm-20251231.htm)
* **Q3 2026 Quarterly Report (Form 10-Q, Period Ended Sep 30, 2026):** [SEC EDGAR Filing Index](https://www.sec.gov/Archives/edgar/data/0001418819/000141881926000052/0001418819-26-000052-index.htm) | [Direct iXBRL Document](https://www.sec.gov/Archives/edgar/data/0001418819/000141881926000052/irdm-20260930.htm)

---

## ⚙️ Quick Start: Running the Audit & Monte Carlo Engine

```bash
# 1. Clone the repository
git clone [https://github.com/ardaozgur16/Project-Orbit-IRDM-LBO.git](https://github.com/ardaozgur16/Project-Orbit-IRDM-LBO.git)
cd Project-Orbit-IRDM-LBO

# 2. Install required Python dependencies
pip install openpyxl numpy matplotlib

# 3. Execute formula audit and 10,000-trial Monte Carlo simulation
python orbit_monte_carlo.py
