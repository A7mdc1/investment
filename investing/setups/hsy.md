---
ticker: HSY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $170.83 ahead of the 2027-02-04 print"
entry_price: 170.83
stop_price: 168.11
stop_logic: "chandelier trail: HH22 $184.50 - 3x ATR $5.46 = $168.11 — exit when decline exceeds ~3 average daily ranges"
target_price: 174.90
target_logic: "T1 $174.90 = entry $170.83 + 1.5x R (R=$2.72); T2 $178.98 = entry + 3x R; structure ceiling = 52w high $233.69"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $371.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.46)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
