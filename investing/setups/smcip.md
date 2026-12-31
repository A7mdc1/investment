---
ticker: SMCIP
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $44.20 holding the uptrend (no breakdown on volume)"
entry_price: 44.20
stop_price: 43.15
stop_logic: "chandelier trail: HH22 $49.43 - 3x ATR $2.09 = $43.15 — exit when decline exceeds ~3 average daily ranges"
target_price: 45.77
target_logic: "T1 $45.77 = entry $44.20 + 1.5x R (R=$1.05); T2 $47.35 = entry + 3x R; structure ceiling = 52w high $74.14"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $10.1M; pass"
invalidation: "loses EMA20 $44.20 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check inconclusive (no market cap) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
