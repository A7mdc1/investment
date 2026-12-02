---
ticker: PENG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $44.23 ahead of the 2027-01-05 print"
entry_price: 44.23
stop_price: 39.46
stop_logic: "chandelier trail: HH22 $54.91 - 3x ATR $5.15 = $39.46 — exit when decline exceeds ~3 average daily ranges"
target_price: 51.39
target_logic: "T1 $51.39 = entry $44.23 + 1.5x R (R=$4.77); T2 $58.55 = entry + 3x R; structure ceiling = 52w high $89.90"
holding_window_days: 21
catalyst: "2027-01-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $102.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.15)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
