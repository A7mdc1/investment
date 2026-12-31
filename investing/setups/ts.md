---
ticker: TS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $61.97 ahead of the 2027-02-17 print"
entry_price: 61.97
stop_price: 59.35
stop_logic: "chandelier trail: HH22 $63.00 - 3x ATR $1.22 = $59.35 — exit when decline exceeds ~3 average daily ranges"
target_price: 65.88
target_logic: "T1 $65.88 = entry $61.97 + 1.5x R (R=$2.61); T2 $69.80 = entry + 3x R; structure ceiling = 52w high $63.23"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $49.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
