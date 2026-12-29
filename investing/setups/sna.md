---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $352.87 ahead of the 2027-02-04 print"
entry_price: 352.87
stop_price: 347.93
stop_logic: "chandelier trail: HH22 $366.86 - 3x ATR $6.31 = $347.93 — exit when decline exceeds ~3 average daily ranges"
target_price: 360.29
target_logic: "T1 $360.29 = entry $352.87 + 1.5x R (R=$4.94); T2 $367.70 = entry + 3x R; structure ceiling = 52w high $417.10"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $133.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.31)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
