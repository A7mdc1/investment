---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $307.67 ahead of the 2027-02-01 print"
entry_price: 307.67
stop_price: 281.49
stop_logic: "chandelier trail: HH22 $379.43 - 3x ATR $32.65 = $281.49 — exit when decline exceeds ~3 average daily ranges"
target_price: 346.93
target_logic: "T1 $346.93 = entry $307.67 + 1.5x R (R=$26.18); T2 $386.20 = entry + 3x R; structure ceiling = 52w high $748.59"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $349.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($32.65)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
