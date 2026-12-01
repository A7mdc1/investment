---
ticker: PENG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $44.41 ahead of the 2027-01-05 print"
entry_price: 44.41
stop_price: 39.02
stop_logic: "chandelier trail: HH22 $55.30 - 3x ATR $5.43 = $39.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 52.50
target_logic: "T1 $52.50 = entry $44.41 + 1.5x R (R=$5.39); T2 $60.59 = entry + 3x R; structure ceiling = 52w high $89.90"
holding_window_days: 21
catalyst: "2027-01-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $104.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.43)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
