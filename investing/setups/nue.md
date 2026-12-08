---
ticker: NUE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $262.25 ahead of the 2027-01-25 print"
entry_price: 262.25
stop_price: 247.62
stop_logic: "chandelier trail: HH22 $274.30 - 3x ATR $8.89 = $247.62 — exit when decline exceeds ~3 average daily ranges"
target_price: 284.18
target_logic: "T1 $284.18 = entry $262.25 + 1.5x R (R=$14.62); T2 $306.12 = entry + 3x R; structure ceiling = 52w high $287.55"
holding_window_days: 21
catalyst: "2027-01-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $339.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.89)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
