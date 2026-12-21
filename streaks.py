import pandas as pd


df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])


if(pd.Timestamp.today().normalize()==df.index[-1]):
    df= df.iloc[:-1]

df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
df = df.dropna()
print(df.head())
print(df.tail())
