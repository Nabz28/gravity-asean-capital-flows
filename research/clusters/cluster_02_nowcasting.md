# Cluster 02 — Capital-Flow Nowcasting & High-Frequency Flow Data

**Project:** Gravity-ASEAN — detect capital flows (FX/equity/bonds) into ASEAN-6 and trade the price consequence of detected flow.

**Cluster scope:** Real-time tracking and nowcasting of cross-border portfolio flows; the usefulness and limits of high-frequency flow proxies (EPFR, IIF, single-country ETF creation/redemption, exchange foreign net-buy, bond foreign ownership); mixed-frequency (MIDAS) and dynamic-factor methods; the "flows-at-risk" quantile family; and the mechanical/benchmark-driven flow literature that gives us *exogenous, measurable* flow shocks to trade against.

**Counts:** 16 papers found · 16 with a usable OA PDF (1 institutional PDF behind a 403-for-bots gate but publicly downloadable in a browser; the published journal versions of several are ScienceDirect-paywalled — the working-paper OA version is given instead).

**Notation:** Links are the landing/abstract page. OA PDF is the direct PDF. Relevance is N/5 for *this* project (detecting flow + trading its price consequence in ASEAN).

---

### [1] Capital Flow Data — A Guide for Empirical Analysis and Real-Time Tracking (2020/2024) — Robin Koepke, Simon Paetzold · IMF Working Paper 20/171; published *International Journal of Finance & Economics* 2024
**Link:** https://www.imf.org/en/publications/wp/issues/2020/08/21/capital-flow-data-a-guide-for-empirical-analysis-and-real-time-tracking-49646
**OA PDF:** https://www.imf.org/-/media/files/publications/wp/2020/english/wpiea2020171-print-pdf.pdf
**Relevance:** 5/5
**Key findings:**
- The single best map of the capital-flow data universe: BoP vs. high-frequency proxies, common misconceptions, frequency/coverage trade-offs.
- Runs a nowcasting "horse race": high-frequency proxies (EPFR, IIF) have significant predictive content for BoP portfolio flows; EPFR reduces forecast errors ~80–90% vs. an AR benchmark.
- Releases the free "KP dataset" of monthly EM portfolio flows, BoP-consistent and built for academic use (an IIF-style series, but open).
- Documents exactly *what* EPFR/IIF measure (fund-level flows, not BoP residency) and where the proxy-vs-truth wedge comes from.
**Why it matters for our algo:** This is the anchor reference for our entire data layer. It tells us which proxy to trust at which frequency, how to map fund flows to BoP flows, and how to calibrate a nowcast bridge from daily/weekly proxy to monthly "true" flow — the exact backbone of Gravity's detection step.
**Method/Data:** Survey + empirical nowcasting horse-race; OLS/AR forecast-error comparison; EPFR, IIF, BoP, IIP.

---

### [2] Capital Flows at Risk: Taming the Ebbs and Flows (2019) — Gaston Gelos, Lucyna Górnicka, Robin Koepke, Ratna Sahay, Silvia Sgherri · IMF Working Paper 19/279; published *Journal of International Economics* 2022
**Link:** https://www.imf.org/en/publications/wp/issues/2019/12/20/capital-flows-at-risk-taming-the-ebbs-and-flows-48878
**OA PDF:** https://www.imf.org/-/media/files/publications/wp/2019/wpiea2019279-print-pdf.pdf
**Relevance:** 5/5
**Key findings:**
- Foundational "flows-at-risk" paper: predicts the *entire* future distribution of EM portfolio flows via quantile regression, not just the mean.
- Global financial conditions dominate the short-horizon left tail; domestic fundamentals/policy frameworks matter more at longer horizons and in the body of the distribution.
- Policy (FX intervention, macroprudential, capital-flow measures) reshapes the tails — a risk-management framework for flows.
**Why it matters for our algo:** Gives us the conditional-distribution view: when global conditions tighten, the left tail of ASEAN inflows fattens *predictably*. We can size positions and risk gates off the conditional quantiles, and treat a fattening left tail as a trade signal, not just a risk metric.
**Method/Data:** Panel quantile regression (growth-at-risk methodology ported to flows); EM portfolio flows, FCI/VIX, domestic structural and policy variables.
**Note:** Published JIE version is ScienceDirect-paywalled (S0022199621001355); IMF WP OA PDF above is the working version.

