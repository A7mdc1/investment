---
ticker: NTNX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $53.09 ahead of the 2027-02-24 print"
entry_price: 53.09
stop_price: 48.37
stop_logic: "chandelier trail: HH22 $53.21 - 3x ATR $1.61 = $48.37 — exit when decline exceeds ~3 average daily ranges"
target_price: 60.17
target_logic: "T1 $60.17 = entry $53.09 + 1.5x R (R=$4.72); T2 $67.24 = entry + 3x R; structure ceiling = 52w high $75.95"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $153.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.61)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
