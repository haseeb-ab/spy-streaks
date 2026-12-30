# Are Stock Market Streaks Random?

**Status:** in progress. The SPY and Bitcoin tests are finished, and gold is next.

Testing whether daily up/down streaks behave like random coin flips, or whether the market has "memory."

## Method

I marked each day as up or down, leaving out days when the price didn't change. All data ends on December 23, 2026.

| Asset | Data starts | Days used | Unchanged days left out |
|---|---|---|---|
| SPY | January 1993 | 8,471 | 62 |
| Bitcoin | September 2014 | 4,479 | 1 |

I then shuffled the order of those days 10,000 times. Shuffling keeps the same number of up and down days but removes any pattern in their order, so it shows what streaks look like from chance alone.

The switching rate is how often the direction changes from one day to the next.

## Results so far

**Test 1: How often does the direction switch?** (based on the total number of streaks)

| Asset | Switching rate | Shuffled average | p-value |
|---|---|---|---|
| SPY | 50.7% | 49.6% | 0.045 |
| Bitcoin | 52.0% | 49.9% | 0.005 |

**Test 2: How many streaks last 5 or more days?**

| Asset | Streaks of 5+ days | Shuffled average | p-value |
|---|---|---|---|
| SPY | 240 | 274.5 | 0.012 |
| Bitcoin | 118 | 141.2 | 0.021 |

SPY switches direction slightly more often than chance predicts, and it has about 13% fewer long streaks. This is some evidence that the order of up and down days isn't completely random.

Bitcoin leans the same way, and its switching gap is about twice as big as SPY's. It also has about 16% fewer long streaks. This suggests that a day's direction is related to the day before's.

## Limitations

- The two tests are related: more switching naturally leads to fewer long streaks, so they don't count as two separate pieces of evidence.
- I can't say why this happens, because I didn't test who was buying or when.
- I've only tested two assets, so the pattern may not hold for others.
- Bitcoin trades on weekends and SPY doesn't, so their days aren't exactly comparable.
- I only looked at direction, not the size of each move.
- This doesn't show that the pattern could be traded for a profit.

## How to run

1. Install the libraries: `pip install pandas numpy matplotlib yfinance`
2. Create a folder called `data`
3. Run `download_data.py` to get the data
4. Run `run_tests.py` for the shuffle tests
5. Run `streaks.py` for the SPY table and plots

## Next

Run both tests on gold, then compare calm and volatile years.