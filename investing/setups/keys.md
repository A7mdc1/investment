---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $307.63 ahead of the 2027-02-23 print"
entry_price: 307.63
stop_price: 298.86
stop_logic: "chandelier trail: HH22 $335.37 - 3x ATR $12.17 = $298.86 — exit when decline exceeds ~3 average daily ranges"
target_price: 320.79
target_logic: "T1 $320.79 = entry $307.63 + 1.5x R (R=$8.77); T2 $333.95 = entry + 3x R; structure ceiling = 52w high $389.90"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $444.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.17)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
