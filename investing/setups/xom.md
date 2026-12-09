---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $163.83 ahead of the 2027-01-29 print"
entry_price: 163.83
stop_price: 161.02
stop_logic: "chandelier trail: HH22 $170.63 - 3x ATR $3.21 = $161.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 168.05
target_logic: "T1 $168.05 = entry $163.83 + 1.5x R (R=$2.81); T2 $172.27 = entry + 3x R; structure ceiling = 52w high $187.23"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2139.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.21)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
