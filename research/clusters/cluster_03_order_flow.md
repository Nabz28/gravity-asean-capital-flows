# Cluster 03 — Order Flow & Microstructure Price Impact

**Theme:** FX & equity order flow → returns; market-microstructure price impact; institutional / cross-border flow persistence.

**Why this cluster is the foundation of Gravity-ASEAN:** Our core thesis is that flows have a **persistent, gradual price impact**, so we detect flow and trade the price it pushes (alpha A1 = flow-momentum). This cluster is the empirical and theoretical bedrock for "order flow → return," "price impact is permanent and concave," and "institutional/foreign flows are autocorrelated and predict returns" — exactly the mechanism the algo monetizes, including in Asian emerging markets.

Papers ordered roughly by centrality to the flow→return-impact mechanism. Relevance is scored N/5 for *our* algo, not for the literature in general.

---

### [1] Order Flow and Exchange Rate Dynamics (2002) — Martin D. D. Evans, Richard K. Lyons · Journal of Political Economy 110(1), 170–180
- **Link:** https://www.journals.uchicago.edu/doi/10.1086/324391 (JPE, paywalled) · NBER WP 7317: https://www.nber.org/papers/w7317
- **OA PDF:** https://faculty.georgetown.edu/evansm1/wpapers_files/orderflow.pdf (author-hosted, verified resolves)
- **Relevance:** 5/5
- **Key findings:**
  - A microstructure-augmented exchange-rate model where daily order flow (signed interdealer trades) is the key regressor explains **>60% of daily DM/$ and ¥/$ changes** — versus ~0% for macro models.
  - Order flow is the proximate causal driver: it conveys dispersed information about fundamentals into price.
  - Price impact of order flow is statistically and economically large and persistent at the daily horizon, not transient noise.
  - Establishes the "hybrid micro-macro" framework: macro fundamentals act *through* order flow.
- **Why it matters for our algo:** This is the seed result that legitimizes the entire thesis — signed flow has first-order, persistent explanatory power for FX returns. It is the canonical citation that "detect the flow → capture the price move" is real, not a microstructure curiosity.
- **Method/Data:** Reduced-form + structural portfolio-shifts model; 4 months of Reuters D2000-1 interdealer order flow (1996) for DM/$ and ¥/$; daily OLS regressions, R² decomposition.

---

### [2] A Flow-Based Explanation for Return Predictability (2012) — Dong Lou · Review of Financial Studies 25(12), 3457–3489
- **Link:** https://academic.oup.com/rfs/article/25/12/3457/1582793 (RFS, paywalled)
- **OA PDF:** https://personal.lse.ac.uk/loud/flows.pdf (author-hosted, verified ~609KB PDF)
- **Relevance:** 5/5
- **Key findings:**
  - Mutual-fund flow-induced trading (FIT) is **persistent and predictable** — flows beget mechanical, repeated trading in the same stocks across quarters.
  - This persistent flow demand causes price pressure that **continues to push prices in the same direction**, then partially reverses at long horizons — the exact "gradual impact then decay" shape.
  - FIT can fully account for mutual-fund performance persistence / "smart money," and partially explains stock-price momentum.
  - Quantifies the multi-period price impact of a predictable demand stream.
- **Why it matters for our algo:** The cleanest equity-side proof of our mechanism: predictable institutional flow → persistent same-direction price drift → tradable momentum, with eventual reversal that bounds holding period. Directly informs A1 horizon and exit timing.
- **Method/Data:** US mutual-fund holdings & flows (1980–2006); constructs flow-induced trading measure; Fama-MacBeth and calendar-time portfolio tests.

---

### [3] The Inelastic Markets Hypothesis (2021/2024) — Xavier Gabaix, Ralph S. J. Koijen · NBER WP 28967 (rev. in QJE)
- **Link:** https://www.nber.org/papers/w28967
- **OA PDF:** https://www.nber.org/system/files/working_papers/w28967/w28967.pdf (NBER, verified)
- **Relevance:** 5/5
- **Key findings:**
  - Aggregate equity markets are **macro-inelastic**: investing $1 of flow into the market raises aggregate market value by **~$3–$5** (multiplier M ≈ 5).
  - Demand/flow shocks — not just news — are a first-order driver of prices and volatility.
  - Provides a granular-instrumental-variables (GIV) identification of the flow→price multiplier, addressing endogeneity of flow.
  - Price impact of flows is large and does not quickly mean-revert at the aggregate level.
