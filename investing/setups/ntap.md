---
ticker: NTAP
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $175.01 holding the uptrend (no breakdown on volume)"
entry_price: 175.01
stop_price: 157.78
stop_logic: "chandelier trail: HH22 $188.98 - 3x ATR $10.40 = $157.78 — exit when decline exceeds ~3 average daily ranges"
target_price: 200.85
target_logic: "T1 $200.85 = entry $175.01 + 1.5x R (R=$17.23); T2 $226.68 = entry + 3x R; structure ceiling = 52w high $241.01"
holding_window_days: 21
catalyst: "2027-03-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $374.2M; pass"
invalidation: "loses EMA20 $175.01 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
