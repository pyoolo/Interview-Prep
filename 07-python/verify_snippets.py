"""Every snippet that appears in the Python guides. Run to verify correctness."""
import numpy as np, pandas as pd
from collections import deque, Counter
import heapq, bisect, itertools, math

# ---- 1. rolling max: monotonic deque, O(n) ----
def rolling_max(a, k):
    out, dq = [], deque()
    for i, x in enumerate(a):
        while dq and a[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] == i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(a[dq[0]])
    return out
assert rolling_max([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]

# ---- 2. max drawdown, single pass ----
def max_drawdown(prices):
    peak, mdd = prices[0], 0.0
    for p in prices:
        peak = max(peak, p)
        mdd = min(mdd, p / peak - 1.0)
    return mdd
assert abs(max_drawdown([100,120,90,150,75]) - (-0.5)) < 1e-12

# ---- 3. VWAP ----
def vwap(px, sz):
    px, sz = np.asarray(px, float), np.asarray(sz, float)
    return float((px * sz).sum() / sz.sum())
assert abs(vwap([10,11,12],[100,200,700]) - 11.6) < 1e-9

# ---- 4. order book: best bid/ask with heaps ----
class Book:
    def __init__(self):
        self.bids, self.asks = [], []       # max-heap via negation, min-heap
    def add_bid(self, p, q): heapq.heappush(self.bids, (-p, q))
    def add_ask(self, p, q): heapq.heappush(self.asks, (p, q))
    def best_bid(self): return -self.bids[0][0] if self.bids else None
    def best_ask(self): return self.asks[0][0] if self.asks else None
    def spread(self):
        b, a = self.best_bid(), self.best_ask()
        return None if b is None or a is None else a - b
bk = Book()
for p,q in [(99.98,50),(99.99,100),(99.97,200)]: bk.add_bid(p,q)
for p,q in [(100.02,80),(100.01,60)]: bk.add_ask(p,q)
assert bk.best_bid() == 99.99 and bk.best_ask() == 100.01
assert abs(bk.spread() - 0.02) < 1e-9

# ---- 5. two sum ----
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None
assert two_sum([2,7,11,15], 9) == (0,1)

# ---- 6. binary search on answer: sqrt to tolerance ----
def isqrt_float(x, tol=1e-10):
    lo, hi = 0.0, max(1.0, x)
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if mid * mid < x: lo = mid
        else: hi = mid
    return (lo + hi) / 2
assert abs(isqrt_float(2) - math.sqrt(2)) < 1e-8

# ---- 7. expected value by simulation vs exact ----
def expected_rolls_to_see_all_faces(n=6):
    return n * sum(1.0/k for k in range(1, n+1))
assert abs(expected_rolls_to_see_all_faces(6) - 14.7) < 0.01

# ---- 8. pandas: returns, rolling vol, drawdown series ----
idx = pd.date_range("2024-01-01", periods=10, freq="D")
px = pd.Series([100,101,99,103,102,105,104,108,107,110], index=idx, dtype=float)
ret = np.log(px).diff()
vol = ret.rolling(5).std() * np.sqrt(252)
dd = px / px.cummax() - 1
assert dd.min() < 0 and dd.max() == 0.0
assert ret.isna().sum() == 1

# ---- 9. groupby aggregation ----
trades = pd.DataFrame({
    "symbol": ["AAA","BBB","AAA","BBB","AAA"],
    "price":  [10.0, 20.0, 10.5, 19.5, 10.2],
    "size":   [100, 200, 150, 50, 250],
})
agg = trades.assign(notional=lambda d: d["price"]*d["size"]).groupby("symbol").agg(
    total_size=("size","sum"), vwap=("notional","sum"))
agg["vwap"] = agg["vwap"] / agg["total_size"]
assert abs(agg.loc["AAA","vwap"] - (10*100+10.5*150+10.2*250)/500) < 1e-9

# ---- 10. numpy vectorisation: pairwise correlation ----
rng = np.random.default_rng(0)
R = rng.normal(size=(500, 4))
C = np.corrcoef(R, rowvar=False)
assert C.shape == (4,4) and abs(C[0,0]-1) < 1e-12

# ---- 11. Kelly ----
def kelly(p, b): return (p*b - (1-p)) / b
assert abs(kelly(0.6, 1.0) - 0.2) < 1e-12

# ---- 12. Black-Scholes with math only ----
def norm_cdf(x): return 0.5 * math.erfc(-x / math.sqrt(2))
def bs_call(S, K, r, sigma, T):
    d1 = (math.log(S/K) + (r + sigma**2/2)*T) / (sigma*math.sqrt(T))
    d2 = d1 - sigma*math.sqrt(T)
    return S*norm_cdf(d1) - K*math.exp(-r*T)*norm_cdf(d2)
assert abs(bs_call(100,100,0.02,0.25,1) - 10.870558) < 1e-4

# ---- 13. sliding window sum, O(n) ----
def max_subarray_sum_k(a, k):
    s = sum(a[:k]); best = s
    for i in range(k, len(a)):
        s += a[i] - a[i-k]
        best = max(best, s)
    return best
assert max_subarray_sum_k([1,-2,3,4,-1,2], 3) == 6

# ---- 14. Counter / top-k ----
def top_k_symbols(symbols, k):
    return [s for s, _ in Counter(symbols).most_common(k)]
assert top_k_symbols(["A","B","A","C","A","B"], 2) == ["A","B"]

print("ALL SNIPPETS PASS")
