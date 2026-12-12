# Valuation downloads (NSE Indices)

Drop CSV exports from niftyindices.com here; the Data Runner merges them into `../pe_history.csv`.

1. Open https://www.niftyindices.com/reports/historical-data
2. Choose **P/E, P/B & Div Yield**, index **NIFTY 50**.
3. Pick a date range (the site allows about one year per download; repeat for earlier years, going back as far as you like, e.g. 2007 onward).
4. Download the CSV and save it here, any file name ending in `.csv`.
5. Commit. Re-running is safe; duplicates are merged by date.

Note: NSE changed the index P/E from standalone to consolidated earnings on 2021-03-31. The site handles the break itself; the
analysis shows percentiles on both the whole record and the post-break basis.
