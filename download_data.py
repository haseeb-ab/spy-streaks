import yfinance as yf
import pandas as pd

df = yf.download("SPY", start="1993-01-29", end="2026-12-24", auto_adjust=True)
# When we download the data we don't want to be using data from today because today hasn't finished yet.
if(pd.Timestamp.today().normalize()==df.index[-1]):
    df= df.iloc[:-1]
# Newer yfinance versions give columns two-level names; this flattens them
if hasattr(df.columns, "levels"):
    df.columns = df.columns.get_level_values(0)

df.to_csv("data/spy.csv")
print(df.head())
print(df.tail())
print("Rows:", len(df))