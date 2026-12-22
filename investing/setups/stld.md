---
ticker: STLD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $216.56 ahead of the 2027-01-27 print"
entry_price: 216.56
stop_price: 207.92
stop_logic: "chandelier trail: HH22 $233.54 - 3x ATR $8.54 = $207.92 — exit when decline exceeds ~3 average daily ranges"
target_price: 229.52
target_logic: "T1 $229.52 = entry $216.56 + 1.5x R (R=$8.64); T2 $242.49 = entry + 3x R; structure ceiling = 52w high $287.21"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $242.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.54)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
