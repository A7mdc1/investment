---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $108.83 holding the uptrend (no breakdown on volume)"
entry_price: 108.83
stop_price: 94.02
stop_logic: "chandelier trail: HH22 $133.26 - 3x ATR $13.08 = $94.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 131.04
target_logic: "T1 $131.04 = entry $108.83 + 1.5x R (R=$14.81); T2 $153.26 = entry + 3x R; structure ceiling = 52w high $201.97"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $367.1M; pass"
invalidation: "loses EMA20 $108.83 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
