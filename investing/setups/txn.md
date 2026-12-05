---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $282.19 ahead of the 2027-01-26 print"
entry_price: 282.19
stop_price: 264.92
stop_logic: "chandelier trail: HH22 $317.20 - 3x ATR $17.43 = $264.92 — exit when decline exceeds ~3 average daily ranges"
target_price: 308.10
target_logic: "T1 $308.10 = entry $282.19 + 1.5x R (R=$17.27); T2 $334.01 = entry + 3x R; structure ceiling = 52w high $330.82"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2371.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($17.43)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-05 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
