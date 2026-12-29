---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1383.64 ahead of the 2027-01-27 print"
entry_price: 1383.64
stop_price: 1292.98
stop_logic: "chandelier trail: HH22 $1441.13 - 3x ATR $49.38 = $1292.98 — exit when decline exceeds ~3 average daily ranges"
target_price: 1519.64
target_logic: "T1 $1519.64 = entry $1383.64 + 1.5x R (R=$90.66); T2 $1655.63 = entry + 3x R; structure ceiling = 52w high $1993.72"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2140.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($49.38)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
