---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1434.43 ahead of the 2027-01-27 print"
entry_price: 1434.43
stop_price: 1258.32
stop_logic: "chandelier trail: HH22 $1443.72 - 3x ATR $61.80 = $1258.32 — exit when decline exceeds ~3 average daily ranges"
target_price: 1698.59
target_logic: "T1 $1698.59 = entry $1434.43 + 1.5x R (R=$176.11); T2 $1962.75 = entry + 3x R; structure ceiling = 52w high $1995.03"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2468.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($61.80)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-20 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
