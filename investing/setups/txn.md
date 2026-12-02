---
ticker: TXN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $286.38 ahead of the 2027-01-26 print"
entry_price: 286.38
stop_price: 265.11
stop_logic: "chandelier trail: HH22 $317.20 - 3x ATR $17.36 = $265.11 — exit when decline exceeds ~3 average daily ranges"
target_price: 318.28
target_logic: "T1 $318.28 = entry $286.38 + 1.5x R (R=$21.27); T2 $350.18 = entry + 3x R; structure ceiling = 52w high $330.69"
holding_window_days: 21
catalyst: "2027-01-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2549.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($17.36)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
