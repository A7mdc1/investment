---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $252.81 ahead of the 2027-02-02 print"
entry_price: 252.81
stop_price: 236.43
stop_logic: "chandelier trail: HH22 $256.84 - 3x ATR $6.80 = $236.43 — exit when decline exceeds ~3 average daily ranges"
target_price: 277.39
target_logic: "T1 $277.39 = entry $252.81 + 1.5x R (R=$16.38); T2 $301.96 = entry + 3x R; structure ceiling = 52w high $297.77"
holding_window_days: 21
catalyst: "2027-02-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $814.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.80)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
