# Mock Test 1 — 45 minutes, timed

Set a timer. Do not look anything up. Simulate real assessment conditions
(quiet, no AI tools, no notes beyond what's in your head).

## Problem 1 (10 min) — Easy
Given a list of trade prices for a single day, return the maximum profit
achievable from a single buy followed by a single sell (buy must happen
before sell). If no profit is possible, return 0.

Example: `[7, 1, 5, 3, 6, 4]` -> `5` (buy at 1, sell at 6)

## Problem 2 (10 min) — Easy/Medium
Given two lists of equal length representing bid prices and ask prices at
each time step, return the list of spreads (ask - bid) and identify the
time step with the minimum spread.

## Problem 3 (15 min) — Medium
You are given a stream of trades as (timestamp, price, size) tuples, not
necessarily sorted by timestamp. Compute the VWAP (volume-weighted average
price) over the whole stream, and also return the VWAP restricted to the
last N trades by timestamp.

## Problem 4 (10 min) — Medium
Given an array of integers representing daily P&L, find the length of the
longest streak of consecutive days with positive cumulative P&L (i.e. the
running sum stays positive throughout the streak).

---

## Self-grading checklist

- [ ] Did you handle empty input?
- [ ] Did you handle all-negative / all-zero cases?
- [ ] Is your solution better than O(n^2) where a linear or n log n solution exists?
- [ ] Did you use vectorized/idiomatic Python (no unnecessary manual loops
      where a comprehension or built-in would do)?
- [ ] Could you explain your solution out loud in under 60 seconds?
