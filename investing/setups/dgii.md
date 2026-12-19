---
ticker: DGII
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $62.19 ahead of the 2027-02-03 print"
entry_price: 62.19
stop_price: 55.59
stop_logic: "chandelier trail: HH22 $63.95 - 3x ATR $2.79 = $55.59 — exit when decline exceeds ~3 average daily ranges"
target_price: 72.09
target_logic: "T1 $72.09 = entry $62.19 + 1.5x R (R=$6.60); T2 $81.98 = entry + 3x R; structure ceiling = 52w high $86.86"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $23.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.79)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
