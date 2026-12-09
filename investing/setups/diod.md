---
ticker: DIOD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $82.40 holding the uptrend (no breakdown on volume)"
entry_price: 82.40
stop_price: 75.62
stop_logic: "chandelier trail: HH22 $94.64 - 3x ATR $6.34 = $75.62 — exit when decline exceeds ~3 average daily ranges"
target_price: 92.56
target_logic: "T1 $92.56 = entry $82.40 + 1.5x R (R=$6.78); T2 $102.73 = entry + 3x R; structure ceiling = 52w high $126.01"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $39.2M; pass"
invalidation: "loses EMA20 $82.40 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
