---
ticker: PR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $22.08 holding the uptrend (no breakdown on volume)"
entry_price: 22.08
stop_price: 21.23
stop_logic: "chandelier trail: HH22 $23.64 - 3x ATR $0.80 = $21.23 — exit when decline exceeds ~3 average daily ranges"
target_price: 23.36
target_logic: "T1 $23.36 = entry $22.08 + 1.5x R (R=$0.85); T2 $24.64 = entry + 3x R; structure ceiling = 52w high $26.06"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $194.3M; pass"
invalidation: "loses EMA20 $22.08 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-05 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
