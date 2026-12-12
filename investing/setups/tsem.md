---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $128.85 ahead of the 2027-02-10 print"
entry_price: 128.85
stop_price: 127.11
stop_logic: "chandelier trail: HH22 $163.98 - 3x ATR $12.29 = $127.11 — exit when decline exceeds ~3 average daily ranges"
target_price: 131.46
target_logic: "T1 $131.46 = entry $128.85 + 1.5x R (R=$1.74); T2 $134.08 = entry + 3x R; structure ceiling = 52w high $319.73"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $353.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.29)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
