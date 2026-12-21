---
ticker: AAPL
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $339.16 ahead of the 2027-01-28 print"
entry_price: 339.16
stop_price: 337.05
stop_logic: "chandelier trail: HH22 $359.50 - 3x ATR $7.48 = $337.05 — exit when decline exceeds ~3 average daily ranges"
target_price: 342.32
target_logic: "T1 $342.32 = entry $339.16 + 1.5x R (R=$2.11); T2 $345.48 = entry + 3x R; structure ceiling = 52w high $360.81"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $15815.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.48)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
