---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $283.62 ahead of the 2027-01-26 print"
entry_price: 283.62
stop_price: 267.58
stop_logic: "chandelier trail: HH22 $300.34 - 3x ATR $10.92 = $267.58 — exit when decline exceeds ~3 average daily ranges"
target_price: 307.68
target_logic: "T1 $307.68 = entry $283.62 + 1.5x R (R=$16.04); T2 $331.74 = entry + 3x R; structure ceiling = 52w high $330.56"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1893.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.92)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
