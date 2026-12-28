---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $112.09 holding the uptrend (no breakdown on volume)"
entry_price: 112.09
stop_price: 105.16
stop_logic: "chandelier trail: HH22 $128.66 - 3x ATR $7.83 = $105.16 — exit when decline exceeds ~3 average daily ranges"
target_price: 122.48
target_logic: "T1 $122.48 = entry $112.09 + 1.5x R (R=$6.93); T2 $132.87 = entry + 3x R; structure ceiling = 52w high $201.82"
holding_window_days: 21
catalyst: "2027-03-15 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $209.5M; pass"
invalidation: "loses EMA20 $112.09 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
