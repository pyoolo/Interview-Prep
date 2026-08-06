# 06 - Market Microstructure Concepts

Not coding — but expect these to come up in interviews at electronic market makers
like Virtu, especially given your credit/fixed-income background. Interviewers will
want to see you understand how market making actually works mechanically, not just
in theory.

## Core concepts to be fluent in

### Bid-ask spread
The compensation a market maker earns for providing liquidity and bearing
inventory/adverse-selection risk. Be able to explain what determines spread width:
volatility, inventory risk, adverse selection, competition, tick size constraints.

### Adverse selection
The risk that whoever is trading against you knows something you don't. A market
maker's quote gets "picked off" by informed flow. This is the central risk market
makers manage — spread exists largely to compensate for it.

### Inventory risk
Holding a position (long or short) exposes the market maker to price risk. Explain
how a market maker skews their quotes (shifting bid/ask asymmetrically) to encourage
trades that reduce inventory back toward zero.

### Order book mechanics
- Bid side (buy orders) vs ask/offer side (sell orders), sorted by price-time priority
- Market order vs limit order
- Top of book vs full depth
- What happens mechanically when a market order crosses the spread

### Price discovery
How the interaction of order flow across many participants converges toward a
"fair" price. Relevant to your credit background: explain how bond market price
discovery differs from equity/ETF (less frequent trading, more RFQ-driven, wider
spreads, less continuous quoting) — you can use this as a natural bridge in
interviews given your CV.

### RFQ vs continuous quoting (directly relevant to Virtu's fixed income business)
- RFQ (request for quote): a client asks specific dealers for a price on a specific
  size, dealers respond, client picks the best one. Common in credit/rates markets
  because instruments trade too infrequently to support continuous two-sided quotes.
- Continuous quoting / streaming: firm, live, two-sided prices updated constantly.
  Common in liquid equities/ETFs/FX.
- Be ready to discuss why credit is moving from voice/RFQ toward more electronic,
  semi-continuous protocols, and what technology (pricing engines, historically
  built for ETFs) makes that possible.

### Latency and market making
Understand at a conceptual level why speed matters: faster market makers can
update quotes before being adversely selected when new information arrives (a
race against being "picked off" on stale quotes).

### ETF market making specifically
- Creation/redemption mechanism and how it keeps ETF price close to NAV
- How authorized participants arbitrage ETF price vs underlying basket
- Why being a strong ETF market maker (Virtu's stated strength) is a natural
  springboard into fixed income market making (technology reuse, correlated flow)

## Practice: be ready to answer out loud

1. "Walk me through what happens when a market order hits your resting limit order."
2. "Why would a market maker widen their spread during a volatile period?"
3. "How does adverse selection differ between a liquid large-cap stock and an
   illiquid high-yield bond?"
4. "Why might RFQ protocols be evolving to include automated, rules-based
   execution for smaller, more liquid trades?"
5. "If you're long inventory in a name and want to reduce it, how would you
   adjust your quotes?"

These conceptual answers, not code, are what differentiate strong candidates in
the trading-specific rounds after the initial coding screen.
