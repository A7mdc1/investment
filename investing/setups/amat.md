---
ticker: AMAT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $300.14 ahead of the 2027-02-11 print"
entry_price: 300.14
stop_price: 292.34
stop_logic: "chandelier trail: HH22 $350.12 - 3x ATR $19.26 = $292.34 — exit when decline exceeds ~3 average daily ranges"
target_price: 311.84
target_logic: "T1 $311.84 = entry $300.14 + 1.5x R (R=$7.80); T2 $323.55 = entry + 3x R; structure ceiling = 52w high $737.44"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2274.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($19.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
