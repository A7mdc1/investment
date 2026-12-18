---
ticker: RDDT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $106.34 ahead of the 2027-02-04 print"
entry_price: 106.34
stop_price: 93.65
stop_logic: "chandelier trail: HH22 $108.80 - 3x ATR $5.05 = $93.65 — exit when decline exceeds ~3 average daily ranges"
target_price: 125.38
target_logic: "T1 $125.38 = entry $106.34 + 1.5x R (R=$12.69); T2 $144.42 = entry + 3x R; structure ceiling = 52w high $263.23"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $371.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.05)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
