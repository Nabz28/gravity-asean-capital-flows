# Cluster 12 — Backtesting Rigor, Transaction Costs, FX Predictability vs. Random Walk, Multiple Testing

**Project:** Gravity-ASEAN (cross-border liquidity / capital-flow detection → FX & ASEAN-equity signals)
**Purpose of cluster:** The methodology-of-rigor literature. How to validate honestly out-of-sample, beat the right benchmark (random walk for FX), price in realistic transaction costs in thin EM markets, and protect against backtest overfitting / multiple-testing / data-snooping.

**Counts:** 18 papers. OA full-text PDF verified or strongly available for 14; 4 are paywalled/ScienceDirect-only (working-paper or author-page substitutes noted where they exist).

Legend — **Relevance: N/5** is relevance to *our* algo (a flow-driven, cross-sectional FX + EM-equity predictor that must survive honest OOS evaluation and EM trading costs).

---

## A. FX predictability vs. the random walk (the benchmark that humbles us)

### 1. Meese & Rogoff (1983) — Empirical Exchange Rate Models of the Seventies: Do They Fit Out of Sample?
- **Link:** https://ideas.repec.org/a/eee/inecon/v14y1983i1-2p3-24.html · DOI 10.1016/0022-1996(83)90017-X
- **OA PDF:** PAYWALLED (ScienceDirect, https://www.sciencedirect.com/science/article/abs/pii/002219968390017X). No clean author-hosted PDF; Rogoff's Harvard scholar page indexes it (https://rogoff.scholars.harvard.edu/publications/empirical-exchange-rate-models-seventies-do-they-fit-out-sample). **ScienceDirect-only — CRITICAL.**
- **Relevance:** 5/5
- **Key findings:** A naive random-walk (no-change) forecast matches or beats structural and time-series exchange-rate models out-of-sample at 1–12 month horizons (USD vs GBP, DEM, JPY, trade-weighted), even when the structural models are fed *realized* future fundamentals. In-sample fit does not translate to OOS forecasting.
- **Why it matters for our algo:** This is the wall every FX predictor hits. Our flow signal must be benchmarked against the driftless random walk on *genuine* OOS data, not against a "no-model" strawman. If we cannot beat RW out-of-sample after costs, we have nothing. Sets the bar.
- **Method/Data:** OOS rolling forecasts; RMSE comparison vs RW; monthly 1973–1981.

### 2. Engel & West (2005) — Exchange Rates and Fundamentals
- **Link:** https://www.journals.uchicago.edu/doi/abs/10.1086/429137 (JPE 113(3):485–517) · NBER w10723 https://www.nber.org/papers/w10723
- **OA PDF:** YES — author copy (verified download): https://users.ssc.wisc.edu/~cengel/PublishedPapers/EngelWestJPE.pdf
- **Relevance:** 4/5
- **Key findings:** In a present-value asset-pricing model, when fundamentals are I(1) and the discount factor is near one, the exchange rate behaves *near* a random walk *as an equilibrium outcome* — and the exchange rate then Granger-causes / helps predict fundamentals more than the reverse. Random-walk-like behavior is consistent with fundamentals mattering, not evidence against them.
- **Why it matters for our algo:** Theoretical license + caution. It explains *why* fundamentals look useless in RW horse-races (discounting kills predictability), and reframes where edge can live (longer horizons, the FX→fundamentals direction). Tempers any in-sample "fundamentals predict FX" claim we might make from flow data.
- **Method/Data:** Theory + VAR Granger-causality tests; G7 exchange rates and macro fundamentals.

### 3. Clark & West (2007) — Approximately Normal Tests for Equal Predictive Accuracy in Nested Models
- **Link:** https://ideas.repec.org/a/eee/econom/v138y2007i1p291-311.html (J. Econometrics 138(1):291–311) · NBER tech wp t0326 https://www.nber.org/papers/t0326
- **OA PDF:** YES — ECB conference copy: https://www.ecb.europa.eu/events/pdf/conferences/ftworkshop05/Clark_West.pdf (also NBER t0326 PDF). Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 5/5
- **Key findings:** When comparing a parsimonious null (e.g. random walk) against a larger nested model, naive MSPE comparison is biased *against* the larger model because it estimates parameters that are zero under the null, adding noise. Provides the MSPE-adjusted statistic (CW) with an approximately standard-normal distribution to test equal predictive accuracy correctly.
- **Why it matters for our algo:** This is the *correct* significance test for "does adding the Gravity flow signal beat the random walk OOS?" Using plain Diebold-Mariano on nested models would systematically understate our model's value (or, worse, let us mis-state significance). The CW test is the workhorse we should report.
- **Method/Data:** Asymptotic theory + Monte Carlo; applied to inflation/FX forecasting.

---

## B. Out-of-sample evaluation methodology (how to test honestly)

### 4. Inoue & Kilian (2004) — In-Sample or Out-of-Sample Tests of Predictability: Which One Should We Use?
- **Link:** https://www.tandfonline.com/doi/abs/10.1081/ETC-200040785 (Econometric Reviews 23(4):371–402) · ECB wp 195 https://ideas.repec.org/p/ecb/ecbwps/2002195.html
- **OA PDF:** YES (working-paper) — ECB Working Paper No. 195: https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp195.pdf · Journal version PAYWALLED (Taylor & Francis).
- **Relevance:** 4/5
- **Key findings:** Counter to received wisdom, OOS tests are *not* inherently more reliable than in-sample tests; under correct size, in-sample tests of predictability are typically more powerful, and the common gap between IS and OOS rejection is a power difference, not proof that IS results are spurious. Both are equally vulnerable to data-mining if the sample is reused.
- **Why it matters for our algo:** Guards against two opposite mistakes: (a) treating a single OOS pass as a clean bill of health, and (b) discarding a real in-sample signal just because one arbitrary OOS split is weak. Argues for reporting *both* IS and OOS, and for taking the data-mining problem seriously regardless of split.
- **Method/Data:** Asymptotic power analysis + Monte Carlo.

### 5. Campbell & Thompson (2008) — Predicting Excess Stock Returns Out of Sample: Can Anything Beat the Historical Average?
- **Link:** https://academic.oup.com/rfs/article-abstract/21/4/1509/1567518 (RFS 21(4):1509–1531)
- **OA PDF:** YES — Harvard DASH: https://dash.harvard.edu/bitstreams/7312037c-4c39-6bd4-e053-0100007fdf3b/download
- **Relevance:** 4/5
- **Key findings:** Imposing weak economic restrictions (sign of coefficients; non-negative equity premium) makes predictive regressions beat the historical-mean benchmark OOS. OOS R² is small (~0.5%/month) but economically meaningful for a mean-variance investor. Introduces the OOS-R² statistic vs the prevailing-mean benchmark.
- **Why it matters for our algo:** The template for "small but real" edge and for the OOS-R² metric we should report against a naive benchmark. Crucially shows that *constraining the model with priors* (here, sign restrictions) improves honest OOS performance — directly applicable to constraining our flow signal's coefficients rather than free-fitting.
- **Method/Data:** OOS-R² vs prevailing mean; monthly US equity premium predictors.

### 6. Goyal & Welch (2008) — A Comprehensive Look at the Empirical Performance of Equity Premium Prediction
- **Link:** https://academic.oup.com/rfs/article-abstract/21/4/1455/1565737 (RFS 21(4):1455–1508) · NBER w10483 https://www.nber.org/papers/w10483
- **OA PDF:** YES — NBER w10483 https://www.nber.org/papers/w10483 (working paper); SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1211941. Welch maintains the data/updates.
- **Relevance:** 5/5
- **Key findings:** A battery of celebrated equity-premium predictors fail OOS — most cannot beat the prevailing historical mean, and apparent in-sample predictability is unstable and concentrated in short episodes (e.g. oil shock, recessions). Introduces the cumulative-OOS-SSE-difference plot that exposes when a predictor "works" only in a few periods.
- **Why it matters for our algo:** The discipline manual. The cumulative-SSE-difference diagnostic is exactly how we should visualize whether the Gravity signal adds value *consistently* or whether its backtest Sharpe is one or two crisis episodes in disguise — a live risk for a capital-flow signal that fires hardest during EM stress.
- **Method/Data:** Exhaustive IS vs OOS horse-race; long US series.

---

## C. Multiple testing, deflated Sharpe, backtest overfitting

### 7. Harvey, Liu & Zhu (2016) — …and the Cross-Section of Expected Returns
- **Link:** https://academic.oup.com/rfs/article-abstract/29/1/5/1843824 (RFS 29(1):5–68) · NBER w20592 https://www.nber.org/papers/w20592
- **OA PDF:** YES — NBER w20592 https://www.nber.org/papers/w20592 ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2249314. Journal version paywalled (Oxford).
- **Relevance:** 5/5
- **Key findings:** With 300+ published "factors," a t-stat > 2.0 is far too lax. Applying multiple-testing adjustments (Bonferroni, Holm, BHY false-discovery-rate), a new factor should clear roughly **t > 3.0** (and the bar rises over time). Most published factors are likely false discoveries.
- **Why it matters for our algo:** We will test many flow indicators × many countries × many horizons. This sets our significance hurdle: a candidate signal must clear a multiple-testing-adjusted threshold (~t>3), not the naive t>2. Directly governs how we declare the Gravity signal "real."
- **Method/Data:** Multiple-testing framework (FWER + FDR) applied to the factor zoo.

### 8. Bailey, Borwein, López de Prado & Zhu (2014) — Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance
- **Link:** Notices of the AMS 61(5):458–471 · https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2308659
- **OA PDF:** YES — AMS official: https://www.ams.org/notices/201405/rnoti-p458.pdf (403 to automated fetch but is the real public PDF; mirror: scholarworks WMU https://scholarworks.wmich.edu/math_pubs/40/). SSRN copy also free.
- **Relevance:** 5/5
- **Key findings:** With enough strategy configurations tried, a high *in-sample* Sharpe is trivially achievable by chance and tells you nothing about OOS. Derives the "minimum backtest length" needed to avoid selecting an overfit strategy as a function of the number of trials; overfit strategies tend to underperform OOS (negative relationship). Because researchers rarely disclose the number of trials, most reported backtests are uninterpretable.
- **Why it matters for our algo:** The core warning for Gravity. We must log how many configurations we try and apply minimum-backtest-length logic, or our headline Sharpe is meaningless. Pairs with the Deflated Sharpe Ratio (#9) as the corrective.
- **Method/Data:** Analytical (extreme-value theory on max in-sample Sharpe under N trials) + simulation.

### 9. Bailey & López de Prado (2014) — The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality
- **Link:** JPM 40(5):94–107 · SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551
- **OA PDF:** YES — author copy (verified download, title/authors confirmed): https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf
- **Relevance:** 5/5
- **Key findings:** The Deflated Sharpe Ratio (DSR) tests whether an observed Sharpe is statistically significant *after* correcting for (i) the number of independent trials, (ii) backtest length, (iii) return skewness and kurtosis. Gives the threshold Sharpe a strategy must exceed given how many were tried; also "Probabilistic Sharpe Ratio" (PSR) for a single strategy.
- **Why it matters for our algo:** This is the *number we should report* for Gravity's strategy Sharpe — DSR/PSR, not raw Sharpe. Operationalizes #7 and #8 into a single deflated statistic we can put in the validation section, accounting for the many country/indicator trials and the fat-tailed, skewed nature of EM-flow returns.
- **Method/Data:** Closed-form DSR/PSR derivation; non-normality via skew/kurtosis adjustment.

### 10. López de Prado (2018) — Advances in Financial Machine Learning (esp. Ch. 11–12: backtesting, CV, CPCV; Ch. 8 feature importance)
- **Link:** Wiley book, ISBN 978-1119482086 · https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086
- **OA PDF:** PAYWALLED (book). FREE substitutes covering the same methods: "The 7 Reasons Most ML Funds Fail" SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3031282 ; "A Data Science Solution to the Multiple-Testing Crisis in Financial ML" (combinatorially-symmetric cross-validation / PBO) — Bailey-Borwein-LdP-Zhu "The Probability of Backtest Overfitting" PDF: https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf
- **Relevance:** 5/5
- **Key findings:** Purged & embargoed k-fold cross-validation and Combinatorial Purged CV (CPCV) to prevent leakage from overlapping/serially-correlated financial labels; the Probability of Backtest Overfitting (PBO) metric; warns walk-forward backtests are single-path and overfit-prone; meta-labeling; deflated Sharpe in practice.
- **Why it matters for our algo:** Our flow labels overlap in time and are serially correlated across countries — naive k-fold CV leaks. Purging/embargo and CPCV are the concrete techniques to make Gravity's cross-validation honest; PBO is a second overfitting check alongside DSR.
- **Method/Data:** Methods text; financial ML.

### 11. White (2000) — A Reality Check for Data-Snooping
- **Link:** Econometrica 68(5):1097–1126 · https://onlinelibrary.wiley.com/doi/abs/10.1111/1468-0262.00152
- **OA PDF:** PAYWALLED (Wiley/Econometric Society). Widely available teaching copies (e.g. NTU https://homepage.ntu.edu.tw/~ckuan/pdf/snoop01.pdf hosts the Sullivan-Timmermann-White application; Reality Check method fully described therein).
- **Relevance:** 4/5
- **Key findings:** The "Reality Check" — a stationary-bootstrap procedure giving a p-value for the null that the *best* of a whole universe of models/rules does not outperform a benchmark, correctly accounting for the fact that the best was selected from many. Controls family-wise error from data-snooping.
- **Why it matters for our algo:** When we pick the best-performing flow rule across many specs/countries, the Reality Check (and its successors #12, #13) gives the snooping-adjusted p-value — the bootstrap analogue of the multiple-testing hurdle, suited to the dependent time-series structure of FX returns.
- **Method/Data:** Stationary bootstrap (Politis-Romano); test of superior performance vs benchmark.

### 12. Hansen (2005) — A Test for Superior Predictive Ability (SPA)
- **Link:** JBES 23(4):365–380 · https://www.tandfonline.com/doi/abs/10.1198/073500105000000063 · SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=264569
- **OA PDF:** YES (working-paper) — Brown Univ. wp 2003-09 https://www.ssrn.com/abstract=264569 (free download) and author/department versions. Journal version PAYWALLED (Taylor & Francis).
- **Relevance:** 4/5
- **Key findings:** Improves White's Reality Check: a *studentized* test statistic plus a sample-dependent (data-driven) null that downweights poor, irrelevant alternatives, yielding higher power and robustness to the inclusion of bad candidate models.
- **Why it matters for our algo:** Strictly preferable to plain Reality Check for our horse-races — it stops a few obviously bad flow specifications from masking a genuinely good one, and is the standard tool for "does the best Gravity rule truly beat the RW benchmark across the family?"
- **Method/Data:** Studentized bootstrap SPA test; inflation-forecast empirical application vs RW.

### 13. Sullivan, Timmermann & White (1999) — Data-Snooping, Technical Trading Rule Performance, and the Bootstrap
- **Link:** Journal of Finance 54(5):1647–1691 · https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00163 · SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=160330
- **OA PDF:** YES — NTU teaching copy: https://homepage.ntu.edu.tw/~ckuan/pdf/snoop01.pdf (LSE FMG DP 303 also free: https://ideas.repec.org/p/fmg/fmgdps/dp303.html). Journal version paywalled (Wiley).
- **Relevance:** 4/5
- **Key findings:** Applies White's Reality Check to the *full universe* of ~7,800 technical trading rules on the DJIA. The best in-sample rule's apparent profitability largely evaporates once data-snooping over the whole universe is accounted for; what survives in-sample weakens out-of-sample.
- **Why it matters for our algo:** The canonical demonstration that a "great" rule found by searching a large rule space is mostly snooping. Direct precedent for how to report Gravity's best flow-trading rule with a snooping-adjusted p-value rather than its naive backtest stats.
- **Method/Data:** Reality Check bootstrap over the universe of trading rules; DJIA daily.

### 14. Harvey & Liu (2015) — Backtesting / Evaluating Trading Strategies (Sharpe-ratio haircuts)
- **Link:** "Backtesting" SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2345489 ; "Evaluating Trading Strategies" (JPM 2014) SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2474755
- **OA PDF:** YES — both freely downloadable from SSRN; also indexed on Harvey's Duke page https://people.duke.edu/~charvey/research.htm
- **Relevance:** 5/5
- **Key findings:** Provides a practical multiple-testing "haircut" for a reported Sharpe ratio: given how many strategies were tried, discounts the Sharpe (using Bonferroni/Holm/BHY). A 0.92 reported Sharpe can be cut by 30–70%. Also a "profit hurdle" for declaring a strategy real given the number of tests.
- **Why it matters for our algo:** The most directly usable recipe: feed in Gravity's reported Sharpe and the number of strategies tried, get the haircut Sharpe to report. Translates the abstract t>3 hurdle into an investable Sharpe threshold. Pairs with DSR (#9).
- **Method/Data:** Multiple-testing adjustment of Sharpe ratios; closed-form + simulation.

### 15. Harvey & Liu (2021) — Lucky Factors
- **Link:** Journal of Financial Economics 141(2):413–435 · https://ideas.repec.org/a/eee/jfinec/v141y2021i2p413-435.html
- **OA PDF:** YES (working-paper) — Jacobs Levy Center copy: https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2015/05/Lucky-Factors.pdf ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2528780. Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 4/5
- **Key findings:** A bootstrap method that selects which factors are genuinely significant from a large candidate set while controlling for multiple testing and factor correlation; imposes the null of no explanatory power by resampling, and works sequentially (orthogonalizing) to handle correlated candidates.
- **Why it matters for our algo:** Our flow indicators are mutually correlated (they all proxy the same capital-flow latent). Lucky Factors is the right procedure to pick *which* flow signals truly carry information without double-counting correlated copies — better than independent univariate tests.
- **Method/Data:** Bootstrap orthogonalized selection; equity factor zoo.

---

## D. Transaction costs & the cost of real trading (the EM-thin-market reality)

### 16. Novy-Marx & Velikov (2016) — A Taxonomy of Anomalies and Their Trading Costs
- **Link:** RFS 29(1):104–147 · https://academic.oup.com/rfs/article-abstract/29/1/104/1844518 · NBER w20721 https://www.nber.org/papers/w20721
- **OA PDF:** YES — NBER w20721 https://www.nber.org/papers/w20721 ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2535173. Journal version paywalled (Oxford).
- **Relevance:** 5/5
- **Key findings:** Net-of-cost returns depend critically on turnover. Low-turnover anomalies survive trading costs; high-turnover ones mostly do not. Cost-mitigation matters more than the raw signal: a buy/hold spread (asymmetric rebalancing bands, banking on persistence, combining signals) is the single most effective way to keep a strategy profitable after costs.
- **Why it matters for our algo:** Capital-flow signals can be high-turnover and fire in volatile EM names — exactly the regime where naive net returns die. Tells us to (a) report net-of-cost, (b) build buy/hold-spread rebalancing into Gravity from the start, and (c) prefer lower-turnover formulations.
- **Method/Data:** Net-return computation with effective spreads; US anomaly portfolios.

### 17. Bajgrowicz & Scaillet (2012) — Technical Trading Revisited: False Discoveries, Persistence Tests, and Transaction Costs
- **Link:** Journal of Financial Economics 106(3):473–491 · https://www.sciencedirect.com/science/article/abs/pii/S0304405X1200116X
- **OA PDF:** YES — Univ. Geneva open archive (verified download): https://access.archive-ouverte.unige.ch/access/metadata/c0c2aa38-f0bf-430e-b994-dbe8bb53fb13/download ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1095202. Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 5/5
- **Key findings:** Combines a False-Discovery-Rate (FDR) approach to data-snooping with *transaction costs* and persistence tests on 1897–2011 DJIA. Once FDR multiple-testing control and realistic costs are applied jointly, the historical profitability of technical rules essentially vanishes and does not persist out-of-sample.
- **Why it matters for our algo:** The integrated blueprint for exactly our two combined concerns — multiple-testing control *and* transaction costs in one evaluation. Shows that signals can survive one filter but not both; we should evaluate Gravity under FDR + costs jointly, not separately.
- **Method/Data:** FDR (Barras-Scaillet-Wermers style) + transaction costs + OOS persistence; long DJIA series.

### 18. Frazzini, Israel & Moskowitz (2018) — Trading Costs [+ "Trading Costs of Asset Pricing Anomalies" (2012)]
- **Link:** SSRN (2018) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3229719 ; (2012 companion) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2294498
- **OA PDF:** YES — AQR-hosted PDFs (free): https://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2021/08/Trading-Cost.pdf and …/Trading-Cost-of-Asset-Pricing-Anomalies.pdf ; AQR https://www.aqr.com/Insights/Research/Working-Paper/Trading-Costs-of-Asset-Pricing-Anomalies
- **Relevance:** 4/5
- **Key findings:** Using ~$1.7T of *live* institutional trade-execution data across 21 developed equity markets, real-world implementation costs are markedly *lower* than the academic full-bid-ask-spread assumption, and strategies scale better than paper studies imply. Caveat: sample **excludes emerging markets** — so it's a lower bound / wrong-region anchor for us.
- **Why it matters for our algo:** Two lessons. (1) Don't blindly use full quoted spread — it overstates costs; live effective costs differ. (2) But their developed-market numbers are a *floor*; ASEAN/EM costs are higher and the paper explicitly does not cover them — so we must source EM-specific spread/impact estimates (e.g. JAM "Cost mitigation of factor investing in emerging equity markets," NBER w32900 below) rather than extrapolating from this.
- **Method/Data:** Live execution data, implementation-shortfall costs; 21 developed markets, 1998–2016.

---

## E. EM-specific cost & strategy anchors (supplementary, region-correct)

> Included because the criticals above are mostly developed-market; Gravity-ASEAN needs EM-correct cost numbers.

- **NBER w32900 — "An Anatomy of Currency Strategies: The Role of Emerging Markets."** OA PDF (free, verified download): https://www.nber.org/system/files/working_papers/w32900/revisions/w32900.rev0.pdf — Documents that carry/momentum currency returns are concentrated in EM currencies and shrink substantially net of (higher) EM transaction costs. **Relevance 4/5** — the most direct EM-FX net-of-cost reference for our universe.
- **"Cost mitigation of factor investing in emerging equity markets," Journal of Asset Management (2024), DOI 10.1057/s41260-024-00353-4.** https://link.springer.com/article/10.1057/s41260-024-00353-4 — PAYWALLED (Springer; redirect to auth). EM equity factor net returns + cost-mitigation; closest analogue for ASEAN-equity leg. **Relevance 4/5** — seek institutional access or author preprint.

---

## Quick triage for Gravity-ASEAN validation design
1. **Benchmark:** driftless random walk for FX (#1, #2), test significance with **Clark-West** (#3); report **OOS-R²** vs prevailing mean (#5) and the **cumulative-SSE-difference plot** (#6).
2. **Multiple testing:** clear a **t>3 / FDR** hurdle (#7); report **Deflated/Probabilistic Sharpe** (#9) and a **Sharpe haircut** (#14); use **Lucky Factors** (#15) to deduplicate correlated flow signals.
3. **Overfitting:** log number of trials + **minimum backtest length** (#8); use **purged/embargoed CPCV** and **PBO** (#10); snooping-adjusted p-values via **SPA / Reality Check** (#11, #12, #13).
4. **Costs:** evaluate **net-of-cost with buy/hold spreads** (#16), **jointly with FDR** (#17); don't use full quoted spread blindly (#18) but source **EM-correct** costs (NBER w32900; JAM 2024).