---

### [3] Capital Flows-at-Risk: Push, Pull and the Role of Policy (2020/2024) — Fernando Eguren-Martin, Cian O'Neill, Andrej Sokol, Lukas von dem Berge · Bank of England Staff WP 881 / ECB WP 2538; published *Journal of International Money and Finance* 2024
**Link:** https://www.bankofengland.co.uk/working-paper/2020/capital-flows-at-risk-push-pull-and-the-role-of-policy
**OA PDF:** https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2020/capital-flows-at-risk-push-pull-and-the-role-of-policy.pdf
**Relevance:** 5/5
**Key findings:**
- Characterizes the conditional distribution of EM capital flows from asset prices, with a focus on tail events.
- Separates push (global) vs. pull (domestic) factors across the distribution; both bite hardest in the *left tail*, and pull-factor effects are more persistent than push.
- Macroprudential and capital-flow-management measures shift the flow distribution.
**Why it matters for our algo:** The push/pull decomposition tells us which observable signals move the dangerous tail of ASEAN inflows, and the term structure of those effects tells us *how long* a detected push-shock should keep paying. Directly informs feature selection for the detection model.
**Method/Data:** Panel quantile regression on EM flows conditioned on financial asset prices; push (VIX, US rates) and pull (local) factors; term-structure of quantile effects.
**Note:** Published JIMF version ScienceDirect-paywalled (S0261560624001335); BoE and ECB working-paper OA PDFs are identical content and free. ECB mirror: https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2538~d2e03f67ce.en.pdf

---

### [4] Portfolio Capital Flows: A Simple Coincident Indicator for Emerging Markets (2014) — Julien Moussavi · Amundi Working Paper WP-045-2014 (SSRN 2468148)
**Link:** https://research-center.amundi.com/article/portfolio-capital-flows-simple-coincident-indicator-emerging-markets
**OA PDF:** https://research-center.amundi.com/files/nuxeo/dl/c5b4ceef-61fa-444a-9d2a-a88a6dafead7
**Relevance:** 5/5
**Key findings:**
- Builds a *simple* coincident EPFR-based proxy for gross EM portfolio flows when BoP is published 3–9 months late.
- The trend in EPFR tracks BoP flows best at the regional-aggregate and large-EM level (less reliable for small single countries).
- Constructs investor-sentiment indices from the proxy that carry information about EM asset returns.
**Why it matters for our algo:** This is essentially a minimal version of Gravity's nowcast: it shows the EPFR-to-BoP coincident mapping we need, *and* warns us it degrades for small individual markets (relevant for smaller ASEAN-6 names — argues for aggregating or supplementing with exchange net-buy/ETF data).
**Method/Data:** EPFR Global net bond/equity flows; trend extraction; coincident-indicator and sentiment-index construction; BoP cross-check.

---

### [5] How ETFs Amplify the Global Financial Cycle in Emerging Markets (2020) — Nathan Converse, Eduardo Levy-Yeyati, Tomás Williams · Fed International Finance Discussion Paper 1268; published *Review of Financial Studies* 2023
**Link:** https://www.federalreserve.gov/econres/ifdp/how-etfs-amplify-the-global-financial-cycle-in-emerging-markets.htm
**OA PDF:** https://www.federalreserve.gov/econres/ifdp/files/ifdp1268.pdf
**Relevance:** 5/5
**Key findings:**
- ETF flows are ~2.5x (equity) / ~2.25x (bond) more sensitive to global financial conditions than equivalent mutual-fund flows.
- Where ETFs hold a larger share of a country's market, total cross-border flows and returns become more sensitive to the global cycle — ETFs *amplify* the cycle.
- Identification controls for time-varying destination conditions, isolating the ETF channel.
**Why it matters for our algo:** Direct validation of our single-country-ETF-as-flow-proxy design. It says ETF flows are not just a proxy but a *leading amplifier* of the price consequence we want to trade — and quantifies which markets (high ETF share) will respond most. Core to the ETF creation/redemption signal.
**Method/Data:** Fund-level EPFR ETF vs. mutual-fund flows; panel with destination×time fixed effects; global FCI sensitivity.

