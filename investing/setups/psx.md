---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $248.90 ahead of the 2027-02-03 print"
entry_price: 248.90
stop_price: 241.94
stop_logic: "chandelier trail: HH22 $265.17 - 3x ATR $7.74 = $241.94 — exit when decline exceeds ~3 average daily ranges"
target_price: 259.34
target_logic: "T1 $259.34 = entry $248.90 + 1.5x R (R=$6.96); T2 $269.77 = entry + 3x R; structure ceiling = 52w high $297.73"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $795.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.74)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
