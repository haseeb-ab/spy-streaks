import yfinance as yf

END = "2026-12-24"  # not included, so the last day is Dec 23

def download(ticker, start, path):
    df = yf.download(ticker, start=start, end=END, auto_adjust=True)
    # Newer yfinance versions give columns two-level names; this flattens them
    if hasattr(df.columns, "levels"):
        df.columns = df.columns.get_level_values(0)
    df.to_csv(path)
    print(ticker, "rows:", len(df), "from", df.index[0].date(), "to", df.index[-1].date())

download("SPY", "1993-01-29", "data/spy.csv")
download("BTC-USD", "2014-09-17", "data/btc.csv")
download("GLD", "2004-11-18", "data/gold.csv")