---
ticker: AEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $171.43 ahead of the 2027-02-11 print"
entry_price: 171.43
stop_price: 166.37
stop_logic: "chandelier trail: HH22 $185.53 - 3x ATR $6.39 = $166.37 — exit when decline exceeds ~3 average daily ranges"
target_price: 179.01
target_logic: "T1 $179.01 = entry $171.43 + 1.5x R (R=$5.06); T2 $186.60 = entry + 3x R; structure ceiling = 52w high $253.22"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $335.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.39)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
