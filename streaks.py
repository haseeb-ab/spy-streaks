import pandas as pd
import matplotlib.pyplot as plt
from streak_counter import count_streaks, count_long_streaks
import numpy as np

# --- Load data ---

df = pd.read_csv('data/spy.csv',index_col='Date', parse_dates=['Date'])
df["return"] = (df["Close"]-df["Close"].shift(1))/df["Close"].shift(1)
df = df.dropna()
# removed the 62 days where the return was 0 because that is neither an up nor a down.
#  it's under 1% of the data, and flat days are now skipped instead of breaking streaks
df = df[df["return"] != 0]
df["up"] = (df["return"]>0).astype(int)

print(f"Up days: {df["up"].sum()}")
print(f"down days: {len(df)-df["up"].sum()}")
p= df["up"].mean()
print(f"p: {p:.2%}")

# --- Count streaks ---
days = df["up"].tolist()

streaks = count_streaks(days)
total =longest_up=longest_down=0

up_counts = {}
down_counts={}
for streak in streaks:
    if streak[0]==0:
        down_counts[streak[1]]=down_counts.get(streak[1],0)+1
    else:
        up_counts[streak[1]]=up_counts.get(streak[1],0)+1
    
    total+= streak[1]
    if streak[1]> longest_up and streak[0]==1:
        longest_up=streak[1]
    elif streak[1]>longest_down and streak[0]==0:
        longest_down=streak[1]

print(f"Total days: {total}")
print(f"longest streak of up: {longest_up}")
print(f"longest streak of down: {longest_down}")

# --- Actual vs expected table ---

num_up = sum(up_counts.values())
num_down = sum(down_counts.values())
expected_ups = []
expected_downs = []
print("Length   Up   Down  expected up    expected down")
for k in range(1, longest_up + 1):
# P(up streak lasts exactly k days) = p^(k-1) * (1-p)
# k-1 because day 1 is already up; (1-p) is the down day that ends it
# times num_up to turn the chance into a number of streaks
    expected_up = num_up*(p)**(k-1)*(1-p)
    expected_ups.append(expected_up)
# down streaks swap them: (1-p) continues the streak and p ends it
    expected_down = num_down*(1-p)**(k-1)*(p)
    expected_downs.append(expected_down)

    print(f"{k:>6} {up_counts.get(k, 0):>4} {down_counts.get(k, 0):>6} {expected_up:>10.0f} {expected_down:>10.0f}")


# --- Shuffle test ---
rng = np.random.default_rng(42)
shuffled_counts = []

long_streaks = count_long_streaks(streaks,5)
shuffled_long_streaks=[]

for _ in range(10000):
    shuffled_days = rng.permutation(days).tolist()
    shuffled_streaks = count_streaks(shuffled_days)
    shuffled_counts.append(len(shuffled_streaks))
    shuffled_long_streaks.append(count_long_streaks(shuffled_streaks,5))

print("Original streaks:", len(streaks))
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


# --- Plots ---

plt.figure(figsize=(10,5))
plt.plot(df.index, df["Close"])
plt.title("SPY Daily Closing Price, 1993-2026 (log scale)")
plt.xlabel("Date since 1993")
plt.ylabel("Price (USD)")
plt.grid(True)
plt.yscale("log")
plt.savefig("plots/spy_close.png", dpi=150, bbox_inches = "tight")
plt.show()


# plotting actual vs expected streak counts
lengths = list(range(1, longest_up + 1))
actual_ups = [up_counts.get(k, 0) for k in lengths]
actual_downs = [down_counts.get(k, 0) for k in lengths]

fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

axes[0].bar(lengths, actual_ups, color="lightgreen", label="Actual")
axes[0].plot(lengths, expected_ups, "o-", color="black", label="Expected if independent")
axes[0].set_title("Up streaks")

axes[1].bar(lengths, actual_downs, color="salmon", label="Actual")
axes[1].plot(lengths, expected_downs, "o-", color="black", label="Expected if independent")
axes[1].set_title("Down streaks")

for ax in axes:
    ax.set_xlabel("Streak length (days)")
    ax.set_ylabel("Number of streaks")
    ax.legend()

plt.savefig("plots/streak_counts.png", dpi=150, bbox_inches="tight")
plt.show()