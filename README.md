# Netflix Free Cash Flow: Scenarios After the Warner Bros. Deal

Rebuilds Netflix's free cash flow from its 10-K filings, strips the one-time Warner Bros. breakup fee out of 2026, and projects three scenarios through 2030.

![Netflix FCF scenarios](assets/fcf_scenarios.svg)

## Results

- **From burning $3.1B in 2019 to generating $9.5B** of free cash flow in 2025
- **2026 guidance is about $12B, but $2.8B of that is a one-time breakup fee.** Recurring free cash flow is closer to **$9.2B**, which is the right starting point for a forecast
- **2030 free cash flow:** $12.3B (downside), **$18.2B (base)**, $21.9B (upside)

![2026 FCF bridge](assets/fcf_2026_bridge.svg)

## How It Works

- **History (2016–2025):** pulled from 10-K filings through the SEC's XBRL API. Free cash flow = operating cash flow − capex
- **2026 anchor:** Q3 2026 shareholder letter guidance, less the breakup fee
- **Three drivers per scenario:**

| Scenario | Revenue growth 2027–30 | Operating margin 2030 | FCF conversion |
|---|---|---|---|
| Upside | 13% → 10% | 38.5% | 0.72 |
| Base | 11% → 8% | 36.5% | 0.68 |
| Downside | 7% → 5% | 32.0% | 0.60 |

## Run It

```bash
pip install pandas
python src/fcf_scenarios.py
```

Data files, sources and full method: [METHODOLOGY.md](METHODOLOGY.md)
