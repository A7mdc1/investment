---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $187.42 ahead of the 2027-02-01 print"
entry_price: 187.42
stop_price: 156.87
stop_logic: "chandelier trail: HH22 $189.50 - 3x ATR $10.88 = $156.87 — exit when decline exceeds ~3 average daily ranges"
target_price: 233.25
target_logic: "T1 $233.25 = entry $187.42 + 1.5x R (R=$30.55); T2 $279.07 = entry + 3x R; structure ceiling = 52w high $288.78"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $128.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.88)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
