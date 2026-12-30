---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $172.64 ahead of the 2027-02-01 print"
entry_price: 172.64
stop_price: 164.41
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $8.38 = $164.41 — exit when decline exceeds ~3 average daily ranges"
target_price: 184.98
target_logic: "T1 $184.98 = entry $172.64 + 1.5x R (R=$8.23); T2 $197.32 = entry + 3x R; structure ceiling = 52w high $288.70"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $112.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($8.38)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
