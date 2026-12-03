---
ticker: PENG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $47.08 ahead of the 2027-01-05 print"
entry_price: 47.08
stop_price: 39.95
stop_logic: "chandelier trail: HH22 $54.91 - 3x ATR $4.99 = $39.95 — exit when decline exceeds ~3 average daily ranges"
target_price: 57.78
target_logic: "T1 $57.78 = entry $47.08 + 1.5x R (R=$7.13); T2 $68.48 = entry + 3x R; structure ceiling = 52w high $89.85"
holding_window_days: 21
catalyst: "2027-01-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $97.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.99)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