- **Why it matters for our algo:** Supplies the theoretical *magnitude* and identification logic for why flows move prices a lot and persistently. The GIV method is a candidate tool for cleanly estimating flow→return elasticities in ASEAN markets where flow is partly endogenous to returns.
- **Method/Data:** US aggregate equity flows & valuations; GIV from fund/sector flows; structural demand-system estimation.

---

### [4] Currency Returns, Intrinsic Value, and Institutional-Investor Flows (2005) — Kenneth A. Froot, Tarun Ramadorai · Journal of Finance 60(3), 1535–1566
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.2005.00769.x (JF, paywalled) · NBER WP 9101: https://www.nber.org/papers/w9101
- **OA PDF:** https://www.tarunramadorai.com/TarunPapers/froot_ramadorai.pdf (author-hosted, verified ~291KB PDF)
- **Relevance:** 5/5
- **Key findings:**
  - Decomposes currency returns into permanent (intrinsic-value) and transitory (expected-return) components using institutional FX flows.
  - Institutional-investor flows **carry information for future short-horizon excess currency returns** — flows lead returns at short horizons.
  - Flows correlate with the *transitory* component: flow-driven moves partly reverse, while fundamentals drive the permanent component.
  - Strong contemporaneous flow–return covariation plus short-horizon predictability.
- **Why it matters for our algo:** Directly on-thesis for FX: cross-border institutional flow has persistent short-run price impact and predicts returns. The permanent/transitory split tells us flow-momentum alpha is real but mean-reverting — defining the optimal horizon and warning against overholding.
- **Method/Data:** State Street custodial FX flow data (~$0.5–1 trillion AUM), daily, 19+ currencies, 1994–2001; VAR / permanent-transitory decomposition.

---

### [5] Information Flows in Foreign Exchange Markets: Dissecting Customer Currency Trades (2016) — Lukas Menkhoff, Lucio Sarno, Maik Schmeling, Andreas Schrimpf · Journal of Finance 71(2), 601–634
- **Link:** https://onlinelibrary.wiley.com/doi/10.1111/jofi.12378 (JF, paywalled)
- **OA PDF:** https://www.bis.org/publ/work405.pdf (BIS WP 405, verified)
- **Relevance:** 5/5
- **Key findings:**
  - Disaggregated customer order flow (asset managers, hedge funds, corporates, etc.) **forecasts currency excess returns** — flow predicts returns out of sample.
  - Different customer segments have opposite, informative footprints: financial customers' flow predicts *positive* future returns (informed), corporates the opposite.
  - A portfolio long currencies bought by financial customers / short those sold earns significant returns.
  - Order flow information is gradually impounded — consistent with persistent impact.
- **Why it matters for our algo:** Shows that segment-resolved flow is the alpha source, and that the predictive content is *persistent and tradable*. Tells us to weight flows by counterparty type — financial/"smart" flow is the signal we want to detect and front-run in ASEAN.
- **Method/Data:** Proprietary disaggregated customer FX flow from a top FX bank, 15 currencies, 2001–2011; predictive regressions, tradable portfolio sorts.

---

### [6] Order Flow and Exchange Rate Dynamics in Electronic Brokerage System Data (2008) — David Berger, Alain Chaboud, Sergey Chernenko, Edward Howorka, Jonathan Wright · Journal of International Economics 75(1), 93–109
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0022199607001316 (ScienceDirect, paywalled)
- **OA PDF:** https://www.federalreserve.gov/pubs/ifdp/2005/830/revision/ifdp830r.pdf (Fed IFDP 830, verified)
- **Relevance:** 5/5
- **Key findings:**
  - Confirms the strong contemporaneous order-flow–return relationship on a *vastly* larger sample: 6 years (1999–2004) of 1-minute EBS data covering the majority of global interdealer EUR/USD & USD/JPY trades.
  - The flow–return association is **robust across frequencies** (1-min to monthly) but the coefficient (price impact per unit flow) **declines as horizon lengthens** — impact is largest at high frequency.
  - Establishes that the Evans-Lyons result is not a small-sample artifact.
  - Documents how much of return variance flow explains at each sampling interval.
