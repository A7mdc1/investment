---
ticker: PAAS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $33.30 ahead of the 2027-02-17 print"
entry_price: 33.30
stop_price: 32.55
stop_logic: "chandelier trail: HH22 $36.91 - 3x ATR $1.45 = $32.55 — exit when decline exceeds ~3 average daily ranges"
target_price: 34.43
target_logic: "T1 $34.43 = entry $33.30 + 1.5x R (R=$0.75); T2 $35.56 = entry + 3x R; structure ceiling = 52w high $68.94"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $173.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.45)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
