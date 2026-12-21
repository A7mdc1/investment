---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1390.42 ahead of the 2027-01-27 print"
entry_price: 1390.42
stop_price: 1257.33
stop_logic: "chandelier trail: HH22 $1443.72 - 3x ATR $62.13 = $1257.33 — exit when decline exceeds ~3 average daily ranges"
target_price: 1590.05
target_logic: "T1 $1590.05 = entry $1390.42 + 1.5x R (R=$133.09); T2 $1789.68 = entry + 3x R; structure ceiling = 52w high $1994.86"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2315.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($62.13)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
