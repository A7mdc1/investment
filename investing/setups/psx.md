---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $252.53 ahead of the 2027-02-02 print"
entry_price: 252.53
stop_price: 234.84
stop_logic: "chandelier trail: HH22 $255.91 - 3x ATR $7.02 = $234.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 279.07
target_logic: "T1 $279.07 = entry $252.53 + 1.5x R (R=$17.69); T2 $305.61 = entry + 3x R; structure ceiling = 52w high $297.79"
holding_window_days: 21
catalyst: "2027-02-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $836.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.02)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
