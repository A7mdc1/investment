---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $147.28 ahead of the 2027-01-28 print"
entry_price: 147.28
stop_price: 130.32
stop_logic: "chandelier trail: HH22 $164.08 - 3x ATR $11.25 = $130.32 — exit when decline exceeds ~3 average daily ranges"
target_price: 172.71
target_logic: "T1 $172.71 = entry $147.28 + 1.5x R (R=$16.96); T2 $198.15 = entry + 3x R; structure ceiling = 52w high $306.83"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1877.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($11.25)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
