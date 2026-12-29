---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $195.05 ahead of the 2027-02-11 print"
entry_price: 195.05
stop_price: 176.14
stop_logic: "chandelier trail: HH22 $208.55 - 3x ATR $10.80 = $176.14 — exit when decline exceeds ~3 average daily ranges"
target_price: 223.41
target_logic: "T1 $223.41 = entry $195.05 + 1.5x R (R=$18.91); T2 $251.78 = entry + 3x R; structure ceiling = 52w high $300.53"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1022.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.80)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
