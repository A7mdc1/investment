---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $163.73 ahead of the 2027-01-29 print"
entry_price: 163.73
stop_price: 157.10
stop_logic: "chandelier trail: HH22 $166.03 - 3x ATR $2.98 = $157.10 — exit when decline exceeds ~3 average daily ranges"
target_price: 173.68
target_logic: "T1 $173.68 = entry $163.73 + 1.5x R (R=$6.63); T2 $183.63 = entry + 3x R; structure ceiling = 52w high $187.33"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2160.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.98)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
