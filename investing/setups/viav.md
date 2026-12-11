---
ticker: VIAV
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $31.60 ahead of the 2027-02-03 print"
entry_price: 31.60
stop_price: 26.82
stop_logic: "chandelier trail: HH22 $34.49 - 3x ATR $2.56 = $26.82 — exit when decline exceeds ~3 average daily ranges"
target_price: 38.76
target_logic: "T1 $38.76 = entry $31.60 + 1.5x R (R=$4.78); T2 $45.93 = entry + 3x R; structure ceiling = 52w high $60.42"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $145.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.56)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
