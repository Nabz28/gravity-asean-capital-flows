#!/usr/bin/env python3
"""
Gravity — CEIC bulk scraper.

Pulls every (country x indicator) series defined in config/series_map.json +
config/countries.json from the CEIC time-series database via the official Python SDK,
saves raw JSON per series, appends to a tidy long-format CSV, and tracks progress so the
run is fully resumable.

This is the FAST path. It replaces ~1,200 manual point-and-click CEIC exports with one
programmatic sweep. It needs CEIC API access (a separate entitlement from the web
"Insights" login). If you only have web access, use the browser path documented in
docs/CEIC_WORKFLOW.md and ingest with ingest_manual.py instead.

Auth (read from environment / .env — NEVER hard-code):
    CEIC_USERNAME / CEIC_PASSWORD   (preferred)            or
    CEIC_API_KEY                    (if you have a token)

Install:
    pip install --extra-index-url https://downloads.ceicdata.com/python ceic_api_client
    pip install pandas python-dotenv

Usage:
    python ceic_scrape.py --dry-run            # search only; write candidate matches for review
    python ceic_scrape.py --tier 1             # pull Tier-1 indicators for all countries
    python ceic_scrape.py --tier 1 2           # Tier 1 + 2
    python ceic_scrape.py --country IDN USA     # restrict to specific countries
    python ceic_scrape.py --global             # pull the K-block global factors (once)
    python ceic_scrape.py                       # everything (all tiers, all countries, + global)

Resumable: re-running skips (country,indicator) pairs already marked done/na in
data/status.json. Use --force to re-pull.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

# ----------------------------------------------------------------------------- paths
ROOT = Path(__file__).resolve().parents[1]          # gravity/
CONFIG = ROOT / "config"
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
STATUS_PATH = ROOT / "data" / "status.json"
PANEL_PATH = PROC / "panel_long.csv"
CANDIDATES_PATH = PROC / "search_candidates.json"
LOG_PATH = ROOT / "data" / "scrape.log"

for d in (RAW, PROC):
    d.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------------- logging
def log(msg: str) -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")

# ----------------------------------------------------------------------------- config
def load_json(p: Path) -> dict:
    with open(p, "r", encoding="utf-8") as fh:
        return json.load(fh)

def load_status() -> dict:
    if STATUS_PATH.exists():
        return load_json(STATUS_PATH)
    return {}

def save_status(status: dict) -> None:
    tmp = STATUS_PATH.with_suffix(".json.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(status, fh, indent=2)
    tmp.replace(STATUS_PATH)

# ----------------------------------------------------------------------------- CEIC auth
def ceic_login():
    """Return an authenticated high-level Ceic handle, or raise with a clear message."""
    try:
        from ceic_api_client.pyceic import Ceic  # type: ignore
    except ImportError as e:
        raise SystemExit(
            "ceic_api_client not installed. Run:\n"
            "  pip install --extra-index-url https://downloads.ceicdata.com/python ceic_api_client"
        ) from e

    user = os.environ.get("CEIC_USERNAME")
    pwd = os.environ.get("CEIC_PASSWORD")
    api_key = os.environ.get("CEIC_API_KEY")

    if user and pwd:
        Ceic.login(user, pwd)
        log(f"Logged in to CEIC as {user}")
    elif api_key:
        # Token-based: low-level calls take token=; high-level reads from session.
        try:
            Ceic.set_token(api_key)  # available in recent SDKs
        except Exception:
            os.environ["CEIC_TOKEN"] = api_key
        log("Using CEIC API key/token from environment")
    else:
        raise SystemExit(
            "No CEIC credentials. Set CEIC_USERNAME + CEIC_PASSWORD (or CEIC_API_KEY) "
            "in your environment or gravity/.env (see .env.example)."
        )
    return Ceic

# ----------------------------------------------------------------------------- search
def _result_iter(search_result):
    """Normalise the SDK's search result into an iterable of match objects."""
    # High-level pyceic SearchSeriesResult is iterable; low-level has .data.items
    if hasattr(search_result, "data") and hasattr(search_result.data, "items"):
        return list(search_result.data.items)
    try:
        return list(search_result)
    except TypeError:
        return []

def _match_field(m, *names, default=None):
    """Pull a field from a match object that may be obj-attr or dict or have .metadata."""
    targets = [m]
    if hasattr(m, "metadata"):
        targets.append(m.metadata)
    for t in targets:
        for n in names:
            if isinstance(t, dict) and n in t:
                return t[n]
            if hasattr(t, n):
                v = getattr(t, n)
                if v is not None:
                    return v
    return default

