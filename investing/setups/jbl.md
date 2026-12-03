---
ticker: JBL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $261.64 ahead of the 2026-12-16 print"
entry_price: 261.64
stop_price: 235.61
stop_logic: "chandelier trail: HH22 $278.18 - 3x ATR $14.19 = $235.61 — exit when decline exceeds ~3 average daily ranges"
target_price: 300.69
target_logic: "T1 $300.69 = entry $261.64 + 1.5x R (R=$26.03); T2 $339.74 = entry + 3x R; structure ceiling = 52w high $428.92"
holding_window_days: 21
catalyst: "2026-12-16 earnings"
earnings_plan: exit_before   # machine default — change to hold_through_sized_down ONLY deliberately; sizing then uses the 25% gap assumption
liquidity_check: "avg $vol $283.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($14.19)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
