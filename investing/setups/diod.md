---
ticker: DIOD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $77.87 ahead of the 2027-02-09 print"
entry_price: 77.87
stop_price: 76.27
stop_logic: "chandelier trail: HH22 $94.64 - 3x ATR $6.12 = $76.27 — exit when decline exceeds ~3 average daily ranges"
target_price: 80.27
target_logic: "T1 $80.27 = entry $77.87 + 1.5x R (R=$1.60); T2 $82.68 = entry + 3x R; structure ceiling = 52w high $126.00"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $39.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.12)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
