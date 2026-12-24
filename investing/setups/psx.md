---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $253.90 ahead of the 2027-02-02 print"
entry_price: 253.90
stop_price: 236.42
stop_logic: "chandelier trail: HH22 $256.83 - 3x ATR $6.80 = $236.42 — exit when decline exceeds ~3 average daily ranges"
target_price: 280.11
target_logic: "T1 $280.11 = entry $253.90 + 1.5x R (R=$17.48); T2 $306.33 = entry + 3x R; structure ceiling = 52w high $298.00"
holding_window_days: 21
catalyst: "2027-02-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $809.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.80)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
