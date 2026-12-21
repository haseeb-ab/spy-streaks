import yfinance as yf

# SPY started trading in January 1993
df = yf.download("SPY", start="1993-01-29", auto_adjust=True)

# Newer yfinance versions give columns two-level names; this flattens them
if hasattr(df.columns, "levels"):
    df.columns = df.columns.get_level_values(0)

df.to_csv("data/spy.csv")
print(df.head())
print(df.tail())
print("Rows:", len(df))