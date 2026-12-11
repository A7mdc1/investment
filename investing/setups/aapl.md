---
ticker: AAPL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $340.46 ahead of the 2027-01-28 print"
entry_price: 340.46
stop_price: 339.57
stop_logic: "chandelier trail: HH22 $360.83 - 3x ATR $7.09 = $339.57 — exit when decline exceeds ~3 average daily ranges"
target_price: 341.79
target_logic: "T1 $341.79 = entry $340.46 + 1.5x R (R=$0.89); T2 $343.12 = entry + 3x R; structure ceiling = 52w high $360.66"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $14225.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.09)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
