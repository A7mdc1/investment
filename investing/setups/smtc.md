---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $106.03 holding the uptrend (no breakdown on volume)"
entry_price: 106.03
stop_price: 98.02
stop_logic: "chandelier trail: HH22 $129.54 - 3x ATR $10.51 = $98.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 118.04
target_logic: "T1 $118.04 = entry $106.03 + 1.5x R (R=$8.01); T2 $130.05 = entry + 3x R; structure ceiling = 52w high $202.02"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $266.8M; pass"
invalidation: "loses EMA20 $106.03 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
