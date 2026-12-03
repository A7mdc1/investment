---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $109.02 holding the uptrend (no breakdown on volume)"
entry_price: 109.02
stop_price: 96.08
stop_logic: "chandelier trail: HH22 $133.26 - 3x ATR $12.39 = $96.08 — exit when decline exceeds ~3 average daily ranges"
target_price: 128.44
target_logic: "T1 $128.44 = entry $109.02 + 1.5x R (R=$12.94); T2 $147.86 = entry + 3x R; structure ceiling = 52w high $201.88"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $345.2M; pass"
invalidation: "loses EMA20 $109.02 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
