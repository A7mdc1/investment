---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $62.64 holding the uptrend (no breakdown on volume)"
entry_price: 62.64
stop_price: 61.94
stop_logic: "chandelier trail: HH22 $68.39 - 3x ATR $2.15 = $61.94 — exit when decline exceeds ~3 average daily ranges"
target_price: 63.70
target_logic: "T1 $63.70 = entry $62.64 + 1.5x R (R=$0.71); T2 $64.76 = entry + 3x R; structure ceiling = 52w high $80.63"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $207.1M; pass"
invalidation: "loses EMA20 $62.64 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
