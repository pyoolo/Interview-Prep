# Interview Prep

Personal study archive for quantitative trading, credit and finance interviews.
Twenty-seven LaTeX documents across eleven topic areas, sharing one preamble and one
build system.

Every document is written as a **worked study guide**, not a formula sheet: theory,
a trading connection, the traps candidates fall into, and interview problems with
full solutions.

---

## Contents

| Area | Documents | Covers |
|---|---|---|
| `00-framework` | 1 | How to sequence the preparation campaign |
| `01-probability` | 2 | Expected value, conditioning, Bayes |
| `02-statistics` | 4 | Distributions, regression, inference, time series |
| `03-stochastic-calculus` | 3 | Brownian motion, Ito, SDEs and measure change |
| `04-options` | 3 | Black-Scholes, Greeks, volatility surface |
| `05-fixed-income-credit` | 3 | Bond math, curves, credit spreads, default models |
| `06-market-making` | 3 | Spreads, microstructure, Kelly sizing |
| `07-python` | 2 + notes | Quant snippets, algorithmic patterns |
| `08-mental-math` | 1 | Arithmetic speed and estimation |
| `09-brain-teasers` | 1 | Structured attack on logic puzzles |
| `10-interview-process` | 4 + banks | HireVue, ACs, online tests, commercial awareness |

---

## Building

Requires a TeX distribution with `latexmk` (TeX Live or MiKTeX).

```bash
make                                        # build everything into dist/
make FILE=04-options/volatility.tex single  # build one document
make watch FILE=04-options/volatility.tex   # rebuild on every save
make verify                                 # clean rebuild, fails on first error
make python                                 # run the Python snippet assertions
make list                                   # show all documents and build status
make clean                                  # remove .aux/.log/.toc clutter
```

CI compiles every document on push. A broken document **fails the build** — it does
not silently skip, which is what the previous workflow did. PDFs are published as a
downloadable artefact from the Actions tab rather than committed to the repository.

---

## Adding a document

```bash
cp shared/template.tex 04-options/my-new-topic.tex
make FILE=04-options/my-new-topic.tex single
```

The template documents every environment, macro and plotting helper available. Two
rules keep the archive consistent:

1. **Never put styling in a document.** Colours, boxes, fonts and spacing live in
   `shared/quantprep.sty`. Change it there and all nineteen PDFs update together.
2. **Never add a `\usepackage`** unless the package is genuinely specific to that one
   document. If two documents need it, it belongs in the shared preamble.

---

## The shared preamble

`shared/quantprep.sty` provides:

**Boxes** — `keypoints` (blue, things to know), `trading` (green, desk connection),
`pitfall` (red, the trap), `worked` (amber, numerical example).

**Theorem environments** — `definition`, `theorem`, `proposition`, `lemma`, `problem`,
`solution`, `exercise`, `remark`.

**Maths shorthands** — `\E \Prob \Qmeas \Var \Cov \Corr \SD \dd \ind \indep \Normal
\filt \R \argmax \argmin \sgn \given`.

**Plotting helpers** — the `qpaxis` style for consistent axes, plus pgfmath functions
that pgfplots does not ship with:

| Function | Notes |
|---|---|
| `normpdf(x)`, `normcdf(x)` | Normal density and CDF (Abramowitz & Stegun 26.2.17) |
| `bscall(S,K,r,sigma,T)` | Black-Scholes call price |
| `bsput(S,K,r,sigma,T)` | Put price |
| `bsdelta`, `bsgamma`, `bsvega` | Greeks, same argument order |

These are for **plotting**, not numerical work — pgfmath's own precision limits the
result to roughly four significant figures. For real computation use Python.

---

## Python code

Every snippet in `07-python/*.tex` is executed and asserted by
`07-python/verify_snippets.py`. Run `make python` after editing any code block. CI runs
it too, so a wrong snippet fails the build rather than sitting in a PDF looking correct.

---

## Provenance

Merged from three earlier repositories: `Interview-Prep-Quant`,
`Interview-Prep-General` and `Python-Assessment`. Seventeen `.tex` files in the original
quant repository were zero-byte placeholders; those topics have been written from
scratch.

Problems are original or based on widely circulated genres of interview question. No
proprietary material from any firm is reproduced. Nothing here is investment advice.
