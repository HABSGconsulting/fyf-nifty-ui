"""Read-only probe: which Yahoo route returns the latest NIFTY 50 day? Prints only; stores nothing."""
import datetime as dt, json, sys
import requests, pandas as pd, yfinance as yf

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
print("now IST:", dt.datetime.now(IST).isoformat())

def tail(df, n=4):
    if df is None or len(df) == 0:
        print("   (empty)"); return
    print(df.tail(n).to_string())

for label, kw in [("history 1d start/end", dict(start="2026-12-07", end="2026-12-16", interval="1d")),
                  ("history period=5d 1d", dict(period="5d", interval="1d")),
                  ("history period=5d 5m", dict(period="5d", interval="5m")),
                  ("history period=1d 1m", dict(period="1d", interval="1m"))]:
    print("\n==", label)
    try:
        df = yf.Ticker("^NSEI").history(**kw)
        tail(df, 3)
        if "5m" in label or "1m" in label:
            d = df.copy(); d["day"] = [i.date() for i in d.index]
            g = d.groupby("day").agg(open=("Open", "first"), high=("High", "max"), low=("Low", "min"), close=("Close", "last"), bars=("Close", "count"), last_ts=("Close", lambda s: s.index[-1]))
            print(g.tail(3).to_string())
    except Exception as e:
        print("   ERROR", type(e).__name__, str(e)[:200])

print("\n== fast_info")
try:
    fi = yf.Ticker("^NSEI").fast_info
    print({k: fi.get(k) for k in ("last_price", "previous_close", "open", "day_high", "day_low", "last_volume")})
except Exception as e:
    print("   ERROR", type(e).__name__, str(e)[:200])

for label, url in [("chart 1d range=5d", "https://query1.finance.yahoo.com/v8/finance/chart/%5ENSEI?range=5d&interval=1d"),
                   ("chart 5m range=5d", "https://query1.finance.yahoo.com/v8/finance/chart/%5ENSEI?range=5d&interval=5m")]:
    print("\n==", label)
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        print("HTTP", r.status_code)
        j = r.json()["chart"]["result"][0]
        m = j["meta"]
        print({k: m.get(k) for k in ("regularMarketPrice", "regularMarketDayHigh", "regularMarketDayLow", "chartPreviousClose", "regularMarketTime")})
        ts = j["timestamp"]; q = j["indicators"]["quote"][0]
        print("bars:", len(ts), "last:", dt.datetime.fromtimestamp(ts[-1], IST).isoformat(), "close", q["close"][-1])
        if "1d" in label:
            for t, o, h, l, c in list(zip(ts, q["open"], q["high"], q["low"], q["close"]))[-4:]:
                print("  ", dt.datetime.fromtimestamp(t, IST).isoformat(), o, h, l, c)
    except Exception as e:
        print("   ERROR", type(e).__name__, str(e)[:200])
