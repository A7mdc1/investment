---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $124.79 ahead of the 2027-02-10 print"
entry_price: 124.79
stop_price: 124.20
stop_logic: "chandelier trail: HH22 $151.85 - 3x ATR $9.22 = $124.20 — exit when decline exceeds ~3 average daily ranges"
target_price: 125.67
target_logic: "T1 $125.67 = entry $124.79 + 1.5x R (R=$0.59); T2 $126.55 = entry + 3x R; structure ceiling = 52w high $319.97"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $247.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
