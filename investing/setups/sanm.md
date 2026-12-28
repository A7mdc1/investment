---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $174.16 ahead of the 2027-02-01 print"
entry_price: 174.16
stop_price: 163.08
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $8.82 = $163.08 — exit when decline exceeds ~3 average daily ranges"
target_price: 190.77
target_logic: "T1 $190.77 = entry $174.16 + 1.5x R (R=$11.08); T2 $207.39 = entry + 3x R; structure ceiling = 52w high $288.82"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $118.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.82)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
