---
ticker: HSY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $180.65 ahead of the 2027-02-04 print"
entry_price: 180.65
stop_price: 169.03
stop_logic: "chandelier trail: HH22 $184.50 - 3x ATR $5.16 = $169.03 — exit when decline exceeds ~3 average daily ranges"
target_price: 198.08
target_logic: "T1 $198.08 = entry $180.65 + 1.5x R (R=$11.62); T2 $215.50 = entry + 3x R; structure ceiling = 52w high $233.70"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $353.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.16)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
