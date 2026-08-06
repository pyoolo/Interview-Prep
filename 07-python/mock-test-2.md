# Mock Test 2 — 45 minutes, timed

## Problem 1 (10 min) — Easy
Given a list of order book snapshots, each a dict `{"bids": [(price, size), ...],
"asks": [(price, size), ...]}` sorted best-to-worst, write a function that returns
the mid price and the spread for each snapshot.

## Problem 2 (15 min) — Medium
Implement a simple matching engine: given a sequence of limit orders (side,
price, size), maintain a bid heap and ask heap. Whenever a new order crosses the
best opposing price, match as much size as possible (partial fills allowed) and
report the resulting trades.

## Problem 3 (10 min) — Medium
Given a pandas DataFrame of tick data (columns: timestamp, price, size), resample
it into 1-minute OHLCV (open, high, low, close, volume) bars.

## Problem 4 (10 min) — Probability, no code
A market maker quotes with a 2-tick spread. Historically, 40% of trades that hit
their quote are from informed traders (who are right on average) and 60% are
uninformed (random direction). If being adversely selected costs the market maker
1 tick of expected value and uninformed flow earns them the full spread, what's
the market maker's expected P&L per trade? Should they widen the spread? Talk
through your reasoning.

---

## Self-grading checklist

Same as mock test 1 — plus for Problem 4, could you set up the expected value
equation cleanly without hesitation?
