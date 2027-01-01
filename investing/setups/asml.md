---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1354.29 ahead of the 2027-01-27 print"
entry_price: 1354.29
stop_price: 1294.27
stop_logic: "chandelier trail: HH22 $1441.13 - 3x ATR $48.95 = $1294.27 — exit when decline exceeds ~3 average daily ranges"
target_price: 1444.32
target_logic: "T1 $1444.32 = entry $1354.29 + 1.5x R (R=$60.02); T2 $1534.34 = entry + 3x R; structure ceiling = 52w high $1994.54"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2031.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($48.95)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
