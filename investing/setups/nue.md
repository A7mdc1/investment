---
ticker: NUE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $273.52 ahead of the 2027-01-27 print"
entry_price: 273.52
stop_price: 259.69
stop_logic: "chandelier trail: HH22 $284.23 - 3x ATR $8.18 = $259.69 — exit when decline exceeds ~3 average daily ranges"
target_price: 294.27
target_logic: "T1 $294.27 = entry $273.52 + 1.5x R (R=$13.83); T2 $315.01 = entry + 3x R; structure ceiling = 52w high $287.61"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $349.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.18)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
