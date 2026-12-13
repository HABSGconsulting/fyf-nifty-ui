"""Read-only probe: which Yahoo tickers carry NIFTY Midcap and Smallcap history? Prints rows and date range. Writes nothing."""
import yfinance as yf

CANDIDATES = ["^NSEMDCP50", "NIFTY_MIDCAP_100.NS", "^CNXMIDCAP", "NIFTYMIDCAP150.NS", "NIFTY_MIDCAP_150.NS",
              "^CNXSC", "NIFTY_SMLCAP_100.NS", "^CNXSMALLCAP", "NIFTYSMLCAP250.NS", "NIFTY_SMLCAP_250.NS", "^NSMIDCP", "^NSEI"]
for t in CANDIDATES:
    try:
        df = yf.Ticker(t).history(period="max", interval="1d", auto_adjust=True)
        c = df["Close"].dropna() if df is not None and not df.empty else []
        if len(c):
            print(f"{t:22} rows={len(c):5} {c.index[0].date()} .. {c.index[-1].date()} last={c.iloc[-1]:.2f}")
        else:
            print(f"{t:22} no data")
    except Exception as e:
        print(f"{t:22} error {type(e).__name__}")
