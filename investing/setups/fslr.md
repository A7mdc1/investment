---
ticker: FSLR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $146.22 ahead of the 2027-02-23 print"
entry_price: 146.22
stop_price: 138.90
stop_logic: "chandelier trail: HH22 $156.72 - 3x ATR $5.94 = $138.90 — exit when decline exceeds ~3 average daily ranges"
target_price: 157.21
target_logic: "T1 $157.21 = entry $146.22 + 1.5x R (R=$7.32); T2 $168.19 = entry + 3x R; structure ceiling = 52w high $320.67"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $309.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.94)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
