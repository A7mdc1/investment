---
ticker: PENG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $43.34 ahead of the 2027-01-05 print"
entry_price: 43.34
stop_price: 36.54
stop_logic: "chandelier trail: HH22 $47.65 - 3x ATR $3.70 = $36.54 — exit when decline exceeds ~3 average daily ranges"
target_price: 53.55
target_logic: "T1 $53.55 = entry $43.34 + 1.5x R (R=$6.81); T2 $63.76 = entry + 3x R; structure ceiling = 52w high $89.93"
holding_window_days: 21
catalyst: "2027-01-05 earnings"
earnings_plan: exit_before   # machine default — change to hold_through_sized_down ONLY deliberately; sizing then uses the 25% gap assumption
liquidity_check: "avg $vol $82.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.70)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
