---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $729.36 ahead of the 2027-02-05 print"
entry_price: 729.36
stop_price: 660.04
stop_logic: "chandelier trail: HH22 $762.12 - 3x ATR $34.03 = $660.04 — exit when decline exceeds ~3 average daily ranges"
target_price: 833.34
target_logic: "T1 $833.34 = entry $729.36 + 1.5x R (R=$69.32); T2 $937.32 = entry + 3x R; structure ceiling = 52w high $1095.14"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $57.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($34.03)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
