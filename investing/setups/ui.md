---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $748.36 ahead of the 2027-02-05 print"
entry_price: 748.36
stop_price: 653.58
stop_logic: "chandelier trail: HH22 $762.12 - 3x ATR $36.18 = $653.58 — exit when decline exceeds ~3 average daily ranges"
target_price: 890.54
target_logic: "T1 $890.54 = entry $748.36 + 1.5x R (R=$94.78); T2 $1032.71 = entry + 3x R; structure ceiling = 52w high $1095.70"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $53.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($36.18)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
