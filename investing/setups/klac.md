---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $139.84 ahead of the 2027-01-28 print"
entry_price: 139.84
stop_price: 133.44
stop_logic: "chandelier trail: HH22 $156.90 - 3x ATR $7.82 = $133.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 149.43
target_logic: "T1 $149.43 = entry $139.84 + 1.5x R (R=$6.39); T2 $159.02 = entry + 3x R; structure ceiling = 52w high $306.66"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1434.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.82)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
