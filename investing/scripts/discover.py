"""discover.py — auto-discover candidate LEADS, refresh leads.md.

Each run (local; needs live Yahoo data) builds a candidate POOL automatically,
runs the PM decision-logic pipeline over it, and writes the top-N by "max
benefit" into leads.md (machine-generated, overwritten every run). watchlist.md
is hand-curated and NEVER written by any script (Change 4). This is the
deliberate exception to the repo's "never invent tickers" rule, scoped to
discovery; every downstream gate and the "verify in Zoya/Musaffa + not advice"
rails stay intact.

Pipeline (decision-logic doc, in order):
  1. Pool  = merge(halal-ETF holdings, yfinance screener results), deduped.
  2. Liquidity floor — drop names under screen_min_mcap or screen_min_avg_dollar_vol
     (illiquidity is untradeable "reward"; kills the BMNR/BFLY class at source).
  3. Shariah knockout — ratio_precheck; a ratio FLAG (ok is False) is an absolute
     AVOID and is dropped. Clean/unknown stay UNVERIFIED (screen in Zoya/Musaffa).
  4. Technicals (price/ATR/EMA/momentum/52w/chandelier) via technicals.fetch.
  4. Catalyst — next earnings date via yfinance, auto-filling the CATALYST_GATE.
  5. Asymmetry — reward:risk from a technical target/stop.
  6. Verdict — LEAD on mechanics alone (clean ratios + reward:risk >= floor +
     catalyst within horizon); else RESEARCH; ratio-flagged -> AVOID. Discovery
     NEVER emits BUY-CANDIDATE (Change 2): a machine pass with no setup card and
     no verified Shariah screen is a LEAD to underwrite. EDGE is ALWAYS flagged
     NOT SUPPLIED and Shariah UNVERIFIED — promote a LEAD by writing a setup card
     and screening it in Zoya/Musaffa, which recommend.py then re-gates.
  7. Max-benefit rank -> keep top discover_top_n (asymmetry-led composite).

All knobs live in rules.md. Network failures degrade gracefully (skip + warn),
never fabricate.
"""
from __future__ import annotations
import datetime as dt
import json
import os
import re
import sys

import recommend
import screener
import shariah
import technicals
from common import setups_by_ticker, fetch_mcap, passes_liquidity

HERE = os.path.dirname(__file__)
WATCHLIST = os.path.join(HERE, "..", "watchlist.md")  # hand-curated only — NO script writes this
LEADS = os.path.join(HERE, "..", "leads.md")          # machine-generated, refreshed every run
TICKER_RE = re.compile(r"[A-Za-z][A-Za-z.\-]{0,9}")


def load_cfg() -> dict:
    return screener.load_cfg()


# ---------------------------------------------------------------- pool building

def _valid(tk) -> bool:
    return bool(tk) and bool(TICKER_RE.fullmatch(str(tk)))


def _extract_symbols(res) -> list[str]:
    """Pull tickers out of yf.screen()'s result (dict-of-quotes or DataFrame)."""
    syms: list[str] = []
    try:
        if isinstance(res, dict):
            for q in (res.get("quotes") or res.get("records") or []):
                s = q.get("symbol") or q.get("ticker") if isinstance(q, dict) else None
                if s:
                    syms.append(str(s).upper())
        elif hasattr(res, "columns"):  # pandas DataFrame
            for col in ("symbol", "ticker", "Symbol", "Ticker"):
                if col in res.columns:
                    syms = [str(x).upper() for x in res[col].tolist()]
                    break
            else:
                syms = [str(x).upper() for x in res.index.tolist()]
    except Exception as e:
        print(f"[warn] extract symbols: {e}", file=sys.stderr)
    return syms


def _screen_tickers(name: str, count: int) -> list[str]:
    try:
        import yfinance as yf
        return _extract_symbols(yf.screen(name, count=count))
    except Exception as e:
        print(f"[warn] screen '{name}': {e}", file=sys.stderr)
        return []


