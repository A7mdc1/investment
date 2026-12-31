---
ticker: STLD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $221.82 ahead of the 2027-01-27 print"
entry_price: 221.82
stop_price: 211.86
stop_logic: "chandelier trail: HH22 $233.54 - 3x ATR $7.23 = $211.86 — exit when decline exceeds ~3 average daily ranges"
target_price: 236.76
target_logic: "T1 $236.76 = entry $221.82 + 1.5x R (R=$9.96); T2 $251.71 = entry + 3x R; structure ceiling = 52w high $287.33"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $211.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.23)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
