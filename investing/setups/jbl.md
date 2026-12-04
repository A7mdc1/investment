---
ticker: JBL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $248.22 ahead of the 2026-12-16 print"
entry_price: 248.22
stop_price: 227.92
stop_logic: "chandelier trail: HH22 $270.88 - 3x ATR $14.32 = $227.92 — exit when decline exceeds ~3 average daily ranges"
target_price: 278.68
target_logic: "T1 $278.68 = entry $248.22 + 1.5x R (R=$20.30); T2 $309.13 = entry + 3x R; structure ceiling = 52w high $428.71"
holding_window_days: 21
catalyst: "2026-12-16 earnings"
earnings_plan: exit_before   # machine default — change to hold_through_sized_down ONLY deliberately; sizing then uses the 25% gap assumption
liquidity_check: "avg $vol $261.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($14.32)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
