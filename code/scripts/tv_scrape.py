#!/usr/bin/env python3
"""
Gravity — TradingView Y-side (dependent variables) scraper.

Pulls DAILY history for each of the 30 countries' three capital-flow-revealing asset
classes — FX (USD cross), 10Y government bond yield, and main equity composite — from
TradingView via tvDatafeed (anonymous; ~5000 daily bars ≈ 20y per symbol).

Per (country, type) the config gives an ordered list of [symbol, exchange] candidates;
the first that returns data wins (TradingView's anon symbol-search is disabled, so we
brute-force the known tickers/exchanges).

Outputs:
  data/raw/tradingview/{CODE}_{TYPE}.csv     raw OHLCV per resolved series
  data/processed/y_panel_long.csv            tidy long: country,asset,symbol,exchange,date,open,high,low,close,volume
  data/tv_status.json                        resolved symbol + bars + range + last value (resumable + for recheck)

Install:  pip install --upgrade "tvdatafeed @ git+https://github.com/rongardF/tvdatafeed.git"
Usage:    python tv_scrape.py                 # all 30 countries, all 3 asset types
          python tv_scrape.py --type fx       # one asset type
          python tv_scrape.py --country IDN USA
          python tv_scrape.py --bars 5000     # anon max; with TV login could be more
          python tv_scrape.py --force         # re-pull even if cached
"""
from __future__ import annotations
import argparse, csv, json, logging, time
from datetime import datetime, timezone
from pathlib import Path

logging.disable(logging.CRITICAL)  # silence tvDatafeed chatter

ROOT = Path(__file__).resolve().parents[1]
CFG = ROOT / "config" / "tv_symbols.json"
RAW = ROOT / "data" / "raw" / "tradingview"
PANEL = ROOT / "data" / "processed" / "y_panel_long.csv"
STATUS = ROOT / "data" / "tv_status.json"
RAW.mkdir(parents=True, exist_ok=True)
PANEL.parent.mkdir(parents=True, exist_ok=True)

TYPES = ["fx", "y10", "equity"]


def log(m): print(f"[{datetime.now(timezone.utc):%H:%M:%S}] {m}", flush=True)


def load_status():
    return json.loads(STATUS.read_text()) if STATUS.exists() else {}


def save_status(s):
    STATUS.write_text(json.dumps(s, indent=2))


def fetch(tv, cands, bars):
    """Try candidates; return (df, symbol, exchange) for first that returns data."""
    from tvDatafeed import Interval
    for sym, exch in cands:
        try:
            df = tv.get_hist(symbol=sym, exchange=exch, interval=Interval.in_daily, n_bars=bars)
            if df is not None and len(df) > 0:
                return df, sym, exch
        except Exception:
            pass
        time.sleep(0.3)
    return None, None, None


def append_panel(rows):
    new = not PANEL.exists()
    with open(PANEL, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["country", "asset", "symbol", "exchange", "date",
                        "open", "high", "low", "close", "volume"])
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", nargs="*", choices=TYPES, default=TYPES)
    ap.add_argument("--country", nargs="*", default=None)
    ap.add_argument("--bars", type=int, default=5000)
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    from tvDatafeed import TvDatafeed
    tv = TvDatafeed()

    countries = json.loads(CFG.read_text())["countries"]
    csel = set(c.upper() for c in args.country) if args.country else None
    status = load_status()

    done = empty = 0
    for c in countries:
        if csel and c["code"] not in csel:
            continue
        for t in args.type:
            key = f"{c['code']}:{t}"
            if not args.force and status.get(key, {}).get("state") == "ok":
                continue
            df, sym, exch = fetch(tv, c[t], args.bars)
            if df is None:
                status[key] = {"state": "empty", "tried": c[t], "ts": _now()}
                empty += 1
                log(f"{key:14} -> EMPTY (tried {c[t]})")
                save_status(status); continue
            df = df.reset_index().rename(columns={"datetime": "date"})
            raw_file = RAW / f"{c['code']}_{t}.csv"
            df.to_csv(raw_file, index=False)
            rows = [[c["code"], t, sym, exch, str(r["date"])[:10],
                     r.get("open"), r.get("high"), r.get("low"), r.get("close"), r.get("volume")]
                    for _, r in df.iterrows()]
            append_panel(rows)
            last = float(df["close"].iloc[-1])
            d0, d1 = str(df["date"].iloc[0])[:10], str(df["date"].iloc[-1])[:10]
            status[key] = {"state": "ok", "symbol": sym, "exchange": exch, "n": len(df),
                           "start": d0, "end": d1, "last_close": last, "ts": _now()}
            done += 1
            log(f"{key:14} -> OK {sym}@{exch} {len(df)} bars {d0}..{d1} last={last}")
            save_status(status)
            time.sleep(0.4)

    save_status(status)
    log(f"DONE. ok={done} empty={empty}")


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


if __name__ == "__main__":
    main()
