---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $842.15 ahead of the 2027-02-05 print"
entry_price: 842.15
stop_price: 754.33
stop_logic: "chandelier trail: HH22 $846.48 - 3x ATR $30.72 = $754.33 — exit when decline exceeds ~3 average daily ranges"
target_price: 973.88
target_logic: "T1 $973.88 = entry $842.15 + 1.5x R (R=$87.82); T2 $1105.61 = entry + 3x R; structure ceiling = 52w high $1095.12"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $58.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($30.72)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
