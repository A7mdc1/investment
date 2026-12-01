---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $294.52 ahead of the 2027-01-26 print"
entry_price: 294.52
stop_price: 264.49
stop_logic: "chandelier trail: HH22 $317.20 - 3x ATR $17.57 = $264.49 — exit when decline exceeds ~3 average daily ranges"
target_price: 339.56
target_logic: "T1 $339.56 = entry $294.52 + 1.5x R (R=$30.03); T2 $384.60 = entry + 3x R; structure ceiling = 52w high $330.55"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2598.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($17.57)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
