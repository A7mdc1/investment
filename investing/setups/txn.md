---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $275.85 ahead of the 2027-01-26 print"
entry_price: 275.85
stop_price: 270.85
stop_logic: "chandelier trail: HH22 $316.97 - 3x ATR $15.37 = $270.85 — exit when decline exceeds ~3 average daily ranges"
target_price: 283.35
target_logic: "T1 $283.35 = entry $275.85 + 1.5x R (R=$5.00); T2 $290.86 = entry + 3x R; structure ceiling = 52w high $330.76"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2207.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($15.37)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
