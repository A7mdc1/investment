---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $311.01 ahead of the 2027-02-01 print"
entry_price: 311.01
stop_price: 287.64
stop_logic: "chandelier trail: HH22 $379.43 - 3x ATR $30.60 = $287.64 — exit when decline exceeds ~3 average daily ranges"
target_price: 346.07
target_logic: "T1 $346.07 = entry $311.01 + 1.5x R (R=$23.37); T2 $381.13 = entry + 3x R; structure ceiling = 52w high $749.43"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $340.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($30.60)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
