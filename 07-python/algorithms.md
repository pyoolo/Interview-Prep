# 04 - Algorithms

Goal: recognize the pattern within the first minute of reading the problem. Most
assessment problems are a thin disguise over one of ~8 classic patterns.

## The patterns to know cold

### 1. Two pointers
Used for: sorted array problems, palindrome checks, pair-sum problems.
```
Given a sorted array, find two numbers that sum to target — use pointers from
both ends, move based on comparison to target.
```

### 2. Sliding window
Used for: subarray/substring problems with a size or sum constraint.
```
Find the maximum sum subarray of size k.
Find the longest substring without repeating characters.
```

### 3. Binary search
Used for: search in sorted data, or "search on the answer" problems (minimize/
maximize some value subject to a feasibility check).
```
Given a sorted array of trade timestamps, find the first index >= a given time.
"Search on the answer" pattern: binary search over possible answer values,
checking feasibility at each midpoint — this comes up in optimization-flavored
quant problems (e.g., minimum capital needed to execute a strategy).
```

### 4. Recursion / backtracking
Used for: generating combinations, permutations, subsets.

### 5. Dynamic programming (basics only — full DP is rare in quant screens but
   simple 1D DP shows up)
```
Classic: max subarray sum (Kadane's algorithm) — extremely common, know it cold.
Fibonacci with memoization — understand top-down vs bottom-up.
Coin change / knapsack basics — less common but worth knowing conceptually.
```

### 6. Sorting-based problems
Know when a sort transforms an O(n^2) problem into O(n log n). Many problems
that look like brute force become trivial after sorting first.

### 7. Hash map for O(1) lookup
Any "have I seen this before" or "find the complement" problem — reach for a
set/dict before anything else. This alone solves a huge fraction of "easy" problems
optimally.

### 8. Greedy
Used for: interval scheduling, "maximize/minimize with local optimal choice"
problems. Classic: given a list of trade opportunities each with a start/end and
profit, select the maximum non-overlapping set (interval scheduling).

## Practice problems (mix of general + trading-flavored)

1. Kadane's algorithm: max subarray sum. Then adapt it to "max profit from a
   single buy/sell of a stock given a price history" (this is Kadane's in disguise).
2. Best time to buy/sell stock with at most 2 transactions.
3. Given intervals representing order execution windows, merge overlapping intervals.
4. Given a stream of trade prices, find the maximum profit if you can buy once and
   sell once (single pass, O(n), track running min).
5. Binary search on the answer: given a list of daily P&L, find the minimum
   starting capital so that cumulative capital never goes negative.
6. Two-sum on trade prices: given a target spread, find two trades whose price
   difference equals the target.
7. Longest increasing subsequence — conceptually know it even if you don't code
   the O(n log n) version from memory. Understand what it represents (e.g. longest
   run of a strategy's improving performance).
8. Merge k sorted lists (heap-based) — reframe as "merge k sorted streams of trade
   timestamps from different venues into one global order."

## What graders actually check

- Correctness on edge cases (empty input, single element, all identical values,
  negative numbers).
- Time complexity — brute force O(n^2) solutions often pass small test cases but
  fail on the large ones with a timeout. Always ask yourself: what happens at n = 10^6?
- Clean variable naming and no unnecessary complexity — signals you actually
  understand the solution, not pattern-matched it.
