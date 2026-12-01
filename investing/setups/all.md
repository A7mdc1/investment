---
ticker: ALL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $263.55 holding the uptrend (no breakdown on volume)"
entry_price: 263.55
stop_price: 260.27
stop_logic: "chandelier trail: HH22 $280.00 - 3x ATR $6.58 = $260.27 — exit when decline exceeds ~3 average daily ranges"
target_price: 268.46
target_logic: "T1 $268.46 = entry $263.55 + 1.5x R (R=$3.28); T2 $273.38 = entry + 3x R; structure ceiling = 52w high $279.92"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $428.8M; pass"
invalidation: "loses EMA20 $263.55 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check FLAGGED: industry 'Insurance - Property & Casualty' matches 'insurance' — core business fails screen
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