---

### [6] The Portfolio Flows of International Investors, I (2001) — Kenneth A. Froot, Paul G. J. O'Connell, Mark S. Seasholes · NBER WP 6687; published *Journal of Financial Economics* 2001
**Link:** https://www.nber.org/papers/w6687
**OA PDF:** https://k-froot.com/wp-content/uploads/2025/09/institutional_portfolio_flows_and_international_investments.pdf
**Relevance:** 5/5
**Key findings:**
- The foundational microstructure-of-flows paper: 3M+ daily institutional trades (State Street) across 46 countries, 1994–1998.
- Flows are strongly persistent (decay slowly), trend-following (driven by past returns), and have regional factors.
- Inflows *forecast* future EM returns (but not developed-market returns); local price sensitivity to foreign inflows is positive; transitory inflows reverse.
**Why it matters for our algo:** This is the theoretical license for the whole strategy: detected foreign inflows predict EM returns, persist long enough to trade, and the price impact is real and partly transitory. The persistence/decay structure is exactly the holding-horizon prior Gravity needs.
**Method/Data:** Daily institutional flow data; persistence/autocorrelation, VAR of flows-and-returns, price-impact regressions.

---

### [7] Understanding Asian Equity Flows, Market Returns and Exchange Rates (2008) — Jacob Gyntelberg, Mico Loretan, Tientip Subhanij, Eric Chan · BIS Working Paper 245
**Link:** https://www.bis.org/publ/work245.htm
**OA PDF:** https://www.bis.org/publ/work245.pdf
**Relevance:** 5/5
**Key findings:**
- Studies daily foreign equity net-buy, returns and FX in Asian EMs (incl. Thailand) using exchange-level investor data.
- Equity portfolio flows, returns and the exchange rate move together at high frequency; flow innovations carry information for both returns and FX.
- Links the *measured exchange net-buy* (the exact data type Gravity uses for ASEAN exchanges) to the price/FX consequence.
**Why it matters for our algo:** This is the closest published analogue to Gravity's exchange-foreign-net-buy signal in our exact region. It validates that daily net-buy → equity return *and* FX moves jointly, supporting trading both the equity and FX leg off a single detected flow.
**Method/Data:** Daily exchange-settlement foreign net-buy data for Asian markets; VAR/structural analysis of flows, returns, FX.

---

