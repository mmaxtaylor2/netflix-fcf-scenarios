# Netflix Free Cash Flow Scenarios: Methodology

The full write-up behind the [README](README.md): framework, assumptions, outputs and screenshots.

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
