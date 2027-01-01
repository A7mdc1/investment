---
ticker: TS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $62.12 ahead of the 2027-02-17 print"
entry_price: 62.12
stop_price: 59.34
stop_logic: "chandelier trail: HH22 $63.00 - 3x ATR $1.22 = $59.34 — exit when decline exceeds ~3 average daily ranges"
target_price: 66.28
target_logic: "T1 $66.28 = entry $62.12 + 1.5x R (R=$2.78); T2 $70.45 = entry + 3x R; structure ceiling = 52w high $63.19"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $51.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
