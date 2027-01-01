---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $125.28 ahead of the 2027-02-10 print"
entry_price: 125.28
stop_price: 124.07
stop_logic: "chandelier trail: HH22 $151.85 - 3x ATR $9.26 = $124.07 — exit when decline exceeds ~3 average daily ranges"
target_price: 127.09
target_logic: "T1 $127.09 = entry $125.28 + 1.5x R (R=$1.21); T2 $128.90 = entry + 3x R; structure ceiling = 52w high $319.59"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $252.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
