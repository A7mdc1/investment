---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $137.58 ahead of the 2027-01-28 print"
entry_price: 137.58
stop_price: 134.11
stop_logic: "chandelier trail: HH22 $156.90 - 3x ATR $7.60 = $134.11 — exit when decline exceeds ~3 average daily ranges"
target_price: 142.78
target_logic: "T1 $142.78 = entry $137.58 + 1.5x R (R=$3.47); T2 $147.98 = entry + 3x R; structure ceiling = 52w high $306.41"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1384.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.60)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
