---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $153.94 ahead of the 2027-02-01 print"
entry_price: 153.94
stop_price: 132.38
stop_logic: "chandelier trail: HH22 $173.26 - 3x ATR $13.63 = $132.38 — exit when decline exceeds ~3 average daily ranges"
target_price: 186.28
target_logic: "T1 $186.28 = entry $153.94 + 1.5x R (R=$21.56); T2 $218.62 = entry + 3x R; structure ceiling = 52w high $288.82"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $163.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($13.63)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-05 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
