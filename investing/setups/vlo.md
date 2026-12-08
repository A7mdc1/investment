---
ticker: VLO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $343.44 ahead of the 2027-01-28 print"
entry_price: 343.44
stop_price: 340.36
stop_logic: "chandelier trail: HH22 $379.28 - 3x ATR $12.97 = $340.36 — exit when decline exceeds ~3 average daily ranges"
target_price: 348.05
target_logic: "T1 $348.05 = entry $343.44 + 1.5x R (R=$3.07); T2 $352.66 = entry + 3x R; structure ceiling = 52w high $459.75"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $856.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.97)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
