---
ticker: VLO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $352.69 ahead of the 2027-01-28 print"
entry_price: 352.69
stop_price: 339.47
stop_logic: "chandelier trail: HH22 $379.28 - 3x ATR $13.27 = $339.47 — exit when decline exceeds ~3 average daily ranges"
target_price: 372.51
target_logic: "T1 $372.51 = entry $352.69 + 1.5x R (R=$13.21); T2 $392.33 = entry + 3x R; structure ceiling = 52w high $459.82"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $875.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($13.27)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
