---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $394.50 ahead of the 2027-02-01 print"
entry_price: 394.50
stop_price: 316.52
stop_logic: "chandelier trail: HH22 $402.00 - 3x ATR $28.49 = $316.52 — exit when decline exceeds ~3 average daily ranges"
target_price: 511.49
target_logic: "T1 $511.49 = entry $394.50 + 1.5x R (R=$77.99); T2 $628.47 = entry + 3x R; structure ceiling = 52w high $748.59"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $322.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($28.49)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
