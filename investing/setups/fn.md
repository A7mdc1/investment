---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $344.57 ahead of the 2027-02-01 print"
entry_price: 344.57
stop_price: 329.99
stop_logic: "chandelier trail: HH22 $402.41 - 3x ATR $24.14 = $329.99 — exit when decline exceeds ~3 average daily ranges"
target_price: 366.44
target_logic: "T1 $366.44 = entry $344.57 + 1.5x R (R=$14.58); T2 $388.31 = entry + 3x R; structure ceiling = 52w high $749.07"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $300.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($24.14)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
