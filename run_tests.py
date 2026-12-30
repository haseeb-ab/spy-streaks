import numpy as np
import pandas as pd
from streak_counter import count_streaks, count_long_streaks

def load_days(path):
    # read the csv, get returns, drop zero days, return the list of 1s and 0s

    df = pd.read_csv(path,index_col='Date', parse_dates=['Date'])
    df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
    df = df.dropna()
    # removed the # days where the return was 0 because that is neither an up nor a down.
    #  it's under 1% of the data, and flat days are now skipped instead of breaking streaks
    df = df[df["return"] != 0]
    df["up"] = (df["return"]>0).astype(int)
    days = df["up"].tolist()
    return days

def run_tests(name, days):
    # count streaks, shuffle 10,000 times, print the results

    streaks = count_streaks(days)
    rng = np.random.default_rng(42)
    shuffled_counts = []
    long_streaks = count_long_streaks(streaks,5)
    shuffled_long_streaks=[]

    for _ in range(10000):
        shuffled_days = rng.permutation(days).tolist()
        shuffled_streaks = count_streaks(shuffled_days)
        shuffled_counts.append(len(shuffled_streaks))
        shuffled_long_streaks.append(count_long_streaks(shuffled_streaks,5))
    print("\n\n---tests for " + name + " ---")
    print("\nOriginal streaks:", len(streaks))
    print("Shuffled streaks max (10000 runs): ", max(shuffled_counts))
    print("Shuffled streaks min (10000 runs): ", min(shuffled_counts))
    print("Shuffled streaks mean (10000 runs): ", sum(shuffled_counts)/len(shuffled_counts))

    print("\nOriginal long streaks count:", long_streaks)
    print("Shuffled long streaks count max (10000 runs)", max(shuffled_long_streaks))
    print("Shuffled long streaks count min (10000 runs)", min(shuffled_long_streaks))
    print("Shuffled long streaks count mean (10000 runs)", sum(shuffled_long_streaks)/len(shuffled_long_streaks))




    shuffled_counts = np.array(shuffled_counts)
    average_shuffled_counts = shuffled_counts.mean()
    gap = abs(len(streaks)-average_shuffled_counts)
    print("\nGap:", gap)
    shuffled_gap = np.abs(shuffled_counts - average_shuffled_counts)
    p_value = (shuffled_gap >= gap).mean()
    print("P-value:", p_value)

    shuffled_long_streaks=np.array(shuffled_long_streaks)
    average_shuffled_long_streaks = shuffled_long_streaks.mean()
    long_streaks_gap = abs(long_streaks - average_shuffled_long_streaks)
    print("\nLong streaks gap:", long_streaks_gap)
    shuffled_long_streaks_gap = np.abs(shuffled_long_streaks - average_shuffled_long_streaks)
    long_streaks_p_value = (shuffled_long_streaks_gap >= long_streaks_gap).mean()
    print("Long streaks p-value:", long_streaks_p_value)

    switching_rate=(len(streaks)-1)/(len(days)-1)
    shuffled_rate = (average_shuffled_counts - 1) / (len(days) - 1)
    print(f"\nSwitching rate: {switching_rate:.1%} (shuffled average: {shuffled_rate:.1%})")


if __name__ == "__main__":
    run_tests("SPY", load_days("data/spy.csv"))
    run_tests("Bitcoin", load_days("data/btc.csv"))
    run_tests("Gold", load_days("data/gold.csv"))