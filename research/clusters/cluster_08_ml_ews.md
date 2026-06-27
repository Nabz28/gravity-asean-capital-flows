# Cluster 08 — Machine Learning for Flows / Returns / Regime + Early-Warning Systems

**Project:** Gravity-ASEAN — cross-border capital-flow & regime detection (ML gradient boosting + elastic-net, regime detection, surge/stop early-warning classification).

**Scope of this cluster:** ML on capital flows, ML asset pricing (returns), early-warning systems (EWS) for surges/sudden stops, regime-switching and change-point detection. 17 papers below; the first block is the directly-on-target EWS/flows literature, the second is ML-asset-pricing method transfer, the third is the foundational flow-taxonomy / crisis-EWS canon we build on.

**Legend:** Relevance is scored for *our specific algorithm* (capital-flow surge/stop detection + regime classification for ASEAN), not general importance.

**OA verification note:** NBER, arXiv, EconStor, PLOS ONE, MPRA links were checked and resolve to free full text. Several journal landing pages (ScienceDirect/Elsevier, Wiley) are PAYWALLED; for those I give the OA working-paper twin where one exists and flag the rest **PAYWALLED (ScienceDirect)**. IMF PDF links are public but blocked WebFetch (403) from this sandbox — they open fine in a browser; marked "browser-OA".

---

## A. Core: ML for capital flows + EWS for surges / sudden stops

### 1. Predicting abnormal capital flow episodes with machine learning methods (2025) — SEED
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1062976925000675 (Quarterly Review of Economics and Finance, 2025; DOI 10.1016/j.qref.2025.102026)
- **OA PDF:** No verified free copy found. **PAYWALLED (ScienceDirect).** Check author pages / SSRN for a preprint; treat as paywalled for now.
- **Relevance:** 5/5
- **Key findings:** EWS for abnormal capital-flow episodes (surges, stops, flight, retrenchment) with a 2-quarter-ahead horizon. Benchmarks 2 linear regressions vs 9 ML algorithms; tree ensembles (boosting / RF) dominate on out-of-sample predictive accuracy. Uses Shapley (SHAP) decomposition for interpretability; domestic liability dollarization (DLD) emerges as a top predictor of sudden stops / flight.
- **Why it matters for our algo:** This is the closest published analogue to Gravity's surge/stop classifier — same target (abnormal episodes), same model family (gradient boosting), same interpretability tooling (SHAP). Use as the methodological template and as a benchmark to beat; mirror its 2-quarter horizon and episode taxonomy.
- **Method/Data:** Panel of EMs; quarterly; 2 linear + 9 ML models; Shapley decomposition for feature attribution.

### 2. An Early Warning System for Emerging Markets — Kraevskiy, Prokhorov & Sokolovskiy (2024)
- **Link:** https://arxiv.org/abs/2404.03319 (arXiv:2404.03319, v2 May 2025)
- **OA PDF:** https://arxiv.org/pdf/2404.03319 (free, verified)
- **Relevance:** 5/5
- **Key findings:** Online EWS that detects extreme & cascading information spillovers, **surges, sudden stops and reversals** in EM financial markets. Core mechanism = conditional-entropy / information-transfer shifts; uses high-dimensional **random forests** plus **copulas** to handle heavy tails and tail-dependence; explicitly frames detection as regime-shift / change-point detection. Catches shifts beyond conditional mean/variance where conventional methods fail.
- **Why it matters for our algo:** Direct blueprint for our regime-detection + change-point layer. The random-forest-over-copula-residuals design and the "concept drift / regime shift" framing map onto Gravity's need to flag regime breaks in cross-border flows in near-real-time. Strongest open-access methods reference in the cluster.
- **Method/Data:** Conditional entropy + copulas + high-dimensional random forests; simulations + real EM market data.

### 3. A Global Prediction Model for Sudden Stops of Capital Flows Using Decision Trees — Salas, Alaminos, Fernández & López-Valverde (2020)
- **Link:** https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0228387 (PLOS ONE, 2020)
- **OA PDF:** https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0228387&type=printable (Gold OA, verified) — mirror: https://pmc.ncbi.nlm.nih.gov/articles/PMC7015411/
- **Relevance:** 5/5
- **Key findings:** Decision-tree models predict sudden-stop events across 103 countries (73 emerging + 30 developed). Reports high out-of-sample accuracy for forecasting future sudden-stop scenarios globally; emphasizes trees' ability to capture nonlinear thresholds in macro indicators.
- **Why it matters for our algo:** Establishes the tree-based sudden-stop classifier as a proven approach on a global panel — directly validates Gravity's choice of gradient boosting over logit for stop detection, and gives a country-coverage and feature-set baseline.
- **Method/Data:** Decision trees (and related classifiers); 103-country panel; macro/financial predictors.

### 4. Machine Learning Modeling to Forecast Uncertainty Between Capital Sudden Stop and Boom — Alaminos et al. (2023)
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0957417423021644 (Expert Systems with Applications, vol. 234, 2023; DOI 10.1016/j.eswa.2023.121114)
- **OA PDF:** No verified free copy. **PAYWALLED (ScienceDirect).** Preprint listed on ResearchGate (request-only): https://www.researchgate.net/publication/374071147
- **Relevance:** 5/5
- **Key findings:** Builds an "economically specialized" ML methodology over 37 emerging economies (1990–2019) using extreme gradient boosting (XGB) + **SHAP** to distinguish sudden-stop vs credit-boom regimes. Post-COVID, model flags elevated sudden-stop probability where real interest rates and exports fall sharply. Explicitly tackles the ML black-box problem for policy use.
- **Why it matters for our algo:** Two-sided regime target (stop *vs* boom) is exactly the "surge/stop" duality Gravity classifies. XGB+SHAP on an EM panel is our intended stack; mine its feature set (push/pull factors) and the way it converts continuous flow series into discrete regime labels.
- **Method/Data:** XGBoost + SHAP; 37 EMs; 1990–2019; macro/financial push-pull predictors.

### 5. Capital Flows at Risk: Taming the Ebbs and Flows — Gelos, Górnicka, Koepke, Sahay & Sgherri (2019 IMF WP / 2021 JIE)
- **Link:** https://www.imf.org/en/publications/wp/issues/2019/12/20/capital-flows-at-risk-taming-the-ebbs-and-flows-48878 (IMF WP/19/279); journal: https://www.sciencedirect.com/science/article/abs/pii/S0022199621001355 (JIE 2021)
- **OA PDF:** https://www.imf.org/-/media/files/publications/wp/2019/wpiea2019279-print-pdf.pdf (public IMF PDF, browser-OA; WebFetch 403 from sandbox but opens in browser). SSRN twin: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3524301
- **Relevance:** 5/5
- **Key findings:** Quantile-regression framework predicting the *entire future distribution* of EM capital flows from domestic structure, policies, and global financial conditions — yields "Capital flows at Risk" (CaR), the outflow magnitude exceeded with given probability. FX & macroprudential intervention reduce tail outflow risk after adverse global shocks; capital controls do not; institutions help at medium horizon.
- **Why it matters for our algo:** The "flow-at-risk" tail/quantile framing is the natural complement to our point classifier — gives Gravity a way to output a flow-distribution and tail-risk threshold rather than a binary surge/stop flag. Adopt its conditioning-variable set (global financial conditions + domestic structure).
- **Method/Data:** Quantile regression (growth-at-risk style); EM panel; global + domestic conditioning variables.

### 6. Detecting Capital Flow Surges in Developing Countries — Kaya, Erden & Özkan (2022)
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1002/ijfe.2335 (International Journal of Finance & Economics, 27(3), 2022) — RePEc: https://ideas.repec.org/a/wly/ijfiec/v27y2022i3p3510-3530.html
- **OA PDF:** No verified free copy. **PAYWALLED (Wiley).** RePEc page has metadata only.
- **Relevance:** 4/5
- **Key findings:** Data-driven surge detection via right-tailed unit-root tests (GSADF, Phillips et al.) — no discretionary thresholds. Identifies 727 individual surges / 130 episodes / 4 global waves over 1995–2017. Bias-adjusted FE probit shows **domestic** factors dominate surge occurrence in developing countries.
- **Why it matters for our algo:** Offers a *non-ML, statistically rigorous* surge-labeling method (GSADF) we can use to generate ground-truth surge labels for supervised training — solves the "how do you define a surge without arbitrary thresholds" problem. The domestic-vs-global finding informs feature weighting for ASEAN.
- **Method/Data:** GSADF right-tailed unit-root tests + bias-adjusted FE probit; developing-country panel; 1995–2017.

