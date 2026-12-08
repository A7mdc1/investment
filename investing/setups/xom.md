---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $162.98 ahead of the 2027-01-29 print"
entry_price: 162.98
stop_price: 160.85
stop_logic: "chandelier trail: HH22 $170.63 - 3x ATR $3.26 = $160.85 — exit when decline exceeds ~3 average daily ranges"
target_price: 166.17
target_logic: "T1 $166.17 = entry $162.98 + 1.5x R (R=$2.13); T2 $169.36 = entry + 3x R; structure ceiling = 52w high $187.33"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2146.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
