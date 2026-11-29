---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $140.86 ahead of the 2027-01-28 print"
entry_price: 140.86
stop_price: 136.93
stop_logic: "chandelier trail: HH22 $171.05 - 3x ATR $11.37 = $136.93 — exit when decline exceeds ~3 average daily ranges"
target_price: 146.75
target_logic: "T1 $146.75 = entry $140.86 + 1.5x R (R=$3.93); T2 $152.64 = entry + 3x R; structure ceiling = 52w high $306.88"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2218.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($11.37)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
