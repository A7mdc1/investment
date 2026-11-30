---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $287.74 ahead of the 2027-01-26 print"
entry_price: 287.74
stop_price: 265.23
stop_logic: "chandelier trail: HH22 $317.20 - 3x ATR $17.32 = $265.23 — exit when decline exceeds ~3 average daily ranges"
target_price: 321.50
target_logic: "T1 $321.50 = entry $287.74 + 1.5x R (R=$22.51); T2 $355.26 = entry + 3x R; structure ceiling = 52w high $330.74"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2620.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($17.32)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
