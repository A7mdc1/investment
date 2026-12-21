---
ticker: PAAS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $33.90 ahead of the 2027-02-17 print"
entry_price: 33.90
stop_price: 32.42
stop_logic: "chandelier trail: HH22 $36.91 - 3x ATR $1.50 = $32.42 — exit when decline exceeds ~3 average daily ranges"
target_price: 36.12
target_logic: "T1 $36.12 = entry $33.90 + 1.5x R (R=$1.48); T2 $38.34 = entry + 3x R; structure ceiling = 52w high $69.04"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $175.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.50)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
