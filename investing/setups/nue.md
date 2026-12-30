---
ticker: NUE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $279.56 ahead of the 2027-01-27 print"
entry_price: 279.56
stop_price: 260.45
stop_logic: "chandelier trail: HH22 $284.23 - 3x ATR $7.93 = $260.45 — exit when decline exceeds ~3 average daily ranges"
target_price: 308.22
target_logic: "T1 $308.22 = entry $279.56 + 1.5x R (R=$19.11); T2 $336.88 = entry + 3x R; structure ceiling = 52w high $287.61"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $355.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.93)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