def search_best(Ceic, keyword, geo, freq_pref):
    """Search CEIC; return (best_match_dict, all_candidates_list)."""
    freqs = [f.strip() for f in freq_pref.split(",")] if freq_pref else [None]
    try:
        res = Ceic.search(keyword=keyword, geo=geo)
    except TypeError:
        # Older signature without geo kw
        res = Ceic.search(keyword=f"{geo} {keyword}")
    matches = _result_iter(res)

    cands = []
    for m in matches:
        cands.append({
            "id": _match_field(m, "id", "series_id"),
            "name": _match_field(m, "name", "title"),
            "country": _match_field(m, "country", "geo", "region"),
            "frequency": _match_field(m, "frequency", "freq"),
            "unit": _match_field(m, "unit"),
            "start": _match_field(m, "start_date", "start"),
            "end": _match_field(m, "end_date", "last_update", "end"),
            "source": _match_field(m, "source"),
        })

    # Rank: geo match > preferred frequency order > most recent end date > longest name match
    def freq_rank(c):
        f = (c.get("frequency") or "")
        f0 = f[:1].upper()
        for i, want in enumerate(freqs):
            if want and f0 == want.upper():
                return i
        return len(freqs) + 1

    def geo_match(c):
        g = str(c.get("country") or "").lower()
        return 0 if geo.lower() in g else 1

    ranked = sorted(
        [c for c in cands if c.get("id")],
        key=lambda c: (geo_match(c), freq_rank(c), str(c.get("end") or ""), )
    )
    # geo first, then freq; recency handled by reverse on end within equal keys
    ranked = sorted(ranked, key=lambda c: (geo_match(c), freq_rank(c)))
    best = ranked[0] if ranked else None
    return best, cands

# ----------------------------------------------------------------------------- series fetch
def fetch_series_points(Ceic, series_id):
    """Return (points:list[{date,value}], meta:dict)."""
    res = Ceic.series(series_id)
    items = _result_iter(res) or ([res] if res else [])
    points, meta = [], {}
    for it in items:
        tps = _match_field(it, "time_points", "timepoints", default=[]) or []
        for tp in tps:
            d = _match_field(tp, "date")
            v = _match_field(tp, "value")
            points.append({"date": str(d), "value": v})
        meta = {
            "id": series_id,
            "name": _match_field(it, "name", "title"),
            "frequency": _match_field(it, "frequency"),
            "unit": _match_field(it, "unit"),
            "source": _match_field(it, "source"),
            "country": _match_field(it, "country", "geo"),
        }
        if points:
            break
    return points, meta

# ----------------------------------------------------------------------------- panel write
def append_panel(rows):
    import csv
    new = not PANEL_PATH.exists()
    with open(PANEL_PATH, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["country", "indicator", "indicator_name", "series_id",
                        "date", "value", "unit", "frequency", "source"])
        w.writerows(rows)

# ----------------------------------------------------------------------------- main sweep
def build_jobs(countries, indicators, args):
    jobs = []
    csel = set(c.upper() for c in args.country) if args.country else None
    tiers = set(args.tier) if args.tier else {1, 2, 3}
    for c in countries:
        if csel and c["code"] not in csel:
            continue
        for ind in indicators:
            if ind.get("derived"):
                continue
            if ind.get("tier") not in tiers:
                continue
            jobs.append((c, ind))
    return jobs

