---
ticker: VLO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $347.26 ahead of the 2027-01-28 print"
entry_price: 347.26
stop_price: 340.90
stop_logic: "chandelier trail: HH22 $379.28 - 3x ATR $12.79 = $340.90 — exit when decline exceeds ~3 average daily ranges"
target_price: 356.79
target_logic: "T1 $356.79 = entry $347.26 + 1.5x R (R=$6.36); T2 $366.33 = entry + 3x R; structure ceiling = 52w high $459.95"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $841.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.79)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
