---
ticker: BKR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $48.33 ahead of the 2027-01-27 print"
entry_price: 48.33
stop_price: 45.98
stop_logic: "chandelier trail: HH22 $49.92 - 3x ATR $1.31 = $45.98 — exit when decline exceeds ~3 average daily ranges"
target_price: 51.85
target_logic: "T1 $51.85 = entry $48.33 + 1.5x R (R=$2.35); T2 $55.38 = entry + 3x R; structure ceiling = 52w high $69.54"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $345.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.31)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