- **Why it matters for our algo:** Validates flow→return at the high frequencies our detector operates at, and characterizes how price impact decays with horizon — essential for calibrating signal half-life and trade horizon.
- **Method/Data:** EBS interdealer order flow & quotes, 1-minute, EUR/USD & USD/JPY, 1999–2004; regressions across aggregation frequencies.

---

### [7] Big Fish in Small Ponds: The Trading Behavior and Price Impact of Foreign Investors in Asian Emerging Equity Markets (2005) — Anthony Richards · Journal of Financial and Quantitative Analysis 40(1), 1–27
- **Link:** https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/big-fish-in-small-ponds-the-trading-behavior-and-price-impact-of-foreign-investors-in-asian-emerging-equity-markets/E0BD453E7759C9FB2FA2999BAE20DE7B (JFQA, paywalled)
- **OA PDF:** https://www.rba.gov.au/publications/rdp/2004/pdf/rdp2004-05.pdf (RBA RDP 2004-05, verified)
- **Relevance:** 5/5
- **Key findings:**
  - Foreign-investor net flows into six Asian EM equity markets (Indonesia, Korea, Philippines, Taiwan, Thailand, + Korea) exhibit **positive feedback trading** w.r.t. both global and domestic returns and are **highly persistent**.
  - Price impact of foreign flows is **much larger** than prior estimates — foreigners are "big fish" whose flows move these comparatively shallow markets.
  - Daily foreign flows are autocorrelated and have a measurable, lasting impact on local prices.
- **Why it matters for our algo:** This is the single most ASEAN-relevant paper in the cluster — direct evidence that in exactly our target markets (incl. Indonesia, Thailand, Philippines) foreign flow is persistent and has outsized, detectable price impact. The core empirical case that Gravity-ASEAN's edge exists.
- **Method/Data:** Daily aggregate foreign-investor buy/sell data from 6 Asian EM exchanges, ~1999–2002; feedback-trading and price-impact regressions.

---

### [8] Continuous Auctions and Insider Trading (1985) — Albert S. Kyle · Econometrica 53(6), 1315–1335
- **Link:** https://www.jstor.org/stable/1913210 (Econometrica, paywalled) · https://www.econometricsociety.org/publications/econometrica/1985/11/01/continuous-auctions-and-insider-trading
- **OA PDF:** https://people.duke.edu/~qc2/BA532/1985%20EMA%20Kyle.pdf (Duke course host, verified link)
- **Relevance:** 5/5
- **Key findings:**
  - Foundational model where a single informed trader's order flow moves price linearly: **ΔP = λ × (order flow)**, with λ ("Kyle's lambda") the price-impact / illiquidity parameter.
  - Information is incorporated into price gradually as the insider trades slowly to disguise demand — formalizes *persistent, gradual* price impact.
  - Market depth 1/λ is endogenous to information asymmetry and noise-trader volume.
  - Provides the canonical structural definition of price impact still used today.
- **Why it matters for our algo:** The theoretical backbone of "flow moves price." Kyle's λ is literally the quantity our algo is betting is positive and persistent; the gradual-information-incorporation result is *why* flow-momentum exists rather than instantaneous repricing.
- **Method/Data:** Theory — dynamic/continuous-auction model with insider, noise traders, competitive risk-neutral market makers; closed-form equilibrium.

---

