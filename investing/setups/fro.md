---
ticker: FRO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $54.59 ahead of the 2027-02-26 print"
entry_price: 54.59
stop_price: 49.56
stop_logic: "chandelier trail: HH22 $55.39 - 3x ATR $1.94 = $49.56 — exit when decline exceeds ~3 average daily ranges"
target_price: 62.13
target_logic: "T1 $62.13 = entry $54.59 + 1.5x R (R=$5.03); T2 $69.67 = entry + 3x R; structure ceiling = 52w high $56.98"
holding_window_days: 21
catalyst: "2027-02-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $122.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.94)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
