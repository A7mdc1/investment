---
ticker: AMAT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $311.25 ahead of the 2027-02-11 print"
entry_price: 311.25
stop_price: 299.48
stop_logic: "chandelier trail: HH22 $367.63 - 3x ATR $22.72 = $299.48 — exit when decline exceeds ~3 average daily ranges"
target_price: 328.90
target_logic: "T1 $328.90 = entry $311.25 + 1.5x R (R=$11.77); T2 $346.55 = entry + 3x R; structure ceiling = 52w high $737.56"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2540.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($22.72)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
