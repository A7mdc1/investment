---
ticker: STLD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $232.91 ahead of the 2027-01-25 print"
entry_price: 232.91
stop_price: 228.30
stop_logic: "chandelier trail: HH22 $258.00 - 3x ATR $9.90 = $228.30 — exit when decline exceeds ~3 average daily ranges"
target_price: 239.83
target_logic: "T1 $239.83 = entry $232.91 + 1.5x R (R=$4.61); T2 $246.75 = entry + 3x R; structure ceiling = 52w high $287.54"
holding_window_days: 21
catalyst: "2027-01-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $208.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.90)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-06 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
