---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $61.71 ahead of the 2027-02-25 print"
entry_price: 61.71
stop_price: 59.20
stop_logic: "chandelier trail: HH22 $63.60 - 3x ATR $1.47 = $59.20 — exit when decline exceeds ~3 average daily ranges"
target_price: 65.48
target_logic: "T1 $65.48 = entry $61.71 + 1.5x R (R=$2.51); T2 $69.25 = entry + 3x R; structure ceiling = 52w high $80.67"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $186.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.47)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
