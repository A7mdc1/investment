---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $352.76 ahead of the 2027-02-04 print"
entry_price: 352.76
stop_price: 346.77
stop_logic: "chandelier trail: HH22 $366.86 - 3x ATR $6.70 = $346.77 — exit when decline exceeds ~3 average daily ranges"
target_price: 361.74
target_logic: "T1 $361.74 = entry $352.76 + 1.5x R (R=$5.99); T2 $370.72 = entry + 3x R; structure ceiling = 52w high $416.97"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $140.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.70)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
