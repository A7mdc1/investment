---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $129.36 ahead of the 2027-02-10 print"
entry_price: 129.36
stop_price: 122.10
stop_logic: "chandelier trail: HH22 $151.85 - 3x ATR $9.92 = $122.10 — exit when decline exceeds ~3 average daily ranges"
target_price: 140.25
target_logic: "T1 $140.25 = entry $129.36 + 1.5x R (R=$7.26); T2 $151.14 = entry + 3x R; structure ceiling = 52w high $320.20"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $275.9M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.92)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
