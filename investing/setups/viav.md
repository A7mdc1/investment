---
ticker: VIAV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $30.39 ahead of the 2027-02-03 print"
entry_price: 30.39
stop_price: 25.84
stop_logic: "chandelier trail: HH22 $34.49 - 3x ATR $2.88 = $25.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 37.23
target_logic: "T1 $37.23 = entry $30.39 + 1.5x R (R=$4.56); T2 $44.06 = entry + 3x R; structure ceiling = 52w high $60.43"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $159.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.88)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
