---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $175.68 ahead of the 2027-02-01 print"
entry_price: 175.68
stop_price: 157.75
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $10.60 = $157.75 — exit when decline exceeds ~3 average daily ranges"
target_price: 202.57
target_logic: "T1 $202.57 = entry $175.68 + 1.5x R (R=$17.93); T2 $229.47 = entry + 3x R; structure ceiling = 52w high $288.47"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $126.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.60)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
