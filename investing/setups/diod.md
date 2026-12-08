---
ticker: DIOD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $82.82 holding the uptrend (no breakdown on volume)"
entry_price: 82.82
stop_price: 74.78
stop_logic: "chandelier trail: HH22 $94.64 - 3x ATR $6.62 = $74.78 — exit when decline exceeds ~3 average daily ranges"
target_price: 94.90
target_logic: "T1 $94.90 = entry $82.82 + 1.5x R (R=$8.05); T2 $106.97 = entry + 3x R; structure ceiling = 52w high $126.09"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $39.8M; pass"
invalidation: "loses EMA20 $82.82 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