def _etf_holdings(etf: str) -> list[str]:
    """Constituent symbols of an ETF (e.g. a halal ETF like SPUS) — pre-screened
    for business activity by the fund, so a Shariah-friendlier base than a raw
    screener. Defensive across yfinance funds_data shapes."""
    syms: list[str] = []
    try:
        import yfinance as yf
        fd = yf.Ticker(etf).funds_data
        for obj in (getattr(fd, "top_holdings", None), getattr(fd, "equity_holdings", None)):
            if obj is None:
                continue
            if hasattr(obj, "index"):           # DataFrame keyed by symbol
                syms += [str(x).upper() for x in obj.index.tolist()]
            elif isinstance(obj, (list, tuple)):
                syms += [str(x).upper() for x in obj]
    except Exception as e:
        print(f"[warn] etf holdings '{etf}': {e}", file=sys.stderr)
    return syms


def discover_pool(cfg: dict) -> list[tuple[str, str]]:
    """Merge halal-ETF holdings + yfinance screens, deduped. -> [(ticker, source)]."""
    etfs = cfg.get("discover_etfs") or ["SPUS"]
    # most_actives dropped: it sourced the degenerate/illiquid names (Change 4).
    screens = cfg.get("discover_screens") or [
        "growth_technology_stocks", "undervalued_large_caps"]
    count = int(cfg.get("discover_screen_count", 100))

    seen: set[str] = set()
    out: list[tuple[str, str]] = []
    for etf in etfs:
        for tk in _etf_holdings(etf):
            if _valid(tk) and tk not in seen:
                seen.add(tk)
                out.append((tk, f"{etf} holding"))
    for sc in screens:
        for tk in _screen_tickers(sc, count):
            if _valid(tk) and tk not in seen:
                seen.add(tk)
                out.append((tk, f"screen:{sc}"))
    return out


# liquidity helpers (fetch_mcap, passes_liquidity) now live in common.py and are
# imported above so scaffold.py can reuse them (Change 8 refactor).


# ------------------------------------------------------------------- catalysts

def fetch_catalyst_date(ticker: str, today: dt.date) -> str | None:
    """Next earnings date (>= today) as ISO YYYY-MM-DD, best-effort."""
    try:
        import yfinance as yf
        df = yf.Ticker(ticker).get_earnings_dates(limit=12)
        if df is not None and len(df) > 0:
            for idx in sorted(df.index):
                d = idx.date() if hasattr(idx, "date") else None
                if d and d >= today:
                    return d.isoformat()
    except Exception as e:
        print(f"[warn] earnings date {ticker}: {e}", file=sys.stderr)
    try:
        import yfinance as yf
        cal = yf.Ticker(ticker).calendar or {}
        ed = cal.get("Earnings Date") if isinstance(cal, dict) else None
        if isinstance(ed, (list, tuple)) and ed:
            d = ed[0]
            d = d.date() if hasattr(d, "date") else d
            if isinstance(d, dt.date) and d >= today:
                return d.isoformat()
    except Exception:
        pass
    return None


# --------------------------------------------------------------------- verdict

def classify(pc_ok, rr, cat_days, horizon: int, rr_floor: float):
    """Discovery emits LEAD (all MECHANICAL gates pass) vs RESEARCH — never
    BUY-CANDIDATE. A machine pass with no setup card and no verified Shariah
    screen is a LEAD to underwrite, not a buy candidate (Change 2). A ratio
    FLAG is the only hard AVOID for a discovered idea."""
    if pc_ok is False:
        return "AVOID", "Shariah ratio pre-check FLAGGED — absolute exclusion (knockout)"
    cat_ok = cat_days is not None and 0 <= cat_days <= horizon
    rr_ok = rr is not None and rr >= rr_floor
    if rr_ok and cat_ok:
        return "LEAD", (f"mechanical pass: reward:risk {rr:.1f}:1, catalyst {cat_days}d out "
                        f"(EDGE NOT SUPPLIED + Shariah UNVERIFIED — write a setup card & screen "
                        f"in Zoya/Musaffa to promote)")
    reasons = []
    if not rr_ok:
        reasons.append(f"ASYMMETRY_GATE: reward:risk {f'{rr:.1f}:1' if rr is not None else 'n/a'} "
                       f"< {rr_floor:.1f}")
    if not cat_ok:
        reasons.append("CATALYST_GATE: no earnings date found" if cat_days is None
                       else f"CATALYST_GATE: catalyst {cat_days}d out > {horizon}d")
    return "RESEARCH", "; ".join(reasons)


