---
ticker: AAPL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $353.41 ahead of the 2027-01-28 print"
entry_price: 353.41
stop_price: 333.06
stop_logic: "chandelier trail: HH22 $360.83 - 3x ATR $9.26 = $333.06 — exit when decline exceeds ~3 average daily ranges"
target_price: 383.93
target_logic: "T1 $383.93 = entry $353.41 + 1.5x R (R=$20.35); T2 $414.45 = entry + 3x R; structure ceiling = 52w high $360.99"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $16658.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
