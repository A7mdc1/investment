---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $183.92 ahead of the 2027-02-01 print"
entry_price: 183.92
stop_price: 156.90
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $10.88 = $156.90 — exit when decline exceeds ~3 average daily ranges"
target_price: 224.44
target_logic: "T1 $224.44 = entry $183.92 + 1.5x R (R=$27.02); T2 $264.97 = entry + 3x R; structure ceiling = 52w high $288.73"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $137.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.88)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
