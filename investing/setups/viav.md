---
ticker: VIAV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $36.18 ahead of the 2027-02-03 print"
entry_price: 36.18
stop_price: 30.25
stop_logic: "chandelier trail: HH22 $37.66 - 3x ATR $2.47 = $30.25 — exit when decline exceeds ~3 average daily ranges"
target_price: 45.07
target_logic: "T1 $45.07 = entry $36.18 + 1.5x R (R=$5.93); T2 $53.97 = entry + 3x R; structure ceiling = 52w high $60.40"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $151.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.47)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
