---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $241.56 ahead of the 2027-02-03 print"
entry_price: 241.56
stop_price: 203.43
stop_logic: "chandelier trail: HH22 $276.75 - 3x ATR $24.44 = $203.43 — exit when decline exceeds ~3 average daily ranges"
target_price: 298.75
target_logic: "T1 $298.75 = entry $241.56 + 1.5x R (R=$38.13); T2 $355.94 = entry + 3x R; structure ceiling = 52w high $440.00"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1934.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($24.44)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
