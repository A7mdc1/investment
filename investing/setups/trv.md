---
ticker: TRV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $409.23 ahead of the 2027-01-20 print"
entry_price: 409.23
stop_price: 391.33
stop_logic: "chandelier trail: HH22 $418.00 - 3x ATR $8.89 = $391.33 — exit when decline exceeds ~3 average daily ranges"
target_price: 436.08
target_logic: "T1 $436.08 = entry $409.23 + 1.5x R (R=$17.90); T2 $462.93 = entry + 3x R; structure ceiling = 52w high $418.01"
holding_window_days: 21
catalyst: "2027-01-20 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $562.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.89)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check FLAGGED: industry 'Insurance - Property & Casualty' matches 'insurance' — core business fails screen
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
