---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $166.32 ahead of the 2027-02-01 print"
entry_price: 166.32
stop_price: 164.17
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $8.46 = $164.17 — exit when decline exceeds ~3 average daily ranges"
target_price: 169.55
target_logic: "T1 $169.55 = entry $166.32 + 1.5x R (R=$2.15); T2 $172.78 = entry + 3x R; structure ceiling = 52w high $288.75"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $112.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.46)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2027-01-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
