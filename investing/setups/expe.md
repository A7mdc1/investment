---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $234.95 ahead of the 2027-02-11 print"
entry_price: 234.95
stop_price: 234.58
stop_logic: "chandelier trail: HH22 $264.95 - 3x ATR $10.12 = $234.58 — exit when decline exceeds ~3 average daily ranges"
target_price: 235.50
target_logic: "T1 $235.50 = entry $234.95 + 1.5x R (R=$0.37); T2 $236.05 = entry + 3x R; structure ceiling = 52w high $341.00"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $346.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.12)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
