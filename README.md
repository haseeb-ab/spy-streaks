# Are Stock Market Streaks Random?

**Status:** in progress. The SPY tests are finished, and other assets are next.

Testing whether SPY's daily up/down streaks behave like random coin flips, or whether the market has "memory."

## Method

I marked each trading day from January 1993 to December 23, 2026 as up or down, leaving out 62 days when the price didn't change. That gave 8,471 days.

I then shuffled the order of those days 10,000 times. Shuffling keeps the same number of up and down days but removes any pattern in their order, so it shows what streaks look like from chance alone.

## Results so far

| Test | SPY | Shuffled average | p-value |
|---|---|---|---|
| Total streaks | 4,295 | 4,204 | 0.045 |
| Streaks of 5+ days | 240 | 274.5 | 0.012 |

SPY switches direction slightly more often than chance predicts, and it has about 13% fewer long streaks. This is some evidence that the order of up and down days isn't completely random.

## Limitations

- The two tests are related: more streaks leaves fewer days for long ones, so they don't count as two separate pieces of evidence.
- I've only tested SPY, so the pattern may not hold for other assets.
- I only looked at direction, not the size of each move.
- This doesn't show that the pattern could be traded for a profit.

## How to run

1. Install the libraries: `pip install pandas numpy matplotlib yfinance`
2. Create a folder called `data`
3. Run `download_data.py`, then `streaks.py`

## Next

Run both tests on another asset, then compare calm and volatile years.