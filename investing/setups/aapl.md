---
ticker: AAPL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $337.33 ahead of the 2027-01-28 print"
entry_price: 337.33
stop_price: 336.75
stop_logic: "chandelier trail: HH22 $354.70 - 3x ATR $5.99 = $336.75 — exit when decline exceeds ~3 average daily ranges"
target_price: 338.21
target_logic: "T1 $338.21 = entry $337.33 + 1.5x R (R=$0.58); T2 $339.08 = entry + 3x R; structure ceiling = 52w high $360.78"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $13686.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.99)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
