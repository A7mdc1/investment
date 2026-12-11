---
ticker: ANET
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $191.67 ahead of the 2027-02-09 print"
entry_price: 191.67
stop_price: 174.72
stop_logic: "chandelier trail: HH22 $212.15 - 3x ATR $12.48 = $174.72 — exit when decline exceeds ~3 average daily ranges"
target_price: 217.09
target_logic: "T1 $217.09 = entry $191.67 + 1.5x R (R=$16.95); T2 $242.51 = entry + 3x R; structure ceiling = 52w high $217.31"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1413.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($12.48)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
