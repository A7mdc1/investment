---
ticker: PAAS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $34.02 ahead of the 2027-02-17 print"
entry_price: 34.02
stop_price: 32.99
stop_logic: "chandelier trail: HH22 $36.91 - 3x ATR $1.31 = $32.99 — exit when decline exceeds ~3 average daily ranges"
target_price: 35.56
target_logic: "T1 $35.56 = entry $34.02 + 1.5x R (R=$1.03); T2 $37.10 = entry + 3x R; structure ceiling = 52w high $69.00"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $160.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.31)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
