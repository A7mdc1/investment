---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $837.30 ahead of the 2027-02-05 print"
entry_price: 837.30
stop_price: 772.14
stop_logic: "chandelier trail: HH22 $856.93 - 3x ATR $28.26 = $772.14 — exit when decline exceeds ~3 average daily ranges"
target_price: 935.04
target_logic: "T1 $935.04 = entry $837.30 + 1.5x R (R=$65.16); T2 $1032.77 = entry + 3x R; structure ceiling = 52w high $1094.51"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $55.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($28.26)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
