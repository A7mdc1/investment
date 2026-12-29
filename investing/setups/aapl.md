---
ticker: AAPL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $343.37 ahead of the 2027-01-28 print"
entry_price: 343.37
stop_price: 341.63
stop_logic: "chandelier trail: HH22 $359.50 - 3x ATR $5.96 = $341.63 — exit when decline exceeds ~3 average daily ranges"
target_price: 345.97
target_logic: "T1 $345.97 = entry $343.37 + 1.5x R (R=$1.74); T2 $348.58 = entry + 3x R; structure ceiling = 52w high $360.68"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $13752.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.96)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
