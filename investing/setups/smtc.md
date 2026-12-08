---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $107.13 holding the uptrend (no breakdown on volume)"
entry_price: 107.13
stop_price: 95.81
stop_logic: "chandelier trail: HH22 $129.54 - 3x ATR $11.24 = $95.81 — exit when decline exceeds ~3 average daily ranges"
target_price: 124.11
target_logic: "T1 $124.11 = entry $107.13 + 1.5x R (R=$11.32); T2 $141.09 = entry + 3x R; structure ceiling = 52w high $202.17"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $301.0M; pass"
invalidation: "loses EMA20 $107.13 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
