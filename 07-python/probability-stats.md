# 05 - Probability, Stats & Brainteasers

Goal: mental speed. This section is drilled differently from the others — you should
practice these daily, out loud or on paper, without a calculator, for at least a
week before any assessment or interview.

## Core probability you must be instant on

- Expected value: E[X] = sum(x * P(x))
- Variance: Var(X) = E[X^2] - E[X]^2
- Conditional probability and Bayes' theorem — practice until you can set up the
  formula without hesitation: P(A|B) = P(B|A)P(A) / P(B)
- Combinatorics: permutations `nPr = n!/(n-r)!`, combinations `nCr = n!/(r!(n-r)!)`
- Geometric distribution: expected number of trials until first success = 1/p
- Binomial distribution: mean = np, variance = np(1-p)
- Normal distribution: 68-95-99.7 rule, know standard deviations by heart
- Law of large numbers vs Central Limit Theorem — conceptual difference, gets
  asked directly sometimes

## Mental math speed drills

Practice these daily without a calculator:
- Multiplying two 2-digit numbers quickly (e.g. 47 x 63)
- Percentages of large numbers (e.g. 17% of 8400)
- Quick square roots / approximations
- Converting fractions to decimals and back on the fly (7/8, 5/6, 3/7...)
- Compounding: quick estimate of (1+r)^n for small r using the approximation
  n*r for small r (and know when this approximation breaks down)

## Classic brainteasers (practice explaining your reasoning out loud, not just
the answer — that's what's actually being evaluated)

1. Expected number of coin flips to get two heads in a row.
2. You roll a fair die repeatedly. What's the expected number of rolls until you
   see a 6?
3. Two players alternately flip a coin, first to get heads wins. What's the
   probability the first player wins?
4. A biased coin has an unknown probability of heads. Design an experiment to
   simulate a fair coin flip using only this biased coin.
5. 100 prisoners and boxes problem (classic, look up if unfamiliar, but be able
   to reconstruct the logic, not just recite the answer).
6. Given a stock that goes up 10% or down 10% each day with equal probability,
   what is the expected value after two days? What about the median? (Test:
   do you understand that expected value and "most likely outcome" diverge
   under multiplicative/geometric processes — this is a favorite among trading
   firms because it tests understanding of volatility drag.)
7. You're offered a bet: pay $1 to play, flip a coin, if heads you get $3, if
   tails you get $0. Is this a good bet? What's the expected value? Would you
   take it if you could only play once versus 1000 times? (Tests understanding
   of variance / Kelly criterion intuition, not just EV.)
8. Monty Hall problem — know the intuition, not just memorized "always switch."
9. Estimate: how many piano tuners are there in Chicago? (Fermi estimation —
   the answer matters less than showing structured reasoning.)

## Market-making flavored probability

- If a market maker quotes a two-sided price with a spread, and adverse selection
  means informed traders only hit one side, how does expected P&L per quote
  depend on spread width vs fill probability? (Conceptual — no formula needed,
  but understand the tradeoff.)
- Given a fair coin flip game where you must decide your bet size as a fraction
  of bankroll each round, understand qualitatively why the Kelly criterion
  maximizes long-run geometric growth rather than simple expected value per round.

## How to practice this section

- Set a timer for 60 seconds per mental math question, gradually push to 30 seconds.
- For brainteasers, practice explaining your reasoning as if in an interview —
  interviewers grade the process, not just the final number.
- Do NOT look up answers immediately when stuck. Sit with the problem for at
  least 5-10 minutes; this struggle is what builds pattern recognition for the
  real assessment.
