---
ticker: BKR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $47.83 ahead of the 2027-01-27 print"
entry_price: 47.83
stop_price: 45.84
stop_logic: "chandelier trail: HH22 $49.92 - 3x ATR $1.36 = $45.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 50.81
target_logic: "T1 $50.81 = entry $47.83 + 1.5x R (R=$1.99); T2 $53.80 = entry + 3x R; structure ceiling = 52w high $69.62"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $362.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.36)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
