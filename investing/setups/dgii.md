---
ticker: DGII
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $59.49 ahead of the 2027-02-03 print"
entry_price: 59.49
stop_price: 56.89
stop_logic: "chandelier trail: HH22 $63.95 - 3x ATR $2.35 = $56.89 — exit when decline exceeds ~3 average daily ranges"
target_price: 63.39
target_logic: "T1 $63.39 = entry $59.49 + 1.5x R (R=$2.60); T2 $67.30 = entry + 3x R; structure ceiling = 52w high $86.85"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $19.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.35)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
