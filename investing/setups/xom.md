---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $161.10 ahead of the 2027-01-29 print"
entry_price: 161.10
stop_price: 156.59
stop_logic: "chandelier trail: HH22 $166.03 - 3x ATR $3.15 = $156.59 — exit when decline exceeds ~3 average daily ranges"
target_price: 167.87
target_logic: "T1 $167.87 = entry $161.10 + 1.5x R (R=$4.51); T2 $174.63 = entry + 3x R; structure ceiling = 52w high $187.33"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2159.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.15)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
