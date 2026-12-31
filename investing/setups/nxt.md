---
ticker: NXT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $74.42 ahead of the 2027-01-27 print"
entry_price: 74.42
stop_price: 69.64
stop_logic: "chandelier trail: HH22 $79.63 - 3x ATR $3.33 = $69.64 — exit when decline exceeds ~3 average daily ranges"
target_price: 81.58
target_logic: "T1 $81.58 = entry $74.42 + 1.5x R (R=$4.77); T2 $88.74 = entry + 3x R; structure ceiling = 52w high $163.19"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $143.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.33)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
