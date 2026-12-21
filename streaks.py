import pandas as pd

df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])

if(pd.Timestamp.today().normalize()==df.index[-1]):
    df= df.iloc[:-1]

df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
df = df.dropna()
# removed the 62 days where the return was 0 because that is neither an up nor a down.
#  it's under 1% of the data, and flat days are now skipped instead of breaking streaks
df = df[df["return"] != 0]

df["up"] = (df["return"]>0).astype(int)

print(df.head())
print(df.tail())
print((df["return"]==0).sum())