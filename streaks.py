import pandas as pd
import matplotlib.pyplot as plt
from streak_counter import count_streaks

df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])

df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
df = df.dropna()
# removed the 62 days where the return was 0 because that is neither an up nor a down.
#  it's under 1% of the data, and flat days are now skipped instead of breaking streaks

df = df[df["return"] != 0]
df["up"] = (df["return"]>0).astype(int)
streaks = count_streaks(df["up"].tolist())
print(streaks[:5])

print(df.head())
print(df.tail())

print(f"Up days: {df["up"].sum()}")
print(f"down days: {len(df)-df["up"].sum()}")
p= df["up"].mean()
print(f"p: {p:.2%}")

# plotting the data
plt.figure(figsize=(10,5))
plt.plot(df.index, df["Close"])
plt.title("SPY Daily Closing Price, 1993-2026 (log scale)")
plt.xlabel("Date since 1993")
plt.ylabel("Price (USD)")
plt.grid(True)
plt.yscale("log")
plt.savefig("plots/spy_close.png", dpi=150, bbox_inches = "tight")
plt.show()

