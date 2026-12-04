---
ticker: PENG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $43.90 ahead of the 2027-01-05 print"
entry_price: 43.90
stop_price: 38.91
stop_logic: "chandelier trail: HH22 $53.49 - 3x ATR $4.86 = $38.91 — exit when decline exceeds ~3 average daily ranges"
target_price: 51.38
target_logic: "T1 $51.38 = entry $43.90 + 1.5x R (R=$4.99); T2 $58.86 = entry + 3x R; structure ceiling = 52w high $89.78"
holding_window_days: 21
catalyst: "2027-01-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $89.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.86)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
