---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $221.89 holding the uptrend (no breakdown on volume)"
entry_price: 221.89
stop_price: 187.66
stop_logic: "chandelier trail: HH22 $267.50 - 3x ATR $26.61 = $187.66 — exit when decline exceeds ~3 average daily ranges"
target_price: 273.22
target_logic: "T1 $273.22 = entry $221.89 + 1.5x R (R=$34.22); T2 $324.55 = entry + 3x R; structure ceiling = 52w high $440.15"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2209.5M; pass"
invalidation: "loses EMA20 $221.89 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
