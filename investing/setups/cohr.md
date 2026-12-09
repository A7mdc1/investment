---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $237.26 ahead of the 2027-02-03 print"
entry_price: 237.26
stop_price: 200.42
stop_logic: "chandelier trail: HH22 $276.75 - 3x ATR $25.44 = $200.42 — exit when decline exceeds ~3 average daily ranges"
target_price: 292.54
target_logic: "T1 $292.54 = entry $237.26 + 1.5x R (R=$36.85); T2 $347.81 = entry + 3x R; structure ceiling = 52w high $440.19"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1985.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($25.44)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