### [8] International Asset Allocations and Capital Flows: The Benchmark Effect (2017) — Claudio Raddatz, Sergio L. Schmukler, Tomás Williams · published *Journal of International Economics* 108 (2017); WB Policy Research WP / HKIMR WP 141
**Link:** https://ideas.repec.org/a/eee/inecon/v108y2017icp413-430.html
**OA PDF:** https://tomas-williams.com/wp-content/uploads/2024/09/bencheffect.pdf
**Relevance:** 4/5
**Key findings:**
- Benchmark indices (MSCI EM, GBI-EM) mechanically drive both passive *and* active fund allocations and cross-border flows, independent of fundamentals.
- Index reweightings/upgrades (e.g., MSCI Israel EM→DM) produce large, predictable in/outflows on implementation dates.
- Establishes "benchmark effect" as a source of *exogenous, forecastable* flow.
**Why it matters for our algo:** Index-rebalancing dates give us pre-scheduled, fundamentals-free flow shocks into specific ASEAN markets — a clean event-study overlay where we *know* flow is coming. High-conviction trades around known MSCI/FTSE/GBI-EM reweights for Indonesia, Malaysia, Philippines, Thailand, Vietnam.
**Method/Data:** Monthly micro fund-level benchmark compositions and holdings 1996–2014; mutual-fund flow decomposition into active/passive/benchmark.
**Note:** Published JIE version ScienceDirect-paywalled (S0022199617300739); author OA PDF and World Bank OA PDF (https://openknowledge.worldbank.org/server/api/core/bitstreams/a1042793-1244-5aee-aa60-7985ffda7cd3/content) are free.

---

### [9] Capital Flows and Sovereign Debt Markets: Evidence from Index Rebalancings (2019) — Lorenzo Pandolfi, Tomás Williams · published *Journal of Financial Economics* 132(2) 2019
**Link:** https://ideas.repec.org/a/eee/jfinec/v132y2019i2p384-403.html
**OA PDF:** https://lorenzopandolfi.net/wp-content/uploads/2025/11/pandolfi_williams_2019.pdf
**Relevance:** 5/5
**Key findings:**
- Constructs "flows implied by rebalancings" (FIR) — *information-free* mechanical flows from the GBI-EM local-currency debt index.
- FIR raises government-bond returns, deepens debt-market liquidity, and *appreciates the local currency*.
- A causal, identified link from a measurable benchmark-driven flow to bond price + FX outcomes.
**Why it matters for our algo:** Gold-standard identification: a flow we can compute in advance (from index weights) that moves bonds *and* FX in ASEAN. This is the cleanest "detect the flow → trade the price consequence" template in the literature, spanning both the bond and FX legs Gravity wants.
**Method/Data:** GBI-EM index weights → mechanical FIR instrument; event-study/IV regressions on bond returns, market depth, exchange rates.
**Note:** Published JFE version ScienceDirect-paywalled (S0304405X18302976); author OA PDF above is free.

---

### [10] Push Factors and Capital Flows to Emerging Markets: Why Knowing Your Lender Matters More than Fundamentals (2019) — Eugenio Cerutti, Stijn Claessens, Damien Puy · IMF WP 15/127; published *Journal of International Economics* 119 (2019)
**Link:** https://www.imf.org/en/publications/wp/issues/2016/12/31/push-factors-and-capital-flows-to-emerging-markets-why-knowing-your-lender-matters-more-than-43099
**OA PDF:** https://www.imf.org/external/pubs/ft/wp/2015/wp15127.pdf
**Relevance:** 4/5
**Key findings:**
- Global push factors (VIX, US rates, global liquidity) explain a large, time-varying share of EM flow variation — but mainly for countries whose investor base is benchmark-driven / globally-funded.
- "Sensitivity to global push" depends on *who* the lenders/funds are, not just local fundamentals.
- Common global factor is strong for portfolio flows, weaker for FDI.
**Why it matters for our algo:** Tells us which ASEAN-6 markets will be most reactive to a detected global push shock (those with heavy benchmark/foreign-fund ownership), letting us condition signal strength on investor-base composition rather than treating all six markets alike.
**Method/Data:** Fund-level and country panel; common-factor extraction; push-factor sensitivity by investor type.

---

### [11] Structural Analysis with Mixed-Frequency Data: A MIDAS-SVAR Model of US Capital Flows (2018/2020) — Emanuele Bacchiocchi, Andrea Bastianin, Alessandro Missale, Eduardo Rossi · arXiv 1802.00793; published *Economic Modelling* 89 (2020)
**Link:** https://arxiv.org/abs/1802.00793
**OA PDF:** https://arxiv.org/pdf/1802.00793
**Relevance:** 4/5
**Key findings:**
- Builds a MIDAS-SVAR that mixes monthly drivers (monetary policy, volatility) with quarterly gross capital flows without temporal aggregation.
- An interest-rate shock's effect on gross inflows is larger the longer the lag between the shock month and quarter-end — frequency-mismatch matters for measured impact.
- Demonstrates structural identification under mixed frequency for flows specifically.
**Why it matters for our algo:** This is the methodological template for bridging our daily/weekly proxy data to lower-frequency "true" flow and macro drivers without throwing away timing information — the core econometrics of a nowcast-to-trade pipeline.
**Method/Data:** MIDAS-SVAR; mixed monthly/quarterly US gross capital flows + monetary/volatility drivers.
**Note:** Published Economic Modelling version ScienceDirect-paywalled (S0264999319302172); arXiv OA PDF is the working version.

---

### [12] Introducing EM Portfolio Flows Tracker 4.0 — Methodology Note (2021) — Institute of International Finance (IIF) Research
**Link:** https://www.iif.com/Research/Capital-Flows-and-Debt/Capital-Flows-Tracker
**OA PDF:** https://www.iif.com/portals/0/Files/portfolio_flows_tracker_4.0_methodology_note.pdf
**Relevance:** 4/5
**Key findings:**
- Documents how the IIF daily EM portfolio-flow tracker is built: country-level daily flows, EM bond issuance, EM equity performance, covering ~25 key EMs (incl. several ASEAN).
- Tracker 4.0 expands the daily series set and improves the nowcast mapping to monthly flows.
- These daily proxies flagged the March-2020 COVID reversal *before* official data.
**Why it matters for our algo:** Gives us the production blueprint and benchmark for a daily EM-flow nowcast (what inputs, what countries, how aggregated). The IIF tracker is the commercial system Gravity is effectively rebuilding open-source for ASEAN; matching/benchmarking against it is a natural validation step.
**Method/Data:** Daily country-level portfolio flow inputs, bond issuance, equity performance; nowcast bridge to monthly.

---

### [13] Emerging Market Local Currency Bond Yields and Foreign Holdings — A Fortune or Misfortune? (2014) — Christian Ebeke, Yinqiu Lu · IMF WP 14/29; published *Journal of International Money and Finance* 2015
**Link:** https://www.imf.org/en/publications/wp/issues/2016/12/31/emerging-market-local-currency-bond-yields-and-foreign-holdings-a-fortune-or-misfortune-41349
**OA PDF:** https://www.imf.org/external/pubs/ft/wp/2014/wp1429.pdf
**Relevance:** 4/5
**Key findings:**
- Higher foreign holdings of EM local-currency government bonds lower yields in normal times (the "fortune").
- But high foreign ownership raises yield *volatility* and exposure to global shocks (the "misfortune") — a level-vs-tail trade-off.
- Quantifies the foreign-ownership → yield mapping in an EM panel.
**Why it matters for our algo:** Directly underpins Gravity's bond leg using bond foreign-ownership data: it gives the sign and rough magnitude of how detected foreign bond flows move local yields, and warns that the relationship is state-dependent (stronger/riskier when foreign ownership is already high) — important for ASEAN markets like Indonesia and Malaysia with large foreign bond shares.
**Method/Data:** Panel of EM local-currency bond markets; foreign-holding share vs. yield level and volatility regressions.
**Note:** Published JIMF version ScienceDirect-paywalled (S0261560615001217); IMF WP OA PDF is free.

---

### [14] Modelling the Time-Varying Determinants of Portfolio Flows to Emerging Markets (2012) — Fernando Fratzscher, Marcel Fratzscher / [ECB authors: Roland Beck et al.] · ECB Working Paper 1468
**Link:** https://ideas.repec.org/p/ecb/ecbwps/20121468.html
**OA PDF:** https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1468.pdf
**Relevance:** 4/5
**Key findings:**
- Models EM portfolio flows with time-varying (rolling/regime) coefficients — the push/pull mix is *not* stable through time.
- Global risk and liquidity dominate in crisis regimes; domestic pull factors matter more in calm regimes.
- Uses EPFR-type fund-flow data at higher frequency than BoP.
**Why it matters for our algo:** Warns that a fixed-coefficient detection model will mis-fire across regimes; argues for time-varying or regime-switching weights in Gravity's flow-to-price mapping. Reinforces conditioning signals on the prevailing global-risk regime.
**Method/Data:** Time-varying-parameter / rolling regressions of EM portfolio flows on push/pull factors; EPFR-type data.
**Note:** Author attribution is the ECB WP 1468 team — verify exact author list on the landing page before citing in print.

---

### [15] Capital Flows to Emerging Markets: Disentangling Quantities from Prices (2026) — Andrés Fernández, Alessandro Vicondoa et al. · IMF Working Paper 2026
**Link:** https://www.imf.org/en/publications/wp/issues/2026/03/27/capital-flows-to-emerging-markets-disentangling-quantities-from-prices-575061
**OA PDF:** https://www.imf.org/en/publications/wp/issues/2026/03/27/capital-flows-to-emerging-markets-disentangling-quantities-from-prices-575061
**Relevance:** 4/5
**Key findings:**
- Uses a dynamic factor model with sign/zero restrictions to separate *quantity* (flow) shocks from *price* (return/spread) shocks in EM capital flows.
- Identifies common vs. idiosyncratic demand/supply shocks driving the joint flow–price dynamics.
- Recovers latent common factors from net flows + country spreads.
**Why it matters for our algo:** Gravity's whole thesis is "detect the flow, trade the price." This paper formally separates the flow shock from the price shock and shows their joint dynamics — exactly the identification problem we face when deciding whether an observed price move already reflects flow (too late) or is still to come (tradeable).
**Method/Data:** Dynamic factor model with sign/zero restrictions; EM net capital flows + sovereign spreads.
**Note:** Recent (2026) IMF WP — confirm final author list and any companion PDF link on the IMF landing page; abstract page is the canonical link.

---

### [16] Machine-Learning Growth-at-Risk (2025) — [IMF authors] · arXiv 2506.00572 (IMF working paper)
**Link:** https://arxiv.org/abs/2506.00572
**OA PDF:** https://arxiv.org/pdf/2506.00572
**Relevance:** 3/5
**Key findings:**
- Replaces linear quantile regression in the at-Risk framework with machine-learning quantile methods (gradient boosting / quantile forests), improving tail forecasts.
- Captures nonlinear and interaction effects between global and domestic conditions that linear flows/growth-at-risk miss.
- Method is directly portable from growth-at-risk to flows-at-risk.
**Why it matters for our algo:** Points the way to upgrading the flows-at-risk left-tail detector (papers [2],[3]) from linear quantile regression to ML quantile models — likely to sharpen the conditional left-tail signal we use to size and gate ASEAN positions.
**Method/Data:** ML quantile regression (boosted trees / quantile random forests) vs. linear QR; macro-financial panel.
**Note:** Confirm exact authors and whether the at-Risk object is growth or also extended to flows before citing; arXiv version is OA.

---

## Cluster usage notes for Gravity-ASEAN

- **Detection layer (proxy → true flow):** [1] (the map), [4] (EPFR coincident nowcast, with a small-market caveat), [12] (IIF production blueprint). [11] gives the mixed-frequency bridge econometrics.
- **Data-source validation:** [5] (single-country ETFs as amplifying flow proxy), [7] (exchange foreign net-buy → return+FX in Asia), [13] (bond foreign ownership → yields). These three map one-to-one onto Gravity's three flow data sources.
- **Tail/risk conditioning:** [2], [3] (flows-at-risk), [16] (ML upgrade), [10], [14] (regime/investor-base conditioning of push sensitivity).
- **Cleanest "trade the consequence" templates:** [6] (inflows forecast EM returns, persistence), [8] + [9] (mechanical benchmark/index-rebalancing flows that move equity, bonds, and FX with clean identification). These are the highest-conviction, most directly tradeable mechanisms in the cluster.
