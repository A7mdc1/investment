---
ticker: LLY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1374.86 ahead of the 2027-02-03 print"
entry_price: 1374.86
stop_price: 1364.55
stop_logic: "chandelier trail: HH22 $1475.25 - 3x ATR $36.90 = $1364.55 — exit when decline exceeds ~3 average daily ranges"
target_price: 1390.33
target_logic: "T1 $1390.33 = entry $1374.86 + 1.5x R (R=$10.31); T2 $1405.80 = entry + 3x R; structure ceiling = 52w high $1475.17"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $4166.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($36.90)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
