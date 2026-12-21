---
ticker: BKR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $47.91 ahead of the 2027-01-25 print"
entry_price: 47.91
stop_price: 45.21
stop_logic: "chandelier trail: HH22 $49.92 - 3x ATR $1.57 = $45.21 — exit when decline exceeds ~3 average daily ranges"
target_price: 51.96
target_logic: "T1 $51.96 = entry $47.91 + 1.5x R (R=$2.70); T2 $56.01 = entry + 3x R; structure ceiling = 52w high $69.64"
holding_window_days: 21
catalyst: "2027-01-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $372.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.57)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
