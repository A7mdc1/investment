---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $838.39 ahead of the 2027-02-05 print"
entry_price: 838.39
stop_price: 754.11
stop_logic: "chandelier trail: HH22 $845.95 - 3x ATR $30.61 = $754.11 — exit when decline exceeds ~3 average daily ranges"
target_price: 964.82
target_logic: "T1 $964.82 = entry $838.39 + 1.5x R (R=$84.29); T2 $1091.25 = entry + 3x R; structure ceiling = 52w high $1094.51"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $58.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($30.61)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
