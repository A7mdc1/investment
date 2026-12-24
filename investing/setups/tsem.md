---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $134.67 ahead of the 2027-02-10 print"
entry_price: 134.67
stop_price: 121.01
stop_logic: "chandelier trail: HH22 $151.85 - 3x ATR $10.28 = $121.01 — exit when decline exceeds ~3 average daily ranges"
target_price: 155.17
target_logic: "T1 $155.17 = entry $134.67 + 1.5x R (R=$13.66); T2 $175.66 = entry + 3x R; structure ceiling = 52w high $319.88"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $280.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.28)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
