---
ticker: RDDT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $99.88 holding the uptrend (no breakdown on volume)"
entry_price: 99.88
stop_price: 84.07
stop_logic: "chandelier trail: HH22 $106.38 - 3x ATR $7.44 = $84.07 — exit when decline exceeds ~3 average daily ranges"
target_price: 123.61
target_logic: "T1 $123.61 = entry $99.88 + 1.5x R (R=$15.82); T2 $147.34 = entry + 3x R; structure ceiling = 52w high $263.81"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $488.0M; pass"
invalidation: "loses EMA20 $99.88 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
