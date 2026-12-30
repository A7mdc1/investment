---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $171.29 ahead of the 2027-02-11 print"
entry_price: 171.29
stop_price: 165.84
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $6.06 = $165.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 179.47
target_logic: "T1 $179.47 = entry $171.29 + 1.5x R (R=$5.45); T2 $187.65 = entry + 3x R; structure ceiling = 52w high $427.16"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $492.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.06)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
