---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $280.69 ahead of the 2027-01-26 print"
entry_price: 280.69
stop_price: 269.62
stop_logic: "chandelier trail: HH22 $316.97 - 3x ATR $15.78 = $269.62 — exit when decline exceeds ~3 average daily ranges"
target_price: 297.30
target_logic: "T1 $297.30 = entry $280.69 + 1.5x R (R=$11.07); T2 $313.91 = entry + 3x R; structure ceiling = 52w high $330.62"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2167.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($15.78)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
