---
ticker: STLD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $227.39 ahead of the 2027-01-27 print"
entry_price: 227.39
stop_price: 212.05
stop_logic: "chandelier trail: HH22 $233.54 - 3x ATR $7.16 = $212.05 — exit when decline exceeds ~3 average daily ranges"
target_price: 250.40
target_logic: "T1 $250.40 = entry $227.39 + 1.5x R (R=$15.34); T2 $273.40 = entry + 3x R; structure ceiling = 52w high $287.47"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $219.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.16)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
