---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $282.31 ahead of the 2027-01-26 print"
entry_price: 282.31
stop_price: 267.80
stop_logic: "chandelier trail: HH22 $300.34 - 3x ATR $10.85 = $267.80 — exit when decline exceeds ~3 average daily ranges"
target_price: 304.08
target_logic: "T1 $304.08 = entry $282.31 + 1.5x R (R=$14.51); T2 $325.85 = entry + 3x R; structure ceiling = 52w high $330.57"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1851.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.85)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
