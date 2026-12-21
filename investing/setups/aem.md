---
ticker: AEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $168.61 ahead of the 2027-02-11 print"
entry_price: 168.61
stop_price: 164.63
stop_logic: "chandelier trail: HH22 $185.53 - 3x ATR $6.97 = $164.63 — exit when decline exceeds ~3 average daily ranges"
target_price: 174.58
target_logic: "T1 $174.58 = entry $168.61 + 1.5x R (R=$3.98); T2 $180.54 = entry + 3x R; structure ceiling = 52w high $253.55"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $371.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.97)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
