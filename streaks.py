import pandas as pd


df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])

print(df.head())
