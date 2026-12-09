---
ticker: LLY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1415.25 ahead of the 2027-02-03 print"
entry_price: 1415.25
stop_price: 1361.14
stop_logic: "chandelier trail: HH22 $1475.25 - 3x ATR $38.04 = $1361.14 — exit when decline exceeds ~3 average daily ranges"
target_price: 1496.42
target_logic: "T1 $1496.42 = entry $1415.25 + 1.5x R (R=$54.11); T2 $1577.59 = entry + 3x R; structure ceiling = 52w high $1475.76"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $3972.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($38.04)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
