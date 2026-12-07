---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $249.85 ahead of the 2027-02-03 print"
entry_price: 249.85
stop_price: 240.39
stop_logic: "chandelier trail: HH22 $265.17 - 3x ATR $8.26 = $240.39 — exit when decline exceeds ~3 average daily ranges"
target_price: 264.05
target_logic: "T1 $264.05 = entry $249.85 + 1.5x R (R=$9.46); T2 $278.24 = entry + 3x R; structure ceiling = 52w high $297.79"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $800.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