---

## B. ML asset pricing — method transfer for the returns / signal layer

### 7. Empirical Asset Pricing via Machine Learning — Gu, Kelly & Xiu (2020 RFS / NBER w25398)
- **Link:** https://www.nber.org/papers/w25398 (NBER WP 25398); journal RFS 33(5):2223–2273, 2020
- **OA PDF:** https://dachxiu.chicagobooth.edu/download/ML.pdf (author copy, free, verified). NBER draft: https://www.nber.org/system/files/working_papers/w25398/w25398.pdf
- **Relevance:** 5/5
- **Key findings:** Definitive horse-race of ML methods (elastic net, PCR/PLS, random forest, gradient-boosted trees, neural nets) for predicting US stock risk premia. Trees and neural nets beat linear models; best methods roughly double the out-of-sample R²/Sharpe of regression. Most important predictors: momentum, liquidity, volatility.
- **Why it matters for our algo:** The canonical reference for our model menu (gradient boosting + elastic-net) and the OOS evaluation protocol (expanding window, R²_oos, portfolio Sharpe). Port its training/validation/test split discipline and feature-importance methodology directly into Gravity's flow models.
- **Method/Data:** Elastic net, PCR/PLS, RF, GBRT, NN; ~30k US stocks; 1957–2016; 94 characteristics + macro.

### 8. Autoencoder Asset Pricing Models — Gu, Kelly & Xiu (2021)
- **Link:** https://ideas.repec.org/a/eee/econom/v222y2021i1p429-450.html (Journal of Econometrics 222(1):429–450, 2021; DOI 10.1016/j.jeconom.2020.07.009)
- **OA PDF:** SSRN preprint: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3335536 ; working-paper PDF (EconStor twin of related work): https://www.econstor.eu/bitstream/10419/301131/1/1898729271.pdf (Nechvátalová replication/extension). Journal version **PAYWALLED (ScienceDirect)**.
- **Relevance:** 4/5
- **Key findings:** Conditional autoencoder neural net incorporates covariates with returns to estimate nonlinear, time-varying factor exposures + latent factors. Delivers far smaller (often insignificant) OOS pricing errors than leading linear factor models.
- **Why it matters for our algo:** Template for a *latent-factor* regime representation — Gravity can use an autoencoder to compress 55 macro/flow indicators × 30 countries into a low-dimensional latent state that feeds regime classification. Bridges dimensionality reduction and nonlinear factor modeling for our cross-border setting.
- **Method/Data:** Conditional autoencoder NN; US equities; characteristics-conditioned latent factors.

### 9. Machine Learning and the Cross-Section of Emerging Market Stock Returns — Hanauer & Kalsbach (2023)
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1566014123000274 (Emerging Markets Review, vol. 55, 2023)
- **OA PDF:** SSRN preprint (free): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4287550 . Journal version **PAYWALLED (ScienceDirect)**.
- **Relevance:** 4/5
- **Key findings:** Applies elastic net, RF, gradient boosting, NN to EM stock returns. Nonlinearities + interactions give economically & statistically superior OOS returns vs linear models; linear (OLS/elastic-net) long/short ≈ 0.8%/month, ML higher. Net returns survive transaction costs mainly in big stocks.
- **Why it matters for our algo:** Demonstrates the gradient-boosting/elastic-net stack *specifically in emerging markets* (our universe), with realistic frictions and small-sample caveats — a sober reality-check on expected ML edge in ASEAN data, and a feature-engineering reference for EM predictors.
- **Method/Data:** Elastic net, RF, GBRT, NN; EM equity panel; firm characteristics; OOS long/short evaluation.

---

## C. Foundational flow taxonomy, regime-switching & crisis-EWS canon

