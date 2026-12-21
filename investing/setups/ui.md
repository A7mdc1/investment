---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $805.33 ahead of the 2027-02-05 print"
entry_price: 805.33
stop_price: 711.16
stop_logic: "chandelier trail: HH22 $817.66 - 3x ATR $35.50 = $711.16 — exit when decline exceeds ~3 average daily ranges"
target_price: 946.59
target_logic: "T1 $946.59 = entry $805.33 + 1.5x R (R=$94.17); T2 $1087.85 = entry + 3x R; structure ceiling = 52w high $1095.69"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $58.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($35.50)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
