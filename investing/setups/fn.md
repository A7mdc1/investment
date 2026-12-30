---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $335.76 ahead of the 2027-02-01 print"
entry_price: 335.76
stop_price: 333.14
stop_logic: "chandelier trail: HH22 $402.41 - 3x ATR $23.09 = $333.14 — exit when decline exceeds ~3 average daily ranges"
target_price: 339.69
target_logic: "T1 $339.69 = entry $335.76 + 1.5x R (R=$2.62); T2 $343.62 = entry + 3x R; structure ceiling = 52w high $749.46"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $231.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($23.09)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
