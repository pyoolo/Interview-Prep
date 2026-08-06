# Mock Questions — Fixed Income Technical

Practice questions with model answers. Cover the answer, then check. Model
answers show the *level and structure* expected of a strong grad candidate —
reason out loud, pair the number with intuition. *Nothing here is investment
advice.*

---

**Q1. Why do bond prices fall when yields rise?**
A bond's price is the present value of fixed future cash flows. Discounting the
same cash flows at a higher rate gives a lower present value, so price falls. The
relationship is convex, not linear — which is why we also track convexity.

**Q2. What's the difference between Macaulay and modified duration?**
Macaulay duration is the cash-flow-weighted average time to receive the bond's
cash flows, in years. Modified duration converts that into a price sensitivity:
`Dmod = Dmac/(1+y/m)`, giving `ΔP/P ≈ −Dmod·Δy`. Macaulay answers "when do I get
paid, on average"; modified answers "how much does price move per unit yield".

**Q3. A bond has modified duration 6 and trades at 102. Rates rise 25bp.
Approximate price move?**
`ΔP/P ≈ −6 × 0.0025 = −1.5%`. New price ≈ 102 × (1 − 0.015) ≈ 100.5, before the
(small, positive) convexity correction that makes the true fall slightly less.

**Q4. What is DV01 and why do desks use it rather than duration?**
DV01 is the money P&L for a 1bp yield move: `Dmod × P × 0.0001`. Desks think in
dollars of risk and hedge in dollars, so DV01 is directly actionable — to hedge a
$7,000/bp position with a future worth $70/bp, you trade 100 contracts. Duration
is a percentage; DV01 is cash and scales with position size.

**Q5. What is convexity and when does it matter most?**
Convexity is the curvature the duration approximation misses — the second
derivative of price w.r.t. yield. It matters most for large yield moves and for
long-duration bonds, where the linear estimate is off. Positive convexity is
good for the holder: losses are dampened and gains amplified relative to the
straight-line estimate.

**Q6. What is negative convexity? Give an example.**
When price appreciation is capped as rates fall. Callable bonds and MBS are the
classic cases: as rates drop, the issuer calls or homeowners prepay and
refinance, so you don't get the full rally — you're implicitly short an option.

**Q7. Barbell vs bullet — if they have the same DV01, are they the same risk?**
No. Same total DV01 means the same first-order exposure to a *parallel* shift,
but a barbell (weight at short and long maturities) and a bullet (weight
concentrated at one maturity) have different key-rate profiles and different
convexity. The barbell typically has more convexity and different
steepener/flattener exposure. That's why desks track key-rate DV01s, not just
total DV01.

**Q8. What's a credit spread, and name a few measures.**
The extra yield over a risk-free benchmark compensating for credit, liquidity
and other risks. Measures: nominal spread (yield difference), Z-spread (constant
add-on to every zero-curve point that reprices the bond), OAS (Z-spread net of
embedded-option cost, so callables/MBS compare to bullets), and asset-swap
spread (over the float index when swapped to floating).

**Q9. What drives credit spreads wider or tighter?**
Issuer fundamentals (leverage, coverage, cash flow), ratings actions,
sector/macro themes, liquidity, and overall risk appetite. Widening = more
perceived risk or stress; tightening = risk-on. In stress episodes spreads gap
wider and liquidity thins, especially in HY.

**Q10. IG vs HY — what's the actual dividing line?**
The credit rating: below Baa3/BBB− is high yield. It's a common trap to say "HY
just yields more" — usually true, but a BBB bond can out-yield a BB one. The
classification is strictly by rating.

**Q11. Walk me through analysing a corporate bond.**
Characteristics (coupon, maturity, embedded options, seniority), then issuer
creditworthiness (leverage, interest coverage, FCF, business/sector), then
relative value: start from the benchmark government yield, add a spread for
credit/liquidity/seniority, and compare to similar bonds. Sanity-check with
scenario/spread and duration sensitivities.

**Q12. What does an inverted yield curve signal, and why isn't it a guarantee?**
Short rates above long rates often precedes recession, because it implies the
market expects the central bank to cut in future (weaker growth). It's a signal,
not a certainty — term premium and technical factors also shape the curve, and
the lead time to any recession is variable.

**Q13. What is bootstrapping a yield curve?**
Deriving the zero (spot) curve iteratively from liquid instruments — short-end
deposits/OIS, then futures/FRAs, then par swaps — solving for each successive
zero rate so every instrument reprices to par. It gives a consistent set of
discount factors to value all cash flows off one curve.

**Q14. Rates are at multi-year highs after an inflation resurgence. How would
you position a core bond portfolio, and what's the risk?**
Framework answer (not advice): with hikes back on the table, duration risk is
elevated, so I'd lean shorter-duration and higher-quality, keep some convexity,
and watch the curve slope for recession signalling. The risk on the other side
is that growth rolls over and the central bank pivots — then being short duration
underperforms. So I'd size the duration underweight modestly and stay ready to
extend. The point in an interview is to show two-sided thinking and name the
tail risk.

---

*If a question exceeds your exposure, say what you know cleanly and show you can
extend it — interviewers are locating your level, not trying to trap you.*
