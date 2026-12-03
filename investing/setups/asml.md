---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1364.53 ahead of the 2027-01-27 print"
entry_price: 1364.53
stop_price: 1359.89
stop_logic: "chandelier trail: HH22 $1575.60 - 3x ATR $71.90 = $1359.89 — exit when decline exceeds ~3 average daily ranges"
target_price: 1371.48
target_logic: "T1 $1371.48 = entry $1364.53 + 1.5x R (R=$4.63); T2 $1378.43 = entry + 3x R; structure ceiling = 52w high $1994.92"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2607.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($71.90)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
