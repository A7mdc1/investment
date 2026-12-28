---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $251.12 ahead of the 2027-02-03 print"
entry_price: 251.12
stop_price: 231.15
stop_logic: "chandelier trail: HH22 $295.19 - 3x ATR $21.35 = $231.15 — exit when decline exceeds ~3 average daily ranges"
target_price: 281.09
target_logic: "T1 $281.09 = entry $251.12 + 1.5x R (R=$19.98); T2 $311.06 = entry + 3x R; structure ceiling = 52w high $439.80"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1838.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($21.35)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