def run(args):
    countries = load_json(CONFIG / "countries.json")["countries"]
    smap = load_json(CONFIG / "series_map.json")
    indicators = smap["indicators"]
    status = load_status()
    candidates_dump = {}

    Ceic = None
    if not args.dry_run or True:  # need auth either way
        Ceic = ceic_login()

    jobs = build_jobs(countries, indicators, args)
    log(f"{len(jobs)} (country,indicator) jobs queued | dry_run={args.dry_run} tiers={args.tier}")

    done = na = fail = 0
    for i, (c, ind) in enumerate(jobs, 1):
        key = f"{c['code']}:{ind['code']}"
        if not args.force and status.get(key, {}).get("state") in ("done", "na"):
            continue

        keywords = [ind["keyword"]] + ind.get("alt", [])
        geo = c["geo"]
        best, all_cands = None, []
        used_kw = None
        for kw in keywords:
            try:
                best, all_cands = search_best(Ceic, kw, geo, ind.get("freq", ""))
            except Exception as e:
                log(f"  ! search error {key} kw='{kw}': {e}")
                continue
            if best:
                used_kw = kw
                break
            # try alt_geo for tricky countries (e.g. Taiwan)
            for alt_geo in c.get("alt_geo", []):
                best, all_cands = search_best(Ceic, kw, alt_geo, ind.get("freq", ""))
                if best:
                    geo, used_kw = alt_geo, kw
                    break
            if best:
                break

        candidates_dump[key] = {"keyword_used": used_kw, "candidates": all_cands[:10]}

        if not best:
            status[key] = {"state": "na", "reason": "no match", "ts": _now()}
            na += 1
            log(f"[{i}/{len(jobs)}] {key} -> N/A (no match)")
            if i % 20 == 0:
                save_status(status); _dump_candidates(candidates_dump)
            continue

        if args.dry_run:
            status[key] = {"state": "found", "series_id": best["id"],
                           "name": best["name"], "freq": best["frequency"], "ts": _now()}
            log(f"[{i}/{len(jobs)}] {key} -> {best['id']} | {best['name']} ({best['frequency']})")
            if i % 20 == 0:
                save_status(status); _dump_candidates(candidates_dump)
            continue

        # full pull
        try:
            points, meta = fetch_series_points(Ceic, best["id"])
            if not points:
                status[key] = {"state": "na", "reason": "empty series",
                               "series_id": best["id"], "ts": _now()}
                na += 1
                log(f"[{i}/{len(jobs)}] {key} -> empty {best['id']}")
                continue
            # raw json
            raw_file = RAW / f"{c['code']}_{ind['code']}_{best['id']}.json"
            with open(raw_file, "w", encoding="utf-8") as fh:
                json.dump({"key": key, "country": c["code"], "indicator": ind["code"],
                           "meta": meta, "best_match": best, "points": points}, fh, indent=2)
            # panel rows
            unit = meta.get("unit") or best.get("unit")
            freq = meta.get("frequency") or best.get("frequency")
            src = meta.get("source") or best.get("source")
            rows = [[c["code"], ind["code"], ind["name"], best["id"],
                     p["date"], p["value"], unit, freq, src] for p in points]
            append_panel(rows)
            status[key] = {"state": "done", "series_id": best["id"], "name": best["name"],
                           "n_points": len(points), "freq": freq, "file": raw_file.name, "ts": _now()}
            done += 1
            log(f"[{i}/{len(jobs)}] {key} -> OK {best['id']} ({len(points)} pts)")
        except Exception as e:
            status[key] = {"state": "fail", "reason": str(e)[:200], "ts": _now()}
            fail += 1
            log(f"[{i}/{len(jobs)}] {key} -> FAIL: {e}")
            log(traceback.format_exc())

        if i % 10 == 0:
            save_status(status); _dump_candidates(candidates_dump)
        time.sleep(args.sleep)

    save_status(status)
    _dump_candidates(candidates_dump)
    log(f"DONE. done={done} na={na} fail={fail} (skipped already-complete)")

    if args.do_global:
        run_global(Ceic, smap, status, args)

def run_global(Ceic, smap, status, args):
    log("Pulling K-block global factors ...")
    for g in smap.get("global_factors", []):
        key = f"GLOBAL:{g['code']}"
        if not args.force and status.get(key, {}).get("state") in ("done", "na"):
            continue
        try:
            best, _ = search_best(Ceic, g["keyword"], g.get("geo", "World"), g.get("freq", ""))
            if not best:
                status[key] = {"state": "na", "reason": "no match", "ts": _now()}; continue
            if args.dry_run:
                status[key] = {"state": "found", "series_id": best["id"], "name": best["name"], "ts": _now()}
                log(f"  {key} -> {best['id']} {best['name']}"); continue
            points, meta = fetch_series_points(Ceic, best["id"])
            raw_file = RAW / f"GLOBAL_{g['code']}_{best['id']}.json"
            with open(raw_file, "w", encoding="utf-8") as fh:
                json.dump({"key": key, "meta": meta, "best_match": best, "points": points}, fh, indent=2)
            rows = [["GLOBAL", g["code"], g["name"], best["id"], p["date"], p["value"],
                     meta.get("unit"), meta.get("frequency"), meta.get("source")] for p in points]
            append_panel(rows)
            status[key] = {"state": "done", "series_id": best["id"], "n_points": len(points), "ts": _now()}
            log(f"  {key} -> OK ({len(points)} pts)")
        except Exception as e:
            status[key] = {"state": "fail", "reason": str(e)[:200], "ts": _now()}
            log(f"  {key} -> FAIL {e}")
        save_status(status)
        time.sleep(args.sleep)

def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def _dump_candidates(d):
    with open(CANDIDATES_PATH, "w", encoding="utf-8") as fh:
        json.dump(d, fh, indent=2)

# ----------------------------------------------------------------------------- cli
def main():
    ap = argparse.ArgumentParser(description="Gravity CEIC scraper")
    ap.add_argument("--dry-run", action="store_true", help="search only, no data pull")
    ap.add_argument("--tier", type=int, nargs="*", default=None, help="tiers to include (1 2 3)")
    ap.add_argument("--country", nargs="*", default=None, help="ISO3 codes to restrict to")
    ap.add_argument("--global", dest="do_global", action="store_true", help="also pull K-block globals")
    ap.add_argument("--force", action="store_true", help="re-pull even if marked done")
    ap.add_argument("--sleep", type=float, default=0.4, help="seconds between series (rate-limit)")
    args = ap.parse_args()

    # load .env if present
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

    run(args)

if __name__ == "__main__":
    main()
