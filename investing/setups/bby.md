---
ticker: BBY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $97.48 holding the uptrend (no breakdown on volume)"
entry_price: 97.48
stop_price: 95.75
stop_logic: "chandelier trail: HH22 $106.44 - 3x ATR $3.57 = $95.75 — exit when decline exceeds ~3 average daily ranges"
target_price: 100.08
target_logic: "T1 $100.08 = entry $97.48 + 1.5x R (R=$1.73); T2 $102.67 = entry + 3x R; structure ceiling = 52w high $106.46"
holding_window_days: 21
catalyst: "2027-03-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $376.8M; pass"
invalidation: "loses EMA20 $97.48 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
