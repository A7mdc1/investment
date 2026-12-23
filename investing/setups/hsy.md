---
ticker: HSY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $171.03 ahead of the 2027-02-04 print"
entry_price: 171.03
stop_price: 168.58
stop_logic: "chandelier trail: HH22 $184.50 - 3x ATR $5.31 = $168.58 — exit when decline exceeds ~3 average daily ranges"
target_price: 174.72
target_logic: "T1 $174.72 = entry $171.03 + 1.5x R (R=$2.46); T2 $178.41 = entry + 3x R; structure ceiling = 52w high $233.97"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $358.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.31)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
