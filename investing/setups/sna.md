---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $346.76 ahead of the 2027-02-04 print"
entry_price: 346.76
stop_price: 344.85
stop_logic: "chandelier trail: HH22 $366.86 - 3x ATR $7.34 = $344.85 — exit when decline exceeds ~3 average daily ranges"
target_price: 349.63
target_logic: "T1 $349.63 = entry $346.76 + 1.5x R (R=$1.91); T2 $352.49 = entry + 3x R; structure ceiling = 52w high $417.28"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $140.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.34)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
