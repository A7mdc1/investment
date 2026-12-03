---
ticker: VLO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $356.77 ahead of the 2027-01-28 print"
entry_price: 356.77
stop_price: 346.30
stop_logic: "chandelier trail: HH22 $390.25 - 3x ATR $14.65 = $346.30 — exit when decline exceeds ~3 average daily ranges"
target_price: 372.47
target_logic: "T1 $372.47 = entry $356.77 + 1.5x R (R=$10.47); T2 $388.17 = entry + 3x R; structure ceiling = 52w high $459.76"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $926.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($14.65)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
