---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $161.62 ahead of the 2027-01-29 print"
entry_price: 161.62
stop_price: 160.95
stop_logic: "chandelier trail: HH22 $170.63 - 3x ATR $3.23 = $160.95 — exit when decline exceeds ~3 average daily ranges"
target_price: 162.63
target_logic: "T1 $162.63 = entry $161.62 + 1.5x R (R=$0.67); T2 $163.63 = entry + 3x R; structure ceiling = 52w high $187.27"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2123.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.23)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
