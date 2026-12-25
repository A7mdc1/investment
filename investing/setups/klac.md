---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $138.60 ahead of the 2027-01-28 print"
entry_price: 138.60
stop_price: 130.82
stop_logic: "chandelier trail: HH22 $156.90 - 3x ATR $8.69 = $130.82 — exit when decline exceeds ~3 average daily ranges"
target_price: 150.27
target_logic: "T1 $150.27 = entry $138.60 + 1.5x R (R=$7.78); T2 $161.94 = entry + 3x R; structure ceiling = 52w high $306.64"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1578.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.69)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
