---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $173.69 ahead of the 2027-02-01 print"
entry_price: 173.69
stop_price: 157.66
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $10.63 = $157.66 — exit when decline exceeds ~3 average daily ranges"
target_price: 197.75
target_logic: "T1 $197.75 = entry $173.69 + 1.5x R (R=$16.04); T2 $221.80 = entry + 3x R; structure ceiling = 52w high $288.53"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $126.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.63)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
