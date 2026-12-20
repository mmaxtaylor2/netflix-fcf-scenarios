# Netflix Free Cash Flow Scenarios

**Skills:** Python (pandas) · SEC XBRL API · free cash flow analysis · scenario forecasting

**Keywords:** Free cash flow · Financial forecasting · Scenario analysis · SEC filings · Long-range planning

I rebuilt Netflix's free cash flow from its 10-K filings, took the one-time Warner Bros. termination fee out of 2026, and projected three scenarios through 2030.

![Netflix FCF scenarios](assets/fcf_scenarios.svg)

**What I found**
- **Netflix went from burning $3.1B in 2019 to generating $9.5B** of free cash flow in 2025
- **2026 guidance is about $12B, but $2.8B of that is a one-time termination fee.** Recurring free cash flow is closer to $9.2B, which is the right starting point for a forecast
- **2030 free cash flow:** $12.3B in the downside case, $18.2B in the base case and $21.9B in the upside case

![2026 FCF bridge](assets/fcf_2026_bridge.svg)

| Scenario | Revenue growth 2027–30 | Operating margin 2030 | FCF conversion |
|---|---|---|---|
| Upside | 13% → 10% | 38.5% | 0.72 |
| Base | 11% → 8% | 36.5% | 0.68 |
| Downside | 7% → 5% | 32.0% | 0.60 |

**Run it:**
```bash
pip install pandas
python src/fcf_scenarios.py
```

**Notes:** free cash flow = operating cash flow − capex. History (2016–2025) comes from the SEC's XBRL API and the 2026 starting point from the Q3 2026 shareholder letter. Sources and method: [METHODOLOGY.md](METHODOLOGY.md).

## Pipeline

```mermaid
flowchart LR
    S0["SEC XBRL<br/>10-K cash flows"]
    S1["Free cash flow<br/>2016–2025"]
    S2["Remove one-time fee<br/>2026 anchor"]
    S3["3 scenarios<br/>to 2030"]
    S4["Charts"]
    S0 --> S1 --> S2 --> S3 --> S4
```
