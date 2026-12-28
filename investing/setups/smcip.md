---
ticker: SMCIP
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $43.95 holding the uptrend (no breakdown on volume)"
entry_price: 43.95
stop_price: 42.74
stop_logic: "chandelier trail: HH22 $49.43 - 3x ATR $2.23 = $42.74 — exit when decline exceeds ~3 average daily ranges"
target_price: 45.75
target_logic: "T1 $45.75 = entry $43.95 + 1.5x R (R=$1.20); T2 $47.56 = entry + 3x R; structure ceiling = 52w high $74.19"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $12.3M; pass"
invalidation: "loses EMA20 $43.95 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check inconclusive (no market cap) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