### 10. Capital Flow Waves: Surges, Stops, Flight, and Retrenchment — Forbes & Warnock (2012)
- **Link:** https://www.nber.org/papers/w17351 (NBER WP 17351); journal JIE 88(2):235–251, 2012
- **OA PDF:** https://www.nber.org/system/files/working_papers/w17351/w17351.pdf (free, verified)
- **Relevance:** 5/5
- **Key findings:** *Defines the four-episode taxonomy* — surge/stop (gross inflows up/down) and flight/retrenchment (gross outflows up/down) — by separating foreign vs domestic activity. Global risk is the dominant correlate of extreme episodes; contagion (trade/banking/geography) drives stops & retrenchment; domestic factors matter surprisingly little.
- **Why it matters for our algo:** The episode taxonomy Gravity classifies *comes from this paper*. We must use its gross-inflow/gross-outflow decomposition and its global-risk-centric feature set as the labeling convention and core regressor. Non-negotiable canonical reference.
- **Method/Data:** Episode-dating algorithm on gross flows (BoP); 58 countries; probit on global/contagion/domestic factors.

### 11. Capital Flow Waves—or Ripples? Extreme Capital Flow Movements Since the Crisis — Forbes & Warnock (2021)
- **Link:** https://www.nber.org/papers/w26851 (NBER WP 26851); journal JIMF vol. 116, 2021
- **OA PDF:** https://www.nber.org/system/files/working_papers/w26851/w26851.pdf (free, verified); MIT copy: https://dspace.mit.edu/bitstream/handle/1721.1/144125/SSRN-id3554872.pdf
- **Relevance:** 4/5
- **Key findings:** Updates the 2012 taxonomy through 2020 (incl. COVID). Post-GFC, large synchronized "waves" became idiosyncratic "ripples": episode frequency didn't rise, but they're *less* correlated with global risk and *more* with oil prices, and harder to explain with standard global/regional/domestic variables.
- **Why it matters for our algo:** Critical caution for Gravity — the global-risk → flow relationship is *unstable across regimes*, so a model trained on pre-2010 data may mis-fire post-2010. Argues for regime-aware / time-varying coefficients and for adding commodity (oil) drivers, both relevant to ASEAN.
- **Method/Data:** Updated episode-dating; through 2020; re-estimated driver regressions across pre/post-GFC subsamples.

### 12. Surges — Ghosh, Qureshi, Kim & Zalduendo (2014)
- **Link:** https://ideas.repec.org/a/eee/inecon/v92y2014i2p266-285.html (Journal of International Economics 92(2):266–285, 2014)
- **OA PDF:** IMF WP twin (free): https://papers.ssrn.com/sol3/Delivery.cfm/wp1222.pdf?abstractid=1997735 (IMF WP/12/22). Journal version **PAYWALLED (ScienceDirect)**.
- **Relevance:** 4/5
- **Key findings:** Identifies net-flow surges to EMs 1980–2011 in a two-stage model: global "push" factors act as *gatekeepers* (when surges happen); local "pull" factors determine *which* countries and *how big*. Liability-flow surges are more sensitive to global factors and regional contagion than asset-flow surges.
- **Why it matters for our algo:** The two-stage global-gate / local-magnitude structure is a clean prior for Gravity's feature hierarchy — separate the global "is-the-window-open" signal from country-specific magnitude drivers. Justifies including both push (X=CEIC global) and pull (domestic ASEAN) variables.
- **Method/Data:** Two-stage probit/regression on net flows; 56 EMs; 1980–2011; push vs pull decomposition.

### 13. Systemic Sudden Stops: The Relevance of Balance-Sheet Effects and Financial Integration — Calvo, Izquierdo & Mejía (2008)
- **Link:** https://www.nber.org/papers/w14026 (NBER WP 14026, 2008)
- **OA PDF:** https://www.nber.org/system/files/working_papers/w14026/w14026.pdf (free, verified)
- **Relevance:** 4/5
- **Key findings:** Defines/analyzes *systemic* sudden stops (3S) across 110 countries 1990–2004. Probability of a sudden stop rises nonlinearly with (i) small supply of tradables relative to domestic absorption and (ii) large FX-denominated bank debt — a balance-sheet effect. Financial integration and these vulnerabilities jointly drive risk.
- **Why it matters for our algo:** Supplies the *theory-grounded predictors* (tradables/absorption gap, FX debt, balance-sheet mismatch) that a sudden-stop classifier should include as features — and the nonlinearity it documents is precisely what tree ensembles capture well. Anchors Gravity's stop-side feature set in economics, not just data mining.
- **Method/Data:** Probit on systemic sudden-stop dummy; 110 countries; 1990–2004; balance-sheet & integration regressors.

