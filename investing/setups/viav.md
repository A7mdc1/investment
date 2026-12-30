---
ticker: VIAV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $32.27 ahead of the 2027-02-03 print"
entry_price: 32.27
stop_price: 31.78
stop_logic: "chandelier trail: HH22 $37.66 - 3x ATR $1.96 = $31.78 — exit when decline exceeds ~3 average daily ranges"
target_price: 33.00
target_logic: "T1 $33.00 = entry $32.27 + 1.5x R (R=$0.49); T2 $33.73 = entry + 3x R; structure ceiling = 52w high $60.43"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $122.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.96)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
