---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $244.30 ahead of the 2027-02-03 print"
entry_price: 244.30
stop_price: 197.12
stop_logic: "chandelier trail: HH22 $276.75 - 3x ATR $26.54 = $197.12 — exit when decline exceeds ~3 average daily ranges"
target_price: 315.07
target_logic: "T1 $315.07 = entry $244.30 + 1.5x R (R=$47.18); T2 $385.84 = entry + 3x R; structure ceiling = 52w high $440.18"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2247.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($26.54)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-06 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
