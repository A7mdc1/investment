---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $841.02 ahead of the 2027-02-05 print"
entry_price: 841.02
stop_price: 771.78
stop_logic: "chandelier trail: HH22 $856.93 - 3x ATR $28.38 = $771.78 — exit when decline exceeds ~3 average daily ranges"
target_price: 944.88
target_logic: "T1 $944.88 = entry $841.02 + 1.5x R (R=$69.24); T2 $1048.73 = entry + 3x R; structure ceiling = 52w high $1095.08"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $56.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($28.38)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
