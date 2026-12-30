---
ticker: NTNX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $52.31 ahead of the 2027-02-24 print"
entry_price: 52.31
stop_price: 47.68
stop_logic: "chandelier trail: HH22 $52.68 - 3x ATR $1.67 = $47.68 — exit when decline exceeds ~3 average daily ranges"
target_price: 59.27
target_logic: "T1 $59.27 = entry $52.31 + 1.5x R (R=$4.64); T2 $66.23 = entry + 3x R; structure ceiling = 52w high $75.93"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $147.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.67)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