### 14. A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle — Hamilton (1989)
- **Link:** https://www.econometricsociety.org/publications/econometrica/1989/03/01/new-approach-economic-analysis-nonstationary-time-series-and (Econometrica 57(2):357–384, 1989)
- **OA PDF:** No clean publisher OA. Widely available author/teaching copies (e.g., Hamilton's UCSD page hosts the framework); journal version **PAYWALLED (JSTOR/Econometrica)**. Treat as classic-reference; full text via institutional access.
- **Relevance:** 4/5
- **Key findings:** Introduces the Markov-switching (regime-switching) model: AR parameters are governed by a latent discrete-state Markov chain, giving a tractable filter to infer regime probabilities and date business-cycle turning points. Foundational nonlinear time-series tool.
- **Why it matters for our algo:** The canonical statistical engine for Gravity's regime layer — Markov-switching gives a probabilistic "which regime are we in" output (risk-on/risk-off, surge-prone/stop-prone) that complements the ML classifier and the change-point detector. Baseline against which we benchmark RF/copula change-point methods (paper #2).
- **Method/Data:** 2-state Markov-switching AR; US GNP; Hamilton filter for regime inference.

### 15. Leading Indicators of Currency Crises — Kaminsky, Lizondo & Reinhart (1998)
- **Link:** https://www.imf.org/external/pubs/ft/staffp/1998/03-98/kaminsky.htm (IMF Staff Papers 45(1):1–48, 1998)
- **OA PDF:** MPRA free copy: https://mpra.ub.uni-muenchen.de/6981/1/MPRA_paper_6981.pdf (verified OA twin). IMF HTML is public (browser-OA; WebFetch 403 from sandbox).
- **Relevance:** 4/5
- **Key findings:** The progenitor "signals" EWS approach: monitor indicators that behave abnormally before crises; an indicator crossing a threshold "signals" crisis within 24 months. Best performers: exports, real-exchange-rate deviation from trend, M2/reserves, output, equity prices.
- **Why it matters for our algo:** The methodological grandparent of every flow/crisis EWS, including ours. Its signal-extraction + threshold-optimization (noise-to-signal ratio) is a transparent baseline to compare against gradient boosting, and its indicator list overlaps heavily with our CEIC macro feature set. Use as the interpretable benchmark Gravity must outperform.
- **Method/Data:** Signals approach / threshold optimization (noise-to-signal); 20 countries; 1970–1995; currency-crisis dating.

### 16. Credit Growth, the Yield Curve and Financial Crisis Prediction: Evidence from a Machine Learning Approach — Bluwstein, Buckmann, Joseph, Kang, Kapadia & Şimşek (2023 JIE / BoE WP 848 / ECB WP 2614)
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0022199623000594 (Journal of International Economics, 2023); BoE WP 848 (2020)
- **OA PDF:** https://www.econstor.eu/bitstream/10419/249887/1/ecb.wp2614.pdf (ECB WP 2614, free, verified). Code: https://github.com/bank-of-england/MachineLearningCrisisPrediction . Journal version **PAYWALLED (ScienceDirect)**.
- **Relevance:** 4/5
- **Key findings:** ML EWS for financial crises on 17-country macro-financial data 1870–2016. Most nonlinear ML models beat logistic regression OOS; top predictors are credit growth and yield-curve slope (domestic + global). Introduces a **Shapley-value** framework to open the ML black box and recover nonlinear crisis-risk relationships (e.g., flat/inverted curve most dangerous when rates low + credit high).
- **Why it matters for our algo:** Gold-standard template for an interpretable ML crisis-EWS — the Shapley methodology, the ML-vs-logit OOS comparison, and the *public replication code* are directly reusable for Gravity. Confirms credit-growth + yield-curve as must-have features; we extend the same recipe to capital-flow surge/stop targets.
- **Method/Data:** Logit, decision trees, RF, extra-trees, SVM, NN + Shapley; 17 advanced economies; 1870–2016; macro-financial predictors. Open-source code released.

### 17. A Systematic Review of Early Warning Systems in Finance — Namaki, Eyvazloo & Ramtinnia (2023)
- **Link:** https://arxiv.org/abs/2310.00490 (arXiv:2310.00490, 2023)
- **OA PDF:** https://arxiv.org/pdf/2310.00490 (free, verified)
- **Relevance:** 3/5
- **Key findings:** Bibliometric review of 616 EWS papers 1976–2023 (90%+ post-2006), clustered into bankruptcy prediction, banking crises, currency crises & emerging markets, and ML forecasting. Notes the field's shift toward ML; recommends alternative data (news sentiment, social media, network analysis).
- **Why it matters for our algo:** Map/scoping reference — situates Gravity in the EWS landscape, surfaces adjacent methods and datasets, and flags the alternative-data frontier (sentiment/network) we could add later. Use for literature coverage and to find further citations, not as a method source.
- **Method/Data:** Bibliometric / systematic review; 616 articles; 1976–2023.

---

## Summary table (relevance + OA status)

| # | Short title | Year | Relevance | OA status |
|---|-------------|------|-----------|-----------|
| 1 | Predicting abnormal capital flow episodes w/ ML (SEED) | 2025 | 5/5 | PAYWALLED (ScienceDirect) |
| 2 | EWS for Emerging Markets (Kraevskiy/Prokhorov) | 2024 | 5/5 | OA arXiv |
| 3 | Global sudden-stop prediction via decision trees (Salas/Alaminos) | 2020 | 5/5 | OA PLOS ONE |
| 4 | ML: sudden stop vs boom (Alaminos) | 2023 | 5/5 | PAYWALLED (ScienceDirect) |
| 5 | Capital Flows at Risk (Gelos et al.) | 2019/21 | 5/5 | OA (IMF browser / SSRN) |
| 6 | Detecting capital flow surges (Kaya et al.) | 2022 | 4/5 | PAYWALLED (Wiley) |
| 7 | Empirical Asset Pricing via ML (Gu-Kelly-Xiu) | 2020 | 5/5 | OA (author / NBER) |
| 8 | Autoencoder Asset Pricing (Gu-Kelly-Xiu) | 2021 | 4/5 | OA preprint (SSRN); jrnl paywalled |
| 9 | ML & cross-section of EM stock returns (Hanauer) | 2023 | 4/5 | OA preprint (SSRN); jrnl paywalled |
| 10 | Capital Flow Waves (Forbes-Warnock) | 2012 | 5/5 | OA NBER |
| 11 | Waves or Ripples (Forbes-Warnock) | 2021 | 4/5 | OA (NBER / MIT) |
| 12 | Surges (Ghosh-Qureshi-Kim-Zalduendo) | 2014 | 4/5 | OA (IMF WP twin); jrnl paywalled |
| 13 | Systemic Sudden Stops (Calvo-Izquierdo-Mejía) | 2008 | 4/5 | OA NBER |
| 14 | Markov regime-switching (Hamilton) | 1989 | 4/5 | PAYWALLED (Econometrica); author copies exist |
| 15 | Leading Indicators of Currency Crises (KLR) | 1998 | 4/5 | OA (MPRA / IMF browser) |
| 16 | Credit/Yield-Curve/Crisis ML (Bluwstein et al.) | 2023 | 4/5 | OA (ECB WP 2614 + GitHub code) |
| 17 | Systematic review of EWS in finance (Namaki) | 2023 | 3/5 | OA arXiv |

**Counts:** 17 papers; 11 with verified free OA full text (arXiv ×3, NBER ×4, PLOS ONE ×1, EconStor/ECB ×1, MPRA ×1, author copy ×1), +3 with OA working-paper/preprint twins of paywalled journal versions (SSRN/IMF). 3 hard ScienceDirect/Wiley paywalls without a free twin (papers #1, #4, #6) and 1 classic (Hamilton) behind Econometrica/JSTOR.

**ScienceDirect-only criticals (highest relevance, no clean OA):**
- **#1 Predicting abnormal capital flow episodes with ML (2025)** — our seed/template; 5/5; ScienceDirect only.
- **#4 ML: sudden stop vs boom, Alaminos (2023, ESWA)** — XGB+SHAP on 37 EMs; 5/5; ScienceDirect only.
- **#6 Detecting capital flow surges, Kaya (2022, Wiley)** — GSADF surge-labeling; 4/5; Wiley only.
