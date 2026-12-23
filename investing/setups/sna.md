---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $347.21 ahead of the 2027-02-04 print"
entry_price: 347.21
stop_price: 344.65
stop_logic: "chandelier trail: HH22 $366.86 - 3x ATR $7.40 = $344.65 — exit when decline exceeds ~3 average daily ranges"
target_price: 351.06
target_logic: "T1 $351.06 = entry $347.21 + 1.5x R (R=$2.56); T2 $354.91 = entry + 3x R; structure ceiling = 52w high $417.33"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $140.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.40)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
