---
ticker: TS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $56.59 holding the uptrend (no breakdown on volume)"
entry_price: 56.59
stop_price: 55.73
stop_logic: "chandelier trail: HH22 $60.88 - 3x ATR $1.72 = $55.73 — exit when decline exceeds ~3 average daily ranges"
target_price: 57.89
target_logic: "T1 $57.89 = entry $56.59 + 1.5x R (R=$0.87); T2 $59.19 = entry + 3x R; structure ceiling = 52w high $63.20"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $58.0M; pass"
invalidation: "loses EMA20 $56.59 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
