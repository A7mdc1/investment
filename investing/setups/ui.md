---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $843.99 ahead of the 2027-02-05 print"
entry_price: 843.99
stop_price: 762.49
stop_logic: "chandelier trail: HH22 $849.00 - 3x ATR $28.84 = $762.49 — exit when decline exceeds ~3 average daily ranges"
target_price: 966.23
target_logic: "T1 $966.23 = entry $843.99 + 1.5x R (R=$81.50); T2 $1088.48 = entry + 3x R; structure ceiling = 52w high $1094.67"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $57.7M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($28.84)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-29 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
