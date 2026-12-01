---
ticker: TRV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $401.18 ahead of the 2027-01-20 print"
entry_price: 401.18
stop_price: 392.75
stop_logic: "chandelier trail: HH22 $418.00 - 3x ATR $8.42 = $392.75 — exit when decline exceeds ~3 average daily ranges"
target_price: 413.81
target_logic: "T1 $413.81 = entry $401.18 + 1.5x R (R=$8.43); T2 $426.45 = entry + 3x R; structure ceiling = 52w high $417.89"
holding_window_days: 21
catalyst: "2027-01-20 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $573.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.42)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check FLAGGED: industry 'Insurance - Property & Casualty' matches 'insurance' — core business fails screen
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
