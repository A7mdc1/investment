---
ticker: NUE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $264.27 ahead of the 2027-01-27 print"
entry_price: 264.27
stop_price: 246.65
stop_logic: "chandelier trail: HH22 $274.30 - 3x ATR $9.22 = $246.65 — exit when decline exceeds ~3 average daily ranges"
target_price: 290.70
target_logic: "T1 $290.70 = entry $264.27 + 1.5x R (R=$17.62); T2 $317.12 = entry + 3x R; structure ceiling = 52w high $287.56"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $378.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
