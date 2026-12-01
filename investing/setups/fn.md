---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $327.66 holding the uptrend (no breakdown on volume)"
entry_price: 327.66
stop_price: 278.61
stop_logic: "chandelier trail: HH22 $379.43 - 3x ATR $33.61 = $278.61 — exit when decline exceeds ~3 average daily ranges"
target_price: 401.23
target_logic: "T1 $401.23 = entry $327.66 + 1.5x R (R=$49.05); T2 $474.80 = entry + 3x R; structure ceiling = 52w high $748.43"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $420.7M; pass"
invalidation: "loses EMA20 $327.66 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
