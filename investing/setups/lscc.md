---
ticker: LSCC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $174.20 ahead of the 2027-02-08 print"
entry_price: 174.20
stop_price: 157.12
stop_logic: "chandelier trail: HH22 $190.79 - 3x ATR $11.22 = $157.12 — exit when decline exceeds ~3 average daily ranges"
target_price: 199.82
target_logic: "T1 $199.82 = entry $174.20 + 1.5x R (R=$17.08); T2 $225.44 = entry + 3x R; structure ceiling = 52w high $190.80"
holding_window_days: 21
catalyst: "2027-02-08 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $874.1M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($11.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
