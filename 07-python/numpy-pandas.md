# 03 - NumPy & Pandas

Goal: think in vectors, not loops. Every time you write a `for` loop over a NumPy
array or pandas Series/DataFrame in an assessment, that's a red flag to the grader
and it will also be too slow to pass time-limited test cases.

## NumPy essentials

### Vectorized thinking
```python
# BAD (loop)
result = []
for x in arr:
    result.append(x * 2 if x > 0 else 0)

# GOOD (vectorized)
result = np.where(arr > 0, arr * 2, 0)
```

### Must-know functions
- `np.array`, `np.zeros`, `np.ones`, `np.arange`, `np.linspace`
- `np.where(condition, x, y)` — conditional vectorized logic, used constantly
- Boolean masking: `arr[arr > 0]`
- `np.cumsum`, `np.cumprod` — for cumulative returns, running P&L
- `np.diff` — for period-over-period changes (e.g., price changes)
- Broadcasting rules: know why `(3,) + (3,1)` gives `(3,3)`, this trips people up
- `np.percentile`, `np.std`, `np.mean`, axis parameter (`axis=0` vs `axis=1`)
- `np.dot`, matrix multiplication `@`

### Practice
1. Given an array of daily returns, compute cumulative return without a loop.
2. Given an array of prices, compute log returns vectorized: `np.diff(np.log(prices))`.
3. Given a 2D array of asset returns (rows = days, cols = assets), compute the
   covariance matrix using `np.cov` and manually via matrix operations.
4. Implement a rolling window standard deviation without pandas, using only NumPy
   (stride tricks or a loop over windows — know both approaches).

## Pandas essentials

### Must-know operations
- `df.groupby('col').agg(...)` — the single most tested pandas pattern
- `df.merge()` vs `df.join()` vs `pd.concat()` — know when to use each
- `df.pivot_table()` for reshaping
- `.rolling(window).mean()`, `.rolling(window).std()` — for moving averages/vol
- `.shift()` — for lagged values, computing returns
- `.resample()` — for time series downsampling (daily to weekly, etc.)
- Boolean indexing: `df[df['price'] > 100]`
- `.apply()` vs vectorized operations — know apply is a last resort, slower
- Handling missing data: `.fillna()`, `.dropna()`, `.isna()`

### Finance-flavored practice problems
1. Given a DataFrame of daily stock prices (columns = tickers), compute daily returns.
2. Compute a 20-day rolling volatility (annualized) for each ticker.
3. Given trade-level data (timestamp, ticker, price, size), compute VWAP per ticker
   per day.
4. Given a DataFrame of bid/ask quotes, compute the bid-ask spread and the mid price.
5. Given a DataFrame with a datetime index, resample to get OHLC (open-high-low-close)
   bars from tick data — this is a classic market-making style question.
6. Merge two DataFrames — one with trade prices, one with reference/benchmark
   prices — and compute tracking error, without introducing look-ahead bias
   (careful with merge_asof for time-series joins — know `pd.merge_asof`).

## Common traps
- Chained indexing (`df[df.a > 0]['b'] = 1`) triggers `SettingWithCopyWarning` and
  may silently fail — use `.loc[]` instead.
- Not resetting index after groupby/filter operations when it's later assumed to be
  sequential.
- Confusing `axis=0` (down rows, i.e. per-column stat) with `axis=1` (across columns,
  per-row stat).
- Using `.iterrows()` — almost never the right answer, it's extremely slow. If you
  find yourself reaching for it, there's a vectorized way to do it.
