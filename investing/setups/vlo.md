---
ticker: VLO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $357.36 ahead of the 2027-01-28 print"
entry_price: 357.36
stop_price: 325.22
stop_logic: "chandelier trail: HH22 $361.61 - 3x ATR $12.13 = $325.22 — exit when decline exceeds ~3 average daily ranges"
target_price: 405.57
target_logic: "T1 $405.57 = entry $357.36 + 1.5x R (R=$32.14); T2 $453.78 = entry + 3x R; structure ceiling = 52w high $459.92"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $952.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.13)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
