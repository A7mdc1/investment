---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $106.67 holding the uptrend (no breakdown on volume)"
entry_price: 106.67
stop_price: 96.84
stop_logic: "chandelier trail: HH22 $129.54 - 3x ATR $10.90 = $96.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 121.41
target_logic: "T1 $121.41 = entry $106.67 + 1.5x R (R=$9.83); T2 $136.16 = entry + 3x R; structure ceiling = 52w high $201.83"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $287.6M; pass"
invalidation: "loses EMA20 $106.67 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
