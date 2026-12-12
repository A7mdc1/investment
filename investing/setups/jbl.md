---
ticker: JBL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $233.01 ahead of the 2026-12-16 print"
entry_price: 233.01
stop_price: 229.19
stop_logic: "chandelier trail: HH22 $266.88 - 3x ATR $12.56 = $229.19 — exit when decline exceeds ~3 average daily ranges"
target_price: 238.74
target_logic: "T1 $238.74 = entry $233.01 + 1.5x R (R=$3.82); T2 $244.47 = entry + 3x R; structure ceiling = 52w high $428.33"
holding_window_days: 21
catalyst: "2026-12-16 earnings"
earnings_plan: exit_before   # machine default — change to hold_through_sized_down ONLY deliberately; sizing then uses the 25% gap assumption
liquidity_check: "avg $vol $264.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.56)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
