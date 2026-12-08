---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $150.15 ahead of the 2027-02-01 print"
entry_price: 150.15
stop_price: 135.89
stop_logic: "chandelier trail: HH22 $173.26 - 3x ATR $12.46 = $135.89 — exit when decline exceeds ~3 average daily ranges"
target_price: 171.54
target_logic: "T1 $171.54 = entry $150.15 + 1.5x R (R=$14.26); T2 $192.93 = entry + 3x R; structure ceiling = 52w high $288.75"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $154.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.46)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
