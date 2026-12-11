---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $255.04 ahead of the 2027-02-03 print"
entry_price: 255.04
stop_price: 202.66
stop_logic: "chandelier trail: HH22 $276.75 - 3x ATR $24.70 = $202.66 — exit when decline exceeds ~3 average daily ranges"
target_price: 333.61
target_logic: "T1 $333.61 = entry $255.04 + 1.5x R (R=$52.38); T2 $412.17 = entry + 3x R; structure ceiling = 52w high $439.72"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1924.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($24.70)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
