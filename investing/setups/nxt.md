---
ticker: NXT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $76.56 ahead of the 2027-01-27 print"
entry_price: 76.56
stop_price: 68.57
stop_logic: "chandelier trail: HH22 $79.63 - 3x ATR $3.69 = $68.57 — exit when decline exceeds ~3 average daily ranges"
target_price: 88.55
target_logic: "T1 $88.55 = entry $76.56 + 1.5x R (R=$7.99); T2 $100.54 = entry + 3x R; structure ceiling = 52w high $163.24"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $145.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.69)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
