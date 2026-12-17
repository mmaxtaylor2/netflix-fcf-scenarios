# Netflix Free Cash Flow: Scenarios After the Warner Bros. Deal

How much cash will Netflix really generate after walking away from Warner Bros.? This project rebuilds Netflix's free cash flow history from its 10-K filings, strips the one-time breakup fee out of 2026, and projects three scenarios through 2030.

## At a Glance

![Netflix FCF scenarios](assets/fcf_scenarios.svg)

- Netflix went from burning **$3.1B** of cash in 2019 to generating **$9.5B** of free cash flow in 2025
- In October 2026, Netflix guided to about **$12B** of 2026 free cash flow, cut from $12.5B because of a Q4 real estate transaction
- By 2030, free cash flow lands between **$12.3B** (downside) and **$21.9B** (upside), with **$18.2B** in the base case

![2026 FCF bridge](assets/fcf_2026_bridge.svg)

- **$2.8B of the 2026 number is a one-time breakup fee** from the failed Warner Bros. acquisition, received in Q1. Recurring free cash flow is closer to **$9.2B**, so the right starting point for a forecast is $9.2B, not $12B

## Business Question

After its Warner Bros. acquisition collapsed, a trimmed ad-revenue outlook (now ~$2.7B for 2026) and rising sports rights costs, what free cash flow can Netflix sustain, and how sensitive is it to growth, margins and cash conversion?

## Why This Matters

Free cash flow funds buybacks, debt paydown and future deals. Reading a headline number without separating one-time items leads to the wrong forecast. This is the same exercise an FP&A or equity analyst does after every earnings release.

## Method

1. **History (2016–2025):** revenue, operating income, operating cash flow and capex pulled from Netflix's 10-K filings through the SEC's XBRL API. Free cash flow = operating cash flow minus capex, matching Netflix's own definition
2. **2026 anchor:** the Q3 2026 shareholder letter guidance: $51.1B revenue, 31.5% operating margin, ~$12B free cash flow, less the $2.8B breakup fee
3. **Three drivers per scenario:** revenue growth, operating margin and FCF conversion (free cash flow ÷ operating income). Conversion was 0.66–0.71 in 2024–25

| Scenario | Revenue growth 2027–30 | Operating margin 2030 | FCF conversion |
|---|---|---|---|
| Upside: ads and pricing compound | 13% → 10% | 38.5% | 0.72 |
| Base: guidance trend continues | 11% → 8% | 36.5% | 0.68 |
| Downside: growth stalls, content and sports costs rise | 7% → 5% | 32.0% | 0.60 |

## Repository Contents

| File | What it contains |
|---|---|
| `data/netflix_annual_sec.csv` | 10-K history, 2016–2025 ($M) |
| `data/netflix_2026_guidance.csv` | 2026 quarterly FCF and guidance, with sources |
| `src/fcf_scenarios.py` | Scenario engine |
| `data/fcf_scenarios_output.csv` | Projected revenue, operating income and FCF by scenario |

## How to Run

```bash
pip install pandas
python src/fcf_scenarios.py
```

## Sources

- Netflix 10-K filings via SEC EDGAR XBRL (companyfacts API)
- Netflix shareholder letters: Q4 2025, Q1 2026, Q2 2026 and Q3 2026 (October 20, 2026)

## Scope Note

Scenario assumptions are my own and are meant to frame a range, not to predict the stock. This is a portfolio project, not investment advice.