### [9] Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders (1985) — Lawrence R. Glosten, Paul R. Milgrom · Journal of Financial Economics 14(1), 71–100
- **Link:** https://www.sciencedirect.com/science/article/pii/0304405X85900443 (ScienceDirect; this one is OA/free on SD)
- **OA PDF:** https://www.edegan.com/pdfs/Glosten%20Milgrom%20(1985)%20-%20Bid%20Ask%20and%20Transaction%20Prices%20in%20a%20Specialist%20Market%20with%20Heterogeneously%20Informed%20Trades.pdf (mirror)
- **Relevance:** 4/5
- **Key findings:**
  - Adverse-selection theory of the spread: each trade revises the market maker's beliefs, so **order flow permanently moves the quote midpoint** (information component of the spread).
  - Even a risk-neutral, zero-profit market maker must charge a spread because some order flow is informed.
  - Trade direction is informative; sequential trades produce a martingale price that drifts with signed flow.
- **Why it matters for our algo:** Complements Kyle — explains the *permanent* (information) component of price impact at the single-trade level. Justifies treating signed trade flow as a belief-updating signal whose impact does not reverse, which is what flow-momentum harvests.
- **Method/Data:** Theory — sequential-trade model with informed and liquidity traders, Bayesian market maker.

---

### [10] Measuring the Information Content of Stock Trades (1991) — Joel Hasbrouck · Journal of Finance 46(1), 179–207
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1991.tb03749.x (JF, paywalled)
- **OA PDF:** Not freely hosted by author; closest free reads: https://www.semanticscholar.org/paper/175830f91b916ef57aa54474bb0c676874ddb9a6 (Semantic Scholar landing) — **PAYWALLED at JF**; see also companion RFS 1991 paper below.
- **Relevance:** 5/5
- **Key findings:**
  - Introduces a **trade–quote VAR** to measure the *ultimate* (cumulative, long-run) price impact of a trade innovation — the standard empirical price-impact estimator.
  - A trade's full price impact **arrives with a protracted lag**, not instantly — direct evidence of *gradual* impact.
  - Price impact is a **positive, concave function of trade size**; larger and wide-spread-context trades have bigger permanent impact; asymmetries larger for small firms.
- **Why it matters for our algo:** Gives us the empirical machinery (impulse-response of price to signed-flow shocks) to *measure* and forecast the persistent component of impact in ASEAN names, and the stylized facts (lagged, concave impact) that shape position sizing and signal decay.
- **Method/Data:** NYSE trade & quote data; vector autoregression of signed trades and quote revisions; impulse-response decomposition.

---

### [11] International Order Flows: Explaining Equity and Exchange Rate Returns (2010) — Peter Dunne, Harald Hau, Michael J. Moore · Journal of International Money and Finance 29(2), 358–386
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0261560608001769 (ScienceDirect, paywalled)
- **OA PDF:** https://www.banqueducanada.ca/wp-content/uploads/2010/08/hau_dunne_moore.pdf (Bank of Canada, verified)
- **Relevance:** 4/5
- **Key findings:**
  - A two-country structural model links **equity-market order flow jointly to equity returns AND exchange-rate returns** — cross-border equity flow drives FX.
  - Constructs daily aggregate order flow from ~800 million US equity trades; home/foreign flows explain a meaningful share of both return series.
  - Formalizes the channel by which equity portfolio rebalancing flows spill into currency price impact.
- **Why it matters for our algo:** Bridges the equity-flow and FX-flow halves of Gravity-ASEAN — foreign equity inflows mechanically push both the local equity index and the currency. Supports a unified cross-asset flow signal (buy equities + buy FX when foreign inflow detected).
- **Method/Data:** Daily constructed equity order flow (800M trades), equity & FX returns; structural + reduced-form estimation.

---

### [12] Price Discovery in the U.S. Treasury Market: The Impact of Orderflow and Liquidity on the Yield Curve (2004) — Michael W. Brandt, Kenneth A. Kavajecz · Journal of Finance 59(6), 2623–2654
- **Link:** https://onlinelibrary.wiley.com/doi/full/10.1111/j.1540-6261.2004.00711.x (JF, paywalled) · NBER WP 9529: https://www.nber.org/papers/w9529
- **OA PDF:** https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/0214.pdf (Wharton Rodney White Center)
- **Relevance:** 4/5
- **Key findings:**
  - Order-flow imbalances explain **up to 26% of daily yield variation** on no-announcement days.
  - The effect of order flow on yields is **permanent** and **strongest when liquidity is low** — impact scales with market thinness.
  - Price discovery via flow is concentrated at specific curve points and propagates across maturities.
