---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1345.09 ahead of the 2027-01-27 print"
entry_price: 1345.09
stop_price: 1256.73
stop_logic: "chandelier trail: HH22 $1441.13 - 3x ATR $61.47 = $1256.73 — exit when decline exceeds ~3 average daily ranges"
target_price: 1477.62
target_logic: "T1 $1477.62 = entry $1345.09 + 1.5x R (R=$88.35); T2 $1610.15 = entry + 3x R; structure ceiling = 52w high $1995.68"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2231.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($61.47)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
