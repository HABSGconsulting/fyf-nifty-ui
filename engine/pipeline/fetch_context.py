import os
import json
import logging
from datetime import datetime

import yfinance as yf

PIPELINE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(PIPELINE_DIR)
CONFIG_PATH = os.environ.get("FYF_INDEX_CONFIG") or os.path.join(REPO_ROOT, "config", "index_config.json")
CONTEXT_PATH = os.environ.get("FYF_CONTEXT_PATH") or os.path.join(REPO_ROOT, "data", "market_context.json")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("fetch_context")


def fetch_latest_pair(sym: str):
    try:
        df = yf.Ticker(sym).history(period="10d", interval="1d", auto_adjust=True)
        if df is None or df.empty:
            return None
        closes = df["Close"].dropna()
        if len(closes) < 2:
            return None
        last_val = round(float(closes.iloc[-1]), 2)
        prev_val = round(float(closes.iloc[-2]), 2)
        last_dt = closes.index[-1].strftime("%Y-%m-%d")
        pct = round((last_val - prev_val) / prev_val * 100, 2) if prev_val else 0.0
        return {"date": last_dt, "close": last_val, "prev_close": prev_val, "pct_change": pct}
    except Exception as exc:
        log.warning("Could not fetch %s: %s", sym, exc)
        return None


def main():
    if os.path.isfile(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            cfg = json.load(f)
    else:
        cfg = {"vix_ticker": "^INDIAVIX", "sectors": []}

    vix_sym = cfg.get("vix_ticker")
    vix_data = fetch_latest_pair(vix_sym) if vix_sym else None
    if vix_data:
        log.info("India VIX (%s): %.2f (%+.2f%%) on %s", vix_sym, vix_data["close"], vix_data["pct_change"], vix_data["date"])

    sectors_out = []
    for sec in cfg.get("sectors", []):
        res = fetch_latest_pair(sec["ticker"])
        if res:
            sectors_out.append({
                "name": sec["name"],
                "ticker": sec["ticker"],
                "date": res["date"],
                "close": res["close"],
                "pct_change": res["pct_change"],
            })
            log.info("Sector %-8s: %+.2f%% (%s)", sec["name"], res["pct_change"], res["date"])

    sectors_out.sort(key=lambda x: x["pct_change"], reverse=True)
    payload = {
        "fetched_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30"),
        "india_vix": vix_data,
        "sectors": sectors_out,
    }
    os.makedirs(os.path.dirname(CONTEXT_PATH), exist_ok=True)
    with open(CONTEXT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    log.info("Wrote %s (%d sectors, VIX=%s)", CONTEXT_PATH, len(sectors_out), "yes" if vix_data else "no")


if __name__ == "__main__":
    main()