- **Why it matters for our algo:** Extends the flow→return-impact result to fixed income and, crucially, shows impact is **larger in low-liquidity conditions** — a direct read-across to shallow ASEAN markets where our edge should be biggest. Reinforces conditioning signal strength on liquidity.
- **Method/Data:** US Treasury interdealer (GovPX) order flow & quotes, 1992–2000; daily yield-curve regressions, liquidity interactions.

---

### [13] Understanding Order Flow (2006) — Martin D. D. Evans, Richard K. Lyons · International Journal of Finance & Economics 11(1), 3–23
- **Link:** https://onlinelibrary.wiley.com/doi/10.1002/ijfe.287 (IJFE, paywalled) · NBER WP 11748: https://www.nber.org/papers/w11748
- **OA PDF:** https://faculty.georgetown.edu/evansm1/wpapers_files/understandingv3.pdf (author-hosted)
- **Relevance:** 4/5
- **Key findings:**
  - Builds a model of **end-user (customer) order flow** and shows the price impact per dollar **differs sharply across customer segments** (e.g., financial vs. corporate vs. unleveraged).
  - Flow transmits dispersed information about future fundamentals and risk preferences into price over time.
  - Reconciles puzzles about why flow forecasts returns at multiple horizons.
- **Why it matters for our algo:** Theoretical justification for segment-weighting flows (mirrors Menkhoff et al.) and for the persistence of flow's forecasting power beyond the trading day — the basis for holding flow-momentum positions over days, not just intraday.
- **Method/Data:** Structural micro model + Citibank end-user customer flow across segments; multi-horizon price-impact estimation.

---

### [14] Exchange Rate Forecasting, Order Flow and Macroeconomic Information (2010) — Dagfinn Rime, Lucio Sarno, Elvira Sojli · Journal of International Economics 80(1), 72–88
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0022199609000464 (ScienceDirect, paywalled)
- **OA PDF:** https://www.bankofcanada.ca/wp-content/uploads/2010/09/rime2.pdf (Bank of Canada, verified)
- **Relevance:** 5/5
- **Key findings:**
  - Order flow is **linked to current and expected future macro fundamentals** and **profitably forecasts risk-adjusted currency returns out of sample**.
  - A flow-based trading strategy generates economically significant, risk-adjusted excess returns — beating the random walk.
  - Provides explicit out-of-sample / portfolio-return evidence (not just in-sample R²).
- **Why it matters for our algo:** This is the most direct "flow → tradable, OOS-profitable return" evidence in FX. It is essentially a prototype of the A1 flow-momentum strategy, complete with risk adjustment — a template for our backtest design and benchmark.
- **Method/Data:** EBS interdealer order flow, 3 major USD pairs, 1999–2007; out-of-sample forecasting, Sharpe-ratio / portfolio evaluation, link to macro announcements.

---

### [15] Foreign Exchange Order Flow as a Risk Factor (2025) — Craig Burnside, Mario Cerrato, Zhekai Zhang · Journal of Financial and Quantitative Analysis (forthcoming)
- **Link:** https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/foreign-exchange-order-flow-as-a-risk-factor/FACDBE02E8DE3FEFC164532579DFA286 (JFQA, paywalled) · NBER WP 27199: https://www.nber.org/papers/w27199
- **OA PDF:** https://www.nber.org/system/files/working_papers/w27199/w27199.pdf (NBER, verified)
- **Relevance:** 4/5
- **Key findings:**
  - Constructs an aggregate **order-flow risk factor** that prices the cross-section of currency returns sorted on carry (forward discount) and momentum.
  - Financial customers act as **risk-takers / informed**, nonfinancial customers as **liquidity providers** — segment asymmetry again.
  - Links microstructure order flow to risk-based asset pricing, embedding flow in a cross-sectional factor model.
