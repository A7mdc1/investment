---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $259.30 ahead of the 2027-02-03 print"
entry_price: 259.30
stop_price: 229.12
stop_logic: "chandelier trail: HH22 $295.19 - 3x ATR $22.02 = $229.12 — exit when decline exceeds ~3 average daily ranges"
target_price: 304.57
target_logic: "T1 $304.57 = entry $259.30 + 1.5x R (R=$30.18); T2 $349.84 = entry + 3x R; structure ceiling = 52w high $440.24"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1885.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($22.02)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
