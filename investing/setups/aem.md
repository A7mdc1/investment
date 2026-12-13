---
ticker: AEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $173.80 ahead of the 2027-02-11 print"
entry_price: 173.80
stop_price: 168.06
stop_logic: "chandelier trail: HH22 $191.05 - 3x ATR $7.66 = $168.06 — exit when decline exceeds ~3 average daily ranges"
target_price: 182.41
target_logic: "T1 $182.41 = entry $173.80 + 1.5x R (R=$5.74); T2 $191.02 = entry + 3x R; structure ceiling = 52w high $253.35"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $405.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.66)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-13 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
