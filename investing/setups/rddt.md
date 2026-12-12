---
ticker: RDDT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $94.78 ahead of the 2027-02-04 print"
entry_price: 94.78
stop_price: 91.32
stop_logic: "chandelier trail: HH22 $106.38 - 3x ATR $5.02 = $91.32 — exit when decline exceeds ~3 average daily ranges"
target_price: 99.98
target_logic: "T1 $99.98 = entry $94.78 + 1.5x R (R=$3.46); T2 $105.17 = entry + 3x R; structure ceiling = 52w high $263.28"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $375.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.02)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
