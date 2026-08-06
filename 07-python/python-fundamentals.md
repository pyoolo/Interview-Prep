# 01 - Python Fundamentals

Goal: write correct Python fast, without looking things up. Assessments are timed;
you should never pause to remember syntax.

## Must-know cold

### String operations
- Slicing: `s[::-1]` (reverse), `s[1:-1]`, `s[::2]`
- `.split()`, `.join()`, `.strip()`, `.replace()`, `.find()` vs `.index()`
- f-strings: `f"{value:.2f}"` for formatting — you WILL need this for numeric output
- `str.isdigit()`, `str.isalpha()`, `ord()`, `chr()`

### List operations
- Comprehensions: `[x**2 for x in range(10) if x % 2 == 0]`
- `sorted(lst, key=lambda x: x[1], reverse=True)` — sorting by custom key is asked constantly
- `enumerate()`, `zip()` — know these cold, they come up in almost every problem
- `lst[::-1]`, slicing with negative indices
- `.append()` vs `.extend()` vs `+`

### Dict operations
- `dict.get(key, default)` to avoid KeyErrors
- `collections.defaultdict(int)` / `defaultdict(list)` — huge time saver, use it by default
  for counting/grouping problems
- `collections.Counter(iterable)` — for frequency problems, always faster than manual loops
- Dict comprehensions: `{k: v for k, v in items}`

### Functions and scope
- `*args`, `**kwargs`
- Default mutable arguments are a classic gotcha: never do `def f(x, lst=[])`
- Lambda functions, `map()`, `filter()`

### Common gotchas (these get asked as "what's wrong with this code" questions)
- Integer division `//` vs float division `/`
- Mutable default arguments
- Late binding closures in loops (`[lambda: i for i in range(5)]` all return 4)
- Shallow vs deep copy (`list.copy()` vs `copy.deepcopy()`)
- `is` vs `==`
- Floating point comparison (`0.1 + 0.2 != 0.3`)

## Practice problems (no solutions given — solve, then verify output yourself)

1. Reverse a string without using `[::-1]` or built-in reverse.
2. Given a list of trade prices, return the second largest unique value.
3. Write a function that checks if two strings are anagrams, in under 5 lines.
4. Given a list of (ticker, price) tuples, group into a dict of ticker -> list of prices.
5. Find the first non-repeating character in a string.
6. Flatten a nested list of arbitrary depth.
7. Implement `zip()` manually using a generator.
8. Given a string of parentheses, check if they are balanced (`()[]{}`), without using a
   stack library — use a plain list as your stack.

## Speed target

You should be able to solve problems 1-5 above in under 3 minutes each once you're
assessment-ready. If not, drill this section again before moving on.
