---
ticker: HST
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $25.06 ahead of the 2027-02-10 print"
entry_price: 25.06
stop_price: 24.60
stop_logic: "chandelier trail: HH22 $26.21 - 3x ATR $0.54 = $24.60 — exit when decline exceeds ~3 average daily ranges"
target_price: 25.75
target_logic: "T1 $25.75 = entry $25.06 + 1.5x R (R=$0.46); T2 $26.44 = entry + 3x R; structure ceiling = 52w high $26.21"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $180.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($0.54)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
