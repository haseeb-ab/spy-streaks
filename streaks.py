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

print(f"Up days: {df["up"].sum()}")
print(f"down days: {len(df)-df["up"].sum()}")
p= df["up"].mean()
print(f"p: {p:.2%}")

streaks = count_streaks(df["up"].tolist())
total =longest_up=longest_down=0

up_counts = {
}
down_counts={
}

for streak in streaks:
    if streak[0]==0:
        down_counts[streak[1]]=down_counts.get(streak[1],0)+1
    else:
         up_counts[streak[1]]=up_counts.get(streak[1],0)+1

for streak in streaks:
    total+= streak[1]
   
    if streak[1]> longest_up and streak[0]==1:
        longest_up=streak[1]
    elif streak[1]>longest_down and streak[0]==0:
        longest_down=streak[1]

print(f"Total days: {total}")
print(f"longest streak of up: {longest_up}")
print(f"longest streak of down: {longest_down}")
num_up = sum(up_counts.values())
num_down = sum(down_counts.values())
print("Length   Up   Down  expected up    expected down")
for k in range(1, longest_up + 1):
    expected_up = num_up*(p)**(k-1)*(1-p)
    expected_down = num_down*(1-p)**(k-1)*(p)
    print(f"{k:>6} {up_counts.get(k, 0):>4} {down_counts.get(k, 0):>6} {expected_up:>10} {expected_down:>10}")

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