- **Why it matters for our algo:** Recent (2025) confirmation that aggregated flow is a *priced, cross-sectionally robust* return driver tied to carry and momentum — the families Gravity-ASEAN trades. Suggests our flow signal is partly a compensated risk factor, informing how to size it within a factor-aware portfolio.
- **Method/Data:** Disaggregated customer FX order flow; cross-sectional currency-return factor models, carry/momentum-sorted portfolios.

---

### [16] The Portfolio Flows of International Investors (2001) — Kenneth A. Froot, Paul G. J. O'Connell, Mark S. Seasholes · Journal of Financial Economics 59(2), 151–193
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X00000842 (ScienceDirect, paywalled) · NBER WP 6687: https://www.nber.org/papers/w6687
- **OA PDF:** Author landing (k-froot.com/the-portfolio-flows-of-international-investors/) and NBER WP 6687 (https://www.nber.org/papers/w6687) — working-paper text free via NBER; **journal version PAYWALLED (ScienceDirect)**.
- **Relevance:** 5/5
- **Key findings:**
  - Cross-border institutional inflows are **strongly positively autocorrelated / persistent** — flows trend for many days.
  - Inflows **positively forecast future returns** in many (especially emerging) markets; flows are positive-feedback (trend-following) w.r.t. past returns.
  - Flows have **persistent price impact**, with the effect notably stronger and longer-lived in **emerging markets**.
- **Why it matters for our algo:** Foundational evidence for *persistence of institutional flow itself* (the autocorrelation our detector exploits) and for flow→future-return predictability concentrated in EM — the statistical premise of Gravity-ASEAN. Pairs with Richards (2005) for the EM/Asia case.
- **Method/Data:** State Street daily cross-border portfolio flows, 44 countries (developed + emerging), 1994–1998; VARs, persistence and predictability regressions.

---

### [17] How Markets Slowly Digest Changes in Supply and Demand (2009) — Jean-Philippe Bouchaud, J. Doyne Farmer, Fabrizio Lillo · Handbook of Financial Markets: Dynamics and Evolution (ch.) / arXiv 0809.0822
- **Link:** https://www.sciencedirect.com/science/article/pii/B9780123742582500063 (Handbook chapter, paywalled)
- **OA PDF:** https://arxiv.org/pdf/0809.0822 (arXiv, verified OA)
- **Relevance:** 4/5
- **Key findings:**
  - Order flow is a **long-memory (highly persistent) process**: signed flow is autocorrelated over very long lags because large orders are split and executed incrementally over days/weeks.
  - Market impact is **concave in size** and **decays slowly**; revealed liquidity is far smaller than latent liquidity.
  - Reconciles persistent order-flow autocorrelation with near-efficient prices via a "history-dependent, transient impact" framework.
- **Why it matters for our algo:** Provides the microstructure mechanism for *why flow is autocorrelated and impact is gradual* — institutional order-splitting. This is the physical justification for flow-momentum: detecting one slice of a parent order predicts more slices (and more impact) to come.
- **Method/Data:** Survey + empirical synthesis; high-frequency limit-order-book and signed-trade data across equity markets; long-memory and impact-function estimation.

---

## Coverage notes
- **Strongly on-thesis (5/5):** Evans-Lyons 2002 [1], Lou 2012 [2], Gabaix-Koijen [3], Froot-Ramadorai [4], Menkhoff et al. [5], Berger et al. [6], Richards [7], Kyle [8], Hasbrouck 1991 [10], Rime-Sarno-Sojli [14], Froot-O'Connell-Seasholes [16].
- **ASEAN/EM-specific:** Richards 2005 [7] (Indonesia, Thailand, Philippines, Korea, Taiwan) and Froot-O'Connell-Seasholes [16] (44-country incl. EM) are the directly transferable empirical anchors.
- **ScienceDirect-only / hardest to OA:** Hasbrouck 1991 [10] (JF — no free author PDF found), Froot-O'Connell-Seasholes 2001 [16] (journal on SD; NBER WP 6687 is the free substitute), Payne 2003 (excluded from list — ScienceDirect-only, fully paywalled). Dunne-Hau-Moore [11], Rime et al. [14], Berger et al. [6] are SD-published but have verified central-bank/Fed OA working-paper PDFs.