def build_record(ticker, source, tech, pc, cat_iso, cat_days, score, cfg, horizon, rr_floor) -> dict:
    px = tech.get("price")
    target, stop = recommend.technical_target_stop(tech, px, cfg)
    rr = recommend.reward_risk(px, target, stop, atr=tech.get("atr"))
    verdict, why = classify(pc.get("ok"), rr, cat_days, horizon, rr_floor)
    if pc.get("ok") is True:
        sh_note = "ratio pre-check clean — confirm business screen in Zoya/Musaffa"
    else:
        sh_note = f"ratio pre-check unavailable ({pc.get('note', 'no data')}) — verify in Zoya/Musaffa"
    return {
        "ticker": ticker, "source": source, "verdict": verdict, "why": why,
        "score": score,
        "shariah_status": "UNVERIFIED", "shariah_note": sh_note,
        "precheck_ok": pc.get("ok"),
        "edge": "NOT SUPPLIED — mechanical pass; add your variant view",
        "entry": round(px, 2) if px is not None else None,
        "target_price": round(target, 2) if target is not None else None,
        "stop": round(stop, 2) if stop is not None else None,
        "reward_risk": round(rr, 2) if rr is not None else None,
        "catalyst_iso": cat_iso, "catalyst_days": cat_days,
        "time_horizon": "swing",
        "risk_per_trade_pct": cfg.get("risk_per_trade_pct"),
    }


# ------------------------------------------------------------- ranking + output

def rank_and_select(records: list[dict], cfg: dict) -> list[dict]:
    """Max-benefit composite: asymmetry-led, then signal score, then catalyst
    proximity. Returns the top discover_top_n."""
    w_rr = float(cfg.get("discover_w_rr", 0.5))
    w_sc = float(cfg.get("discover_w_score", 0.3))
    w_cat = float(cfg.get("discover_w_catalyst", 0.2))
    horizon = int(cfg.get("catalyst_horizon_days", 60))
    top_n = int(cfg.get("discover_top_n", 20))

    # Winsorize R:R before min-max normalization: one degenerate outlier
    # (stop a cent below price -> 600:1) would otherwise compress every
    # legitimate 2-3:1 setup to ~0 and own the top of the ranking.
    rr_cap = float(cfg.get("discover_rr_cap", 10.0))
    rr_n = screener._norm([min(r["reward_risk"], rr_cap) if r.get("reward_risk") is not None
                           else None for r in records])
    sc_n = screener._norm([r.get("score") for r in records])
    for i, r in enumerate(records):
        cd = r.get("catalyst_days")
        prox = 0.0 if cd is None or cd < 0 else max(0.0, 1 - cd / horizon)
        r["benefit"] = round(w_rr * rr_n[i] + w_sc * sc_n[i] + w_cat * prox, 4)
    records.sort(key=lambda r: r["benefit"], reverse=True)
    return records[:top_n]


def render_rows(records: list[dict], setups: dict | None = None) -> list[str]:
    """`TICKER | why (auto note) | entry/target/stop | catalyst` — same row format
    the watchlist used, so recommend.load_watchlist could ingest it. The note must
    contain no '|'. Entry/target/stop are discover.py's own technical_target_stop()
    output (same formula scaffold.py later locks into the setup card) — a discovery-
    stage estimate, not a reviewed plan."""
    setups = setups or {}
    rows = []
    for r in records:
        cat = r.get("catalyst_iso")
        catcol = f"earnings {cat}" if cat else "no dated catalyst found"
        rr = f"{r['reward_risk']:.1f}:1" if r.get("reward_risk") is not None else "n/a"
        card = "HAS setup card" if r["ticker"].upper() in setups else "no setup card yet"
        note = (f"auto ({r['source']}); {r['verdict']}; reward-risk {rr}; score {r.get('score')}; "
                f"{card}; EDGE: add your variant view; VERIFY Shariah in Zoya/Musaffa")
        if r.get("precheck_ok") is None:
            # Business-activity knockout never ran (metadata fetch failed) — the
            # row may be a bank/insurer/distiller. Say so instead of implying a pass.
            note += "; BUSINESS SCREEN DID NOT RUN (no sector data) — knockout unchecked"
        entry = r.get("entry")
        target = r.get("target_price")
        stop = r.get("stop")
        levels = (f"entry ~{entry:.2f} / target {target:.2f} / stop {stop:.2f}"
                  if entry is not None and target is not None and stop is not None
                  else "levels n/a")
        rows.append(f"{r['ticker']} | {note} | {levels} | {catcol}")
    return rows


