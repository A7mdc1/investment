---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $327.37 ahead of the 2027-02-01 print"
entry_price: 327.37
stop_price: 288.45
stop_logic: "chandelier trail: HH22 $379.43 - 3x ATR $30.33 = $288.45 — exit when decline exceeds ~3 average daily ranges"
target_price: 385.75
target_logic: "T1 $385.75 = entry $327.37 + 1.5x R (R=$38.92); T2 $444.12 = entry + 3x R; structure ceiling = 52w high $749.13"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $326.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($30.33)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
