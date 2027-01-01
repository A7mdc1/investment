---
ticker: FSLR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $147.05 ahead of the 2027-02-23 print"
entry_price: 147.05
stop_price: 139.12
stop_logic: "chandelier trail: HH22 $156.72 - 3x ATR $5.87 = $139.12 — exit when decline exceeds ~3 average daily ranges"
target_price: 158.94
target_logic: "T1 $158.94 = entry $147.05 + 1.5x R (R=$7.93); T2 $170.83 = entry + 3x R; structure ceiling = 52w high $321.07"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $309.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.87)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
