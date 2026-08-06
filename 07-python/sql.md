# 08 - SQL Essentials

Some quant/PM assessments include a SQL component, especially for roles touching
portfolio or trade data. Know these cold.

## Must-know

- `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY` — full clause order
  and execution order (they're different — know that `WHERE` filters before
  grouping, `HAVING` filters after)
- `JOIN` types: `INNER`, `LEFT`, `RIGHT`, `FULL OUTER` — know exactly what rows
  each returns with a simple two-table example
- Window functions: `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `LAG()`, `LEAD()`,
  `OVER (PARTITION BY ... ORDER BY ...)` — these come up in finance-flavored SQL
  problems (e.g. "get each trader's most recent trade" or "compute day-over-day
  price change")
- Aggregate functions: `SUM`, `AVG`, `COUNT`, `MIN`, `MAX`, and using them with
  `GROUP BY`
- Subqueries vs CTEs (`WITH ... AS`) — CTEs are usually cleaner and preferred for
  readability in an interview setting

## Finance-flavored practice problems

1. Given a `trades` table (trade_id, ticker, price, size, timestamp), find the
   VWAP per ticker.
2. Given a `prices` table (ticker, date, close_price), compute the daily return
   for each ticker using `LAG()`.
3. Find each trader's largest single trade using `RANK()` or a subquery with `MAX`.
4. Given `portfolio_holdings` (fund_id, ticker, shares) and `prices` (ticker, price),
   compute total market value per fund with a `JOIN`.
5. Find tickers where the price dropped more than 5% day-over-day at any point in
   the dataset.

## Common traps

- Forgetting `GROUP BY` must include every non-aggregated selected column
  (in strict SQL dialects)
- Using `WHERE` when you mean `HAVING` (filtering on an aggregate result)
- NULL handling: `NULL != NULL`, use `IS NULL` / `IS NOT NULL`, and remember
  aggregate functions generally ignore NULLs silently
