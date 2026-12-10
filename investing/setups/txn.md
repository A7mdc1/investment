---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $271.65 ahead of the 2027-01-26 print"
entry_price: 271.65
stop_price: 270.46
stop_logic: "chandelier trail: HH22 $316.97 - 3x ATR $15.50 = $270.46 — exit when decline exceeds ~3 average daily ranges"
target_price: 273.44
target_logic: "T1 $273.44 = entry $271.65 + 1.5x R (R=$1.19); T2 $275.23 = entry + 3x R; structure ceiling = 52w high $330.88"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2139.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($15.50)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