def leads_text(rows: list[str], today: dt.date) -> str:
    """Whole-file body for leads.md — machine-generated, overwritten every run."""
    return "\n".join([
        "# Leads — machine-discovered candidates (AUTO-GENERATED, NOT a buy list)",
        "",
        f"Generated by discover.py on {today} — top {len(rows)} by max-benefit rank.",
        "This file is OVERWRITTEN every discovery run. Do NOT hand-edit it; put",
        "curated names in watchlist.md instead (no script touches that file).",
        "",
        "Every row is a LEAD: a mechanical pass only. EDGE is NOT supplied and",
        "Shariah is UNVERIFIED. To PROMOTE a lead to a real candidate:",
        "  1. write setups/<ticker>.md (the ~10-min setup card), and",
        "  2. screen the name compliant in Zoya/Musaffa (record it on the card).",
        "Then recommend.py re-gates it — only then can it become BUY-CANDIDATE.",
        "",
        "# ticker | why (auto note — LEAD) | entry/target/stop (discovery-stage estimate) | catalyst (dated)",
        *rows,
        "",
    ])


def write_leads(records: list[dict], today: dt.date, setups: dict | None = None,
                path: str = LEADS) -> None:
    """Write leads.md from scratch. Never touches watchlist.md."""
    open(path, "w", encoding="utf-8").write(leads_text(render_rows(records, setups), today))


def main() -> None:
    cfg = load_cfg()
    today = dt.date.today()
    horizon = int(cfg.get("catalyst_horizon_days", 60))
    # Discovered ideas carry ZERO edge by definition, so hold them to the
    # stricter institutional floor (reward_risk_min, 3:1), not the relaxed
    # swing floor that assumes you already have a thesis.
    rr_floor = float(cfg.get("discover_rr_floor", cfg.get("reward_risk_min", 3.0)))

    pool = discover_pool(cfg)
    print(f"[info] discovered pool: {len(pool)} names", file=sys.stderr)
    if not pool:
        print(json.dumps({"error": "empty pool — no data (needs live Yahoo access; "
                                    "blocked in sandboxes). Run locally.", "ideas": []}, indent=2))
        return

    rows = [{"ticker": tk, "tech": technicals.fetch(tk, cfg), "source": src} for tk, src in pool]
    scored = {s["ticker"]: s.get("score") for s in screener.score_universe(rows, cfg)}

    records, excluded, no_price, excluded_liquidity = [], 0, 0, 0
    for row in rows:
        tk, tech = row["ticker"], row["tech"]
        if not tech or tech.get("price") is None:
            no_price += 1
            continue
        # Liquidity floor: illiquidity is untradeable "reward" — drop it at source.
        ok_liq, _ = passes_liquidity(fetch_mcap(tk), tech.get("avg_dollar_vol"), cfg)
        if not ok_liq:
            excluded_liquidity += 1
            continue
        pc = shariah.ratio_precheck(tk)
        if pc.get("ok") is False:
            excluded += 1
            continue
        cat_iso = fetch_catalyst_date(tk, today)
        cat_days = recommend.catalyst_days_out(cat_iso, today) if cat_iso else None
        records.append(build_record(tk, row["source"], tech, pc, cat_iso, cat_days,
                                    scored.get(tk), cfg, horizon, rr_floor))

    top = rank_and_select(records, cfg)
    setups = setups_by_ticker()
    write_leads(top, today, setups)

    counts = {"LEAD": 0, "RESEARCH": 0}
    for r in top:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    leads_with_cards = sum(1 for r in top if r["ticker"].upper() in setups)
    print(json.dumps({
        "generated": str(today),
        "pool_size": len(pool),
        "dropped_no_price": no_price,
        "excluded_liquidity": excluded_liquidity,
        "excluded_shariah_ratio_flag": excluded,
        "selected": len(top),
        "leads_with_setup_cards": leads_with_cards,
        "verdict_counts": counts,
        "leads_written": os.path.abspath(LEADS),
        "disclaimer": ("Auto-discovered LEADS, not buys or advice. Verdicts are mechanical: "
                       "EDGE is NOT supplied (your variant view is required), and Shariah is "
                       "UNVERIFIED — confirm every name in Zoya/Musaffa before any add."),
        "ideas": top,
    }, indent=2, default=str))


if __name__ == "__main__":
    main()
