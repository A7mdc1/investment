---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $374.39 ahead of the 2027-02-01 print"
entry_price: 374.39
stop_price: 317.02
stop_logic: "chandelier trail: HH22 $402.41 - 3x ATR $28.46 = $317.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 460.44
target_logic: "T1 $460.44 = entry $374.39 + 1.5x R (R=$57.37); T2 $546.49 = entry + 3x R; structure ceiling = 52w high $748.78"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $330.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($28.46)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
