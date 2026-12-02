---
ticker: ORCL-PD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $37.63 holding the uptrend (no breakdown on volume)"
entry_price: 37.63
stop_price: 35.68
stop_logic: "chandelier trail: HH22 $41.50 - 3x ATR $1.94 = $35.68 — exit when decline exceeds ~3 average daily ranges"
target_price: 40.57
target_logic: "T1 $40.57 = entry $37.63 + 1.5x R (R=$1.95); T2 $43.50 = entry + 3x R; structure ceiling = 52w high $67.91"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $34.3M; pass"
invalidation: "loses EMA20 $37.63 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check inconclusive (no market cap) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
