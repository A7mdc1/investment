---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $239.25 ahead of the 2027-02-03 print"
entry_price: 239.25
stop_price: 237.47
stop_logic: "chandelier trail: HH22 $295.19 - 3x ATR $19.24 = $237.47 — exit when decline exceeds ~3 average daily ranges"
target_price: 241.92
target_logic: "T1 $241.92 = entry $239.25 + 1.5x R (R=$1.78); T2 $244.60 = entry + 3x R; structure ceiling = 52w high $439.80"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1585.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($19.24)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
