import pandas as pd

df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])

df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
df = df.dropna()
# removed the 62 days where the return was 0 because that is neither an up nor a down.
#  it's under 1% of the data, and flat days are now skipped instead of breaking streaks

df = df[df["return"] != 0]
df["up"] = (df["return"]>0).astype(int)

print(df.head())
print(df.tail())

print(f"Up days: {df["up"].sum()}")
print(f"down days: {len(df)-df["up"].sum()}")
print(f"p: {df["up"].mean()}")