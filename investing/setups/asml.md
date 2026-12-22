---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1339.39 ahead of the 2027-01-27 print"
entry_price: 1339.39
stop_price: 1256.29
stop_logic: "chandelier trail: HH22 $1441.13 - 3x ATR $61.61 = $1256.29 — exit when decline exceeds ~3 average daily ranges"
target_price: 1464.04
target_logic: "T1 $1464.04 = entry $1339.39 + 1.5x R (R=$83.10); T2 $1588.69 = entry + 3x R; structure ceiling = 52w high $1996.11"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2256.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($61.61)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
