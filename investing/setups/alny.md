---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $170.08 ahead of the 2027-02-11 print"
entry_price: 170.08
stop_price: 166.37
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $5.89 = $166.37 — exit when decline exceeds ~3 average daily ranges"
target_price: 175.64
target_logic: "T1 $175.64 = entry $170.08 + 1.5x R (R=$3.71); T2 $181.20 = entry + 3x R; structure ceiling = 52w high $427.34"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $483.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.89)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
