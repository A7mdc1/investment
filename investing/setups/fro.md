---
ticker: FRO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $55.12 ahead of the 2027-02-26 print"
entry_price: 55.12
stop_price: 49.32
stop_logic: "chandelier trail: HH22 $55.15 - 3x ATR $1.94 = $49.32 — exit when decline exceeds ~3 average daily ranges"
target_price: 63.82
target_logic: "T1 $63.82 = entry $55.12 + 1.5x R (R=$5.80); T2 $72.53 = entry + 3x R; structure ceiling = 52w high $57.00"
holding_window_days: 21
catalyst: "2027-02-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $122.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.94)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
