---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $253.35 holding the uptrend (no breakdown on volume)"
entry_price: 253.35
stop_price: 241.69
stop_logic: "chandelier trail: HH22 $274.27 - 3x ATR $10.86 = $241.69 — exit when decline exceeds ~3 average daily ranges"
target_price: 270.83
target_logic: "T1 $270.83 = entry $253.35 + 1.5x R (R=$11.66); T2 $288.32 = entry + 3x R; structure ceiling = 52w high $340.69"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $365.7M; pass"
invalidation: "loses EMA20 $253.35 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
