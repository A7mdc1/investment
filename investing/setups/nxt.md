---
ticker: NXT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $76.19 ahead of the 2027-01-27 print"
entry_price: 76.19
stop_price: 68.14
stop_logic: "chandelier trail: HH22 $81.68 - 3x ATR $4.51 = $68.14 — exit when decline exceeds ~3 average daily ranges"
target_price: 88.26
target_logic: "T1 $88.26 = entry $76.19 + 1.5x R (R=$8.05); T2 $100.34 = entry + 3x R; structure ceiling = 52w high $163.15"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $189.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.51)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-19 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
