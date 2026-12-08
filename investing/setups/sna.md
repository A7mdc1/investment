---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $355.98 ahead of the 2027-02-04 print"
entry_price: 355.98
stop_price: 352.54
stop_logic: "chandelier trail: HH22 $375.13 - 3x ATR $7.53 = $352.54 — exit when decline exceeds ~3 average daily ranges"
target_price: 361.14
target_logic: "T1 $361.14 = entry $355.98 + 1.5x R (R=$3.44); T2 $366.31 = entry + 3x R; structure ceiling = 52w high $417.33"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $140.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.53)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
