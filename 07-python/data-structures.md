# 02 - Data Structures

Goal: recognize instantly which structure fits a problem. This recognition speed is
what separates a 10-minute solve from a 40-minute one.

## Decision cheat sheet

| If the problem needs... | Use |
|---|---|
| Fast lookup by key | `dict` |
| Unique elements, fast membership test | `set` |
| Order matters, duplicates ok | `list` |
| Add/remove from both ends fast | `collections.deque` |
| Always access the min/max efficiently | `heapq` |
| LIFO (last in first out) | `list` used as stack (`.append`/`.pop`) |
| FIFO (first in first out) | `collections.deque` (`.append`/`.popleft`) |
| Counting frequency | `collections.Counter` |
| Grouping by key | `collections.defaultdict(list)` |
| Sliding window / running order stats | `heapq` or two heaps (min+max) for medians |

## Core structures to know

### Stack
```python
stack = []
stack.append(x)   # push
stack.pop()        # pop
```
Used for: parentheses matching, expression evaluation, "next greater element" problems,
undo-history style problems.

### Queue / Deque
```python
from collections import deque
q = deque()
q.append(x)      # add right
q.popleft()       # remove left
```
Used for: BFS, sliding window problems, order book style FIFO matching.

### Heap (priority queue)
```python
import heapq
heap = []
heapq.heappush(heap, x)
heapq.heappop(heap)          # smallest element
# for a max-heap, push negative values
```
Used for: "find k largest/smallest", running median, merge k sorted lists, top-k
trade sizes — this shows up a lot in market-making style problems (best bid/offer
tracking, order book top-of-book logic).

### Two heaps for running median
Classic pattern: maintain a max-heap for the lower half and a min-heap for the
upper half of a stream of numbers. Asked often in a data-stream/pricing context
("maintain the running median of trade prices as they arrive").

## Practice problems

1. Implement a stack-based solution to validate matching brackets.
2. Given a stream of numbers, maintain and return the running median after each insert.
3. Given a list of trade sizes, find the k largest trades using a heap (not sorting
   the whole list — that's the naive solution, the interviewer wants O(n log k)).
4. Implement a simple LRU cache using a dict + doubly linked list (or `OrderedDict`
   as a shortcut, but know how to do it without).
5. Simulate a basic limit order book: maintain sorted bids (max-heap) and asks
   (min-heap), match orders when bid >= ask.
6. Sliding window maximum: given an array and window size k, return the max of
   each window efficiently (use a deque, not brute force).

## Time complexity you must know cold

- List append: O(1) amortized. List insert at index 0: O(n).
- Dict/set lookup: O(1) average.
- Heap push/pop: O(log n).
- Sorting: O(n log n).
- If you're not sure of a structure's complexity, say so out loud in the interview —
  guessing confidently and wrong is worse than admitting uncertainty.
