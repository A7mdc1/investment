---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $200.73 ahead of the 2027-02-11 print"
entry_price: 200.73
stop_price: 176.27
stop_logic: "chandelier trail: HH22 $211.08 - 3x ATR $11.61 = $176.27 — exit when decline exceeds ~3 average daily ranges"
target_price: 237.42
target_logic: "T1 $237.42 = entry $200.73 + 1.5x R (R=$24.46); T2 $274.12 = entry + 3x R; structure ceiling = 52w high $300.49"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $998.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($11.61)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
