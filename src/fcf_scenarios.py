"""
Netflix free cash flow scenarios, 2026-2030.

Drivers per scenario: revenue growth, operating margin, and FCF conversion
(free cash flow / operating income). History comes from Netflix 10-K data
(SEC XBRL); 2026 is anchored to the company's October 2026 guidance.

Run from repo root: python src/fcf_scenarios.py
"""
import pandas as pd

HIST = pd.read_csv("data/netflix_annual_sec.csv")
TERMINATION_FEE = 2800          # one-time, received Q1 2026
REV_2026 = 51100                 # guidance, $M
MARGIN_2026 = 0.315              # guidance
FCF_2026_REPORTED = 12000        # guidance incl. fee
FCF_2026_CORE = FCF_2026_REPORTED - TERMINATION_FEE

SCENARIOS = {
    # name: (revenue growth 2027->2030, op margin 2027->2030, FCF conversion)
    "Upside: ads and pricing compound": ([0.13, 0.12, 0.11, 0.10], [0.340, 0.360, 0.375, 0.385], 0.72),
    "Base: guidance trend continues":   ([0.11, 0.10, 0.09, 0.08], [0.330, 0.345, 0.355, 0.365], 0.68),
    "Downside: growth stalls, content and sports costs rise": ([0.07, 0.06, 0.05, 0.05], [0.315, 0.315, 0.320, 0.320], 0.60),
}


def project():
    rows = []
    for name, (growth, margin, conv) in SCENARIOS.items():
        rev = REV_2026
        rows.append({"scenario": name, "year": 2026, "revenue": REV_2026,
                     "operating_margin": MARGIN_2026, "operating_income": REV_2026 * MARGIN_2026,
                     "fcf": FCF_2026_CORE, "fcf_reported": FCF_2026_REPORTED})
        for i, year in enumerate(range(2027, 2031)):
            rev *= 1 + growth[i]
            oi = rev * margin[i]
            rows.append({"scenario": name, "year": year, "revenue": rev,
                         "operating_margin": margin[i], "operating_income": oi,
                         "fcf": oi * conv, "fcf_reported": oi * conv})
    df = pd.DataFrame(rows)
    df["fcf_margin"] = df.fcf / df.revenue
    return df.round(3)


def conversion_history():
    h = HIST.copy()
    h["fcf_conversion"] = (h.free_cash_flow / h.operating_income).round(2)
    h["fcf_margin"] = (h.free_cash_flow / h.revenue).round(3)
    return h


if __name__ == "__main__":
    out = project()
    out.to_csv("data/fcf_scenarios_output.csv", index=False)
    print(conversion_history()[["year", "fcf_conversion", "fcf_margin"]].tail(5).to_string(index=False))
    print(out[out.year == 2030][["scenario", "revenue", "fcf", "fcf_margin"]].to_string(index=False))
    print(out.groupby("scenario").fcf.sum().round(0))
