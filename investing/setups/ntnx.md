---
ticker: NTNX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $52.17 ahead of the 2027-02-24 print"
entry_price: 52.17
stop_price: 47.97
stop_logic: "chandelier trail: HH22 $52.74 - 3x ATR $1.59 = $47.97 — exit when decline exceeds ~3 average daily ranges"
target_price: 58.49
target_logic: "T1 $58.49 = entry $52.17 + 1.5x R (R=$4.21); T2 $64.80 = entry + 3x R; structure ceiling = 52w high $75.95"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $146.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($1.59)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
