---
ticker: NXT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $76.02 ahead of the 2027-01-27 print"
entry_price: 76.02
stop_price: 68.18
stop_logic: "chandelier trail: HH22 $81.68 - 3x ATR $4.50 = $68.18 — exit when decline exceeds ~3 average daily ranges"
target_price: 87.77
target_logic: "T1 $87.77 = entry $76.02 + 1.5x R (R=$7.84); T2 $99.53 = entry + 3x R; structure ceiling = 52w high $163.13"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $169.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.50)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
