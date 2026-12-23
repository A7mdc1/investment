---
ticker: NXT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $74.36 ahead of the 2027-01-27 print"
entry_price: 74.36
stop_price: 66.48
stop_logic: "chandelier trail: HH22 $79.63 - 3x ATR $4.38 = $66.48 — exit when decline exceeds ~3 average daily ranges"
target_price: 86.18
target_logic: "T1 $86.18 = entry $74.36 + 1.5x R (R=$7.88); T2 $97.99 = entry + 3x R; structure ceiling = 52w high $163.07"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $169.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.38)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
