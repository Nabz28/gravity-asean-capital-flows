# Cluster 05 — ETF & Mutual-Fund Flows as Flow Signals + Primary-Market Mechanics

**Project:** Gravity-ASEAN — cross-border liquidity detection.
**Why this cluster matters:** The core data unlock is using US-listed single-country EM ETFs (EIDO, EWM, THD, EPHE, VNM, EWS) where the daily change in shares-outstanding (creation/redemption) is a free, high-frequency proxy for foreign portfolio flow into each country, and the ETF price-minus-NAV premium/discount is a foreign-demand sentiment gauge. This cluster establishes (a) that ETF creation/redemption flows are a clean measure of non-fundamental / sentiment-driven demand, (b) that such flows and ETF order imbalances *predict* underlying (and MSCI index) returns, (c) that benchmark/index-driven flows move EM asset prices and FX independent of fundamentals, and (d) that EM country-ETF flows are the channel through which the global financial cycle (VIX/US monetary policy) transmits into local markets — the exact mechanism Gravity is trying to detect and front-run.

Relevance scale: 5/5 = directly validates our signal construction or predictive claim; 3/5 = strong supporting mechanism/context; lower = background.

---

## 1. Converse, Levy-Yeyati & Williams (2023) — "How ETFs Amplify the Global Financial Cycle in Emerging Markets"
*Review of Financial Studies* 36(9), 3423–3462.

- **Link:** https://academic.oup.com/rfs/article-abstract/36/9/3423/7048682
- **OA PDF:** https://www.federalreserve.gov/econres/ifdp/files/ifdp1268.pdf (Fed IFDP 1268 working-paper version, verified live, 1.2MB) — also SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3625087 and SCU mirror https://www.scu.edu/media/leavey-school-of-business/economics/wcwif/ConverseLevy-YeyatiWilliams.pdf
- **Relevance:** 5/5
- **Key findings:** Equity (bond) ETF flows are ~2.5x (2.25x) more sensitive to the global financial cycle than the corresponding mutual-fund flows. In countries where ETFs hold a larger share of the equity market, *aggregate* portfolio inflows AND equity returns become more sensitive to global financial conditions (VIX, risk aversion, US monetary shocks). The amplification is traced to ETFs' shorter-horizon clientele that trades more aggressively on shocks.
- **Why it matters for our algo:** This is the keystone empirical justification for Gravity. It proves that single-country EM ETF flows are not just a noisy proxy but an *amplified, leading* channel of the global financial cycle into local markets — i.e., the very signal we extract from shares-outstanding will carry more information than slower official BOP/portfolio data. Directly motivates weighting ETF-derived flow heavily and treating high-ETF-share countries (Indonesia/EIDO, etc.) as more GFC-sensitive.
- **Method/Data:** EPFR fund-level investor-flow data, equity + bond, EM panel; ETF vs mutual-fund comparison; sensitivity regressions on global factors with country ETF-ownership-share interaction.

---

## 2. Ben-David, Franzoni & Moussawi (2018) — "Do ETFs Increase Volatility?"
*Journal of Finance* 73(6), 2471–2535.

- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.12727
- **OA PDF:** NBER WP 20071 https://www.nber.org/papers/w20071 — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1967599
- **Relevance:** 5/5
- **Key findings:** Stocks with higher ETF ownership exhibit higher volatility. Liquidity shocks to ETFs propagate to underlying securities via the arbitrage (creation/redemption) channel, introducing non-fundamental volatility. ETF ownership increases negative autocorrelation (mean reversion) in underlying prices; high-ETF-ownership stocks earn a volatility risk premium (~56 bps/month).
- **Why it matters for our algo:** Establishes the *transmission mechanism* — ETF primary-market activity literally pushes the underlying basket around. This is what makes daily creation/redemption a real economic flow into the country, not a paper artifact. The documented short-horizon mean reversion is a caution: our flow signal may have a reversal component we should model (signal decay / horizon selection).
- **Method/Data:** US equity ETFs; exogenous index-membership changes for identification; ETF ownership → volatility/autocorrelation regressions.

---

## 3. Brown, Davies & Ringgenberg (2021) — "ETF Arbitrage, Non-Fundamental Demand, and Return Predictability"
*Review of Finance* 25(4), 937–972.

- **Link:** https://academic.oup.com/rof/article-abstract/25/4/937/5919085
- **OA PDF:** https://assets.super.so/e46b77e7-ee08-445e-b43f-4ffd88ae0a0e/files/c75bc9e5-6673-438a-b108-97703f2773a9.pdf (author copy, verified 56-page PDF live) — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2872414
- **Relevance:** 5/5
- **Key findings:** A model showing ETF flows (creation/redemption) are symptomatic of non-fundamental demand shocks that dislocate prices from fundamentals. Empirically, a portfolio short high-flow ETFs and long low-flow ETFs earns 1.1–2.0%/month — flows predict subsequent *reversal*, confirming flows = non-fundamental demand that mean-reverts.
- **Why it matters for our algo:** This is the single most direct methodological template for Gravity. It validates exactly our intended signal: ETF creation/redemption (shares-outstanding change) isolates non-fundamental demand and is *return-predictive*. The sign matters — at the ETF level the predictability is reversal — so for a capital-flow-detection algo we must decide whether we trade *with* the inflow (momentum / flow-following at the country level) or *against* the dislocation (reversal). Their methodology (flow = ΔShares×Price relative to NAV) is essentially our feature-construction recipe.
- **Method/Data:** US ETF panel; daily/weekly creation-redemption flows; long-short sorts on flow; Fama-MacBeth predictive regressions.

---

## 4. Filippou, Gozluklu & Rozental (2024) — "ETF Arbitrage and International Diversification"
*Journal of Banking & Finance* 168, 107274.

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0378426624001882 (DOI 10.1016/j.jbankfin.2024.107274) — **PAYWALLED / ScienceDirect**
- **OA PDF:** SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3287417 (working-paper version) — Warwick WRAP record https://wrap.warwick.ac.uk/id/eprint/187469/ (accepted MS, access-restricted)
- **Relevance:** 5/5
- **Key findings:** Country-ETF participants' decisions (measured by ETF market order imbalance) are driven by *global* shocks (VIX, US fundamentals) rather than local risks. Crucially: **"ETF order imbalance is predictive of the underlying MSCI index returns."** ETF price discovery is a key channel propagating global shocks to local economies, raising comovement with the US market and eroding diversification benefits. Countries with stronger ETF price discovery / lower limits to arbitrage have higher US comovement.
- **Why it matters for our algo:** Direct precedent that a *country-ETF order-flow/imbalance signal predicts the local index* — almost exactly Gravity's claim, applied to the same single-country ETF universe. Confirms the predictive direction at the country level (not just the ETF-reversal level), and tells us the predictability is strongest where arbitrage is efficient (liquid ETFs like EWS/EIDO). Also flags that our signal is partly a VIX/global-risk repackaging — we should orthogonalize against the global factor to find country-specific alpha.
- **Method/Data:** Panel of US-listed single-country ETFs vs MSCI country indices; order-imbalance measures; price-discovery (information share) estimation; VIX shock decomposition.

---

## 5. Raddatz, Schmukler & Williams (2017) — "International Asset Allocations and Capital Flows: The Benchmark Effect"
*Journal of International Economics* 108, 413–430.

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0022199617300739 — **PAYWALLED / ScienceDirect**
- **OA PDF:** GWU IIEP WP 2017-10 https://www2.gwu.edu/~iiep/assets/docs/papers/2017WP/WilliamsIIEPWP2017-10.pdf — World Bank version https://openknowledge.worldbank.org/server/api/core/bitstreams/a1042793-1244-5aee-aa60-7985ffda7cd3/content
- **Relevance:** 5/5
- **Key findings:** Benchmark index weights drive both passive AND active fund portfolio allocations and country capital flows. Mechanical benchmark movements produce capital flows unrelated to country fundamentals, affecting asset prices and exchange rates. Funds (incl. active) "stay close to benchmark," so index changes → predictable flows.
- **Why it matters for our algo:** Foundational for the benchmark-driven-flow leg of Gravity. It tells us a large slice of EM cross-border flow is *mechanical and index-predictable*, meaning we can anticipate flow pressure from MSCI/index rebalancing schedules and benchmark-weight changes — a complementary, calendar-driven signal alongside the daily ETF-shares signal. ASEAN countries' weights in MSCI EM are the lever.
- **Method/Data:** Monthly micro-level benchmark composition + mutual-fund holdings, 1996–2014; decomposition of flows into benchmark-driven vs active components.

---

## 6. Pandolfi & Williams (2019) — "Capital Flows and Sovereign Debt Markets: Evidence from Index Rebalancings"
*Journal of Financial Economics* 132(2), 384–403.

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/...(ideas: https://ideas.repec.org/a/eee/jfinec/v132y2019i2p384-403.html) — **PAYWALLED / ScienceDirect**
- **OA PDF:** https://lorenzopandolfi.net/wp-content/uploads/2025/11/pandolfi_williams_2019.pdf (author copy)
- **Relevance:** 4/5
- **Key findings:** Constructs "Flows Implied by Rebalancings" (FIR) — information-free, mechanical capital flows from the largest EM local-currency government-debt index. FIR is positively associated with government-bond returns, market depth, AND **currency appreciation** in the aftermath of rebalancings.
- **Why it matters for our algo:** Provides the cleanest identification design in the literature for "exogenous flow → price + FX" and proves the FX link directly (flows → currency appreciation), which Gravity ultimately wants to predict (FX is one of our Y variables from TradingView). The FIR construction is a template for building an instrument that strips fundamentals out of flow — useful for validating that our ETF-flow signal carries causal, not just correlational, price impact.
- **Method/Data:** GBI-EM index rebalancing events; FIR instrument; event-study + panel regressions on bond returns, liquidity, exchange rates.

---

## 7. Da & Shive (2018) — "Exchange Traded Funds and Asset Return Correlations"
*European Financial Management* 24(1), 136–168.

- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/eufm.12137
- **OA PDF:** https://academicweb.nd.edu/~zda/etf.pdf (author copy; old www3.nd.edu link 302-redirects here) — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2158361
- **Relevance:** 4/5
- **Key findings:** ETF arbitrage induces excess return comovement among the ETF's constituents; effect is stronger in small/illiquid stocks. ETF-driven comovement partly reverses (price reversal), indicating some of it is non-fundamental / excessive.
- **Why it matters for our algo:** Confirms the arbitrage channel mechanically links ETF flow to the underlying basket — strengthening the claim that EIDO/THD etc. flows move the local market. The illiquidity-amplification result implies the signal will be strongest in less-liquid ASEAN markets (Vietnam/VNM, Philippines/EPHE), where our edge is largest but also where price impact/reversal must be modeled.
- **Method/Data:** Large US equity ETF holdings sample; ETF-activity measures → constituent comovement; index-discontinuity identification; autocorrelation/reversal tests.

---

## 8. Petajisto (2017) — "Inefficiencies in the Pricing of Exchange-Traded Funds"
*Financial Analysts Journal* 73(1), 24–54.

- **Link:** https://www.tandfonline.com/doi/abs/10.2469/faj.v73.n1.7
- **OA PDF:** http://www.petajisto.net/papers/etf28.pdf (author copy) — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2000336
- **Relevance:** 5/5
- **Key findings:** ETF market prices deviate from NAV within a ~±200 bps band (~100 bps after controlling for stale underlying pricing); deviations are *largest for funds holding international or illiquid securities*. The premium/discount mean-reverts; trading on it earns abnormal returns pre-cost.
- **Why it matters for our algo:** Directly underwrites our second signal — the ETF price-minus-NAV premium/discount as a foreign-demand gauge. Petajisto quantifies that the premium is *biggest exactly for international EM ETFs* (our universe), partly due to time-zone stale NAV. This is both an opportunity (premium = real-time foreign-demand signal arriving before the local market opens) and a caveat (must separate genuine demand premium from mechanical stale-NAV). Essential for feature engineering of the premium signal.
- **Method/Data:** Broad US ETF panel incl. international funds; intraday + EOD price vs NAV; decomposition of premium into stale-pricing vs genuine mispricing; trading-strategy backtest.

---

## 9. Jiang, Vayanos & Zheng (2024/2020 WP) — "Tracking Biased Weights: Asset-Pricing Implications of Value-Weighted Indexing"
(CEPR DP 15563; related: NBER WP 28253 "Passive Investing and the Rise of Mega-Firms").

- **Link:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3753963 (SSRN)
- **OA PDF:** LSE FMG DP 823 https://www.fmg.ac.uk/sites/default/files/2020-12/DP823.pdf — companion NBER: https://www.nber.org/papers/w28253
- **Relevance:** 4/5
- **Key findings:** Flows into (value-weighted) index funds raise prices of large index stocks disproportionately more than small ones, biasing index weights toward high-noise-trader-demand stocks. Index-fund flows *predict* a high future return of the small-minus-large index portfolio (i.e., flows are return-predictive and partly reverse). S&P500 small-minus-large earned ~10%/yr while no size effect existed off-index.
- **Why it matters for our algo:** Theoretical + empirical backing that *passive/index flows predict cross-sectional returns* and distort prices toward the most-demanded names. For Gravity this supports using ETF flow as a predictor and warns that within-country ETF inflows are not neutral across constituents — relevant if we ever decompose country-ETF flow to individual ASEAN names, and it reinforces the "flows predict returns with eventual reversal" theme.
- **Method/Data:** US index-fund flows; value-weighted vs equal-weighted index portfolios; theory model of noise-trader demand + flows; predictive return regressions.

---

## 10. Bhattacharya & O'Hara (2018 WP / 2020) — "Can ETFs Increase Market Fragility? Effect of Information Linkages in ETF Markets"
(SSRN WP; related monograph "ETFs and Systemic Risks," CFA Institute Research Foundation, 2020.)

- **Link:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2740699
- **OA PDF:** NBER conference PDF https://conference.nber.org/confer/2016/SI2016/AP/Bhattacharya_O'Hara.pdf
- **Relevance:** 3/5
- **Key findings:** ETFs on hard-to-trade / illiquid underlyings transmit *irrelevant systematic information* into underlying prices via the arbitrage and information-linkage channel, reducing informational efficiency and introducing fragility. APs' risk-bearing capacity limits arbitrage in stress.
- **Why it matters for our algo:** Important caveat/context. It explains *why* ETF flows can move EM prices on global (not local) information — supporting our GFC-detection thesis — but also warns that the signal partly reflects "irrelevant" global noise being injected, and that in stress episodes (when AP arbitrage breaks down) premium/discount and flow signals decouple from NAV. Risk-management input: down-weight signal when premiums blow out and AP capacity is impaired.
- **Method/Data:** Theoretical model of ETF information linkages + APs; illiquid-underlying focus; predictions for fragility and efficiency.

---

## 11. Broman & Shum / Broman (2018; 2016 WP) — "Relative Liquidity, Fund Flows and Short-Term Demand: Evidence from Exchange-Traded Funds"
*Financial Review* 53(1), 87–115. (Plus Broman, "Liquidity, style investing and excess comovement of ETF returns.")

- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/fire.12159
- **OA PDF:** https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/fire.12159 (publisher direct-PDF, accessible) — author research page: https://www.markusbroman.com/research
- **Relevance:** 3/5
- **Key findings:** ETF relative liquidity (ETF more liquid than its underlying basket) positively predicts net fund flows and attracts a short-horizon clientele; relative liquidity matters more for short- than long-term investors and is inversely related to holding duration. Documents a liquidity clientele that self-selects into ETFs.
- **Why it matters for our algo:** Characterizes *who* drives ETF flows — short-horizon, liquidity-motivated traders — which is exactly the clientele whose risk-on/risk-off behavior we want to detect as "hot" foreign flow. Tells us EM country-ETF flows over-represent fast money, making them a *leading* (not lagging) flow indicator. Supports treating the ETF-flow signal as high-frequency sentiment rather than sticky long-term allocation.
- **Method/Data:** US ETF panel; relative-liquidity measure (ETF spread vs basket spread); flow-prediction regressions; investor-horizon proxies (13F durations).

---

## 12. Broman (2020) — "The price of international equity ETFs: The role of relative liquidity"
*Journal of International Financial Markets, Institutions & Money* (ScienceDirect).

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1042443120300743 — **PAYWALLED / ScienceDirect**
- **OA PDF:** Not located as free full text — see author page https://www.markusbroman.com/research for any working-paper copy (uncertain; treat as paywalled).
- **Relevance:** 4/5
- **Key findings:** Examines premiums/discounts on *international* equity ETFs and the role of relative liquidity in pricing them (directly the EIDO/THD/EWM-type universe). Relative liquidity shapes the premium and flows for international funds whose underlying markets trade in different time zones.
- **Why it matters for our algo:** Most squarely on-target for the premium/discount signal on *our exact instrument type* (US-listed international country ETFs). Reinforces Petajisto: the premium on these funds is informative about foreign demand but is conditioned by stale-NAV/liquidity, so the premium feature must be liquidity- and time-zone-adjusted. **Flagged as a ScienceDirect-only critical** — worth acquiring via institutional access for direct read.
- **Method/Data:** Panel of international/country equity ETFs; price-NAV premium decomposition; relative-liquidity determinants of premium and flow.

---

## 13. Madhavan & Sobczyk (2016) — "Price Dynamics and Liquidity of Exchange-Traded Funds"
*Journal of Investment Management* 14(2), 1–17.

- **Link:** https://doi.org/10.2139/ssrn.2429509
- **OA PDF:** SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2429509
- **Relevance:** 3/5
- **Key findings:** Models ETF premiums/discounts and price discovery; shows ETF prices partly reflect price discovery ahead of (stale) NAV, especially when underlying markets are closed — the ETF leads the NAV. Premiums revert as underlying markets reopen.
- **Why it matters for our algo:** Provides the theoretical/empirical basis for the *lead-lag* core of Gravity's premium signal: when the local ASEAN market is closed, the US-listed ETF price discovers information that the local index will reflect at next open. This is precisely the "ETF premium today predicts local return tomorrow" mechanism we want to harvest. Supports building an overnight (US session → local next-open) predictive feature.
- **Method/Data:** ETF panel; premium/discount dynamics; price-discovery / information-share modeling around market-closure windows.

---

## 14. Arslanalp, Drakopoulos, Goel & Koepke (2020) — "Benchmark-Driven Investments in Emerging Market Bond Markets: Taking Stock"
*IMF Working Paper* WP/20/192.

- **Link:** https://www.imf.org/en/Publications/WP/Issues/2020/09/25/Benchmark-Driven-Investments-in-Emerging-Market-Bond-Markets-Taking-Stock-49740
- **OA PDF:** https://www.imf.org/-/media/files/publications/wp/2020/english/wpiea2020192-print-pdf.pdf — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3721217
- **Relevance:** 4/5
- **Key findings:** Assets benchmarked to major EM local-currency bond indices grew ~5x since mid-2000s to ~$300bn. Benchmark membership raises portfolio-outflow risk by increasing the weight of external/global factors relative to domestic fundamentals — flows unrelated to recipient-country fundamentals. Documents index construction and fund behavior.
- **Why it matters for our algo:** Practitioner-grade map of how EM benchmark-driven flows work and how large/mechanical they are — the institutional plumbing behind the benchmark-effect signal. For ASEAN local bond/FX components of Gravity it specifies *which* indices (GBI-EM etc.) and which membership events to watch, and quantifies the outflow-risk channel that our GFC detector should fire on.
- **Method/Data:** Descriptive/empirical review of EM bond benchmark indices, AUM, fund mandates; flow-sensitivity discussion.

---

## 15. Ben-Rephael, Kandel & Wohl (2012) — "Measuring Investor Sentiment with Mutual Fund Flows"
*Journal of Financial Economics* 104(2), 363–382.

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X10001947 — **PAYWALLED / ScienceDirect**
- **OA PDF:** TAU copy https://www.tau.ac.il/sites/coller-english.tau.ac.il/files/RP_219_Wohl_0.pdf — SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1267284
- **Relevance:** 3/5
- **Key findings:** Aggregate net exchanges between bond and equity funds is a clean sentiment proxy (negatively related to ΔVIX). Contemporaneously positively correlated with market excess returns (1 SD ≈ +1.95%), but ~85% reverses within 4 months and fully within 10 months — i.e., flow-driven sentiment is transitory and mean-reverting.
- **Why it matters for our algo:** Canonical evidence that *aggregate fund flows = sentiment that predicts (then reverses) returns*. Generalizes the flow→return→reversal pattern beyond ETFs and gives a concrete horizon (signal informative short-term, reverses within months). Calibrates how persistent we should expect Gravity's flow signal to be and warns against long holding horizons on a pure-flow signal.
- **Method/Data:** US monthly mutual-fund net-exchange data; contemporaneous + predictive regressions on market excess returns; VIX linkage; horizon-decay analysis.

---

## 16. Rappoport & Tuzun (2020) — "Arbitrage and Liquidity: Evidence from a Panel of Exchange Traded Funds"
*Finance and Economics Discussion Series (FEDS)* 2020-097, Federal Reserve Board.

- **Link:** https://www.federalreserve.gov/econres/feds/arbitrage-and-liquidity-evidence-from-panel-of-exchange-traded-funds.htm
- **OA PDF:** https://www.federalreserve.gov/econres/feds/files/2020097pap.pdf (verified live)
- **Relevance:** 3/5
- **Key findings:** Using trade-level data on equity and bond ETFs, market liquidity is a key determinant of ETF-arbitrage efficacy. Liquidity spillovers run from portfolio constituents to ETF shares; for less-liquid (bond) ETFs the relationship is stronger and more persistent. The law-of-one-price (premium→0) holds better when markets are liquid.
- **Why it matters for our algo:** Quantifies *when the creation/redemption arbitrage actually works* — the precondition for our flow and premium signals to be informative. When ETF/underlying liquidity is poor, premium and flow decouple and the signal degrades. Provides a liquidity-conditioning rule for Gravity: weight ASEAN-ETF signals by realized ETF/underlying liquidity, and expect the bond/FX legs (less liquid) to show more persistent but noisier spillovers.
- **Method/Data:** Trade-level panel of equity + bond ETFs; Granger-causality / impulse responses between ETF and constituent liquidity; premium-arbitrage efficacy regressions.

---

## Supplementary (context, lower priority)

## 17. Koepke & Mohammed (2024 / IMF WP 2020-171) — "Capital Flow Data — A Guide for Empirical Analysis and Real-Time Tracking"
*International Journal of Finance & Economics* (2024); IMF WP WP/20/171 (2020).

- **Link:** https://onlinelibrary.wiley.com/doi/full/10.1002/ijfe.2687
- **OA PDF:** IMF print PDF https://www.imf.org/-/media/Files/Publications/WP/2020/English/wpiea2020171-print-pdf.ashx
- **Relevance:** 3/5
- **Key findings:** Comprehensive guide to capital-flow data sources, explicitly covering high-frequency proxies — EPFR fund flows and ETF-vs-mutual-fund flow data — and how they relate to (and lead) official BOP/portfolio-flow statistics for real-time tracking.
- **Why it matters for our algo:** Methodological reference for *validating* the ETF-flow proxy against official capital-flow data and for understanding the biases/coverage of EPFR-style data we (and the seed papers) rely on. Useful when we benchmark Gravity's ETF-derived flow estimates against quarterly BOP figures for Indonesia/Malaysia/etc.
- **Method/Data:** Survey/methodology; taxonomy of capital-flow datasets incl. EPFR, ETF flows, custodial data, BOP.

---

## Cluster summary table

| # | Paper | Year | Venue | Rel | OA route |
|---|-------|------|-------|-----|----------|
| 1 | Converse, Levy-Yeyati & Williams — ETFs Amplify GFC in EM | 2023 | RFS | 5 | Fed IFDP / SSRN |
| 2 | Ben-David, Franzoni & Moussawi — Do ETFs Increase Volatility? | 2018 | JF | 5 | NBER / SSRN |
| 3 | Brown, Davies & Ringgenberg — ETF Arbitrage & Return Predictability | 2021 | Rev Finance | 5 | author PDF / SSRN |
| 4 | Filippou, Gozluklu & Rozental — ETF Arbitrage & Intl Diversification | 2024 | JBF | 5 | SSRN (SD paywall) |
| 5 | Raddatz, Schmukler & Williams — Benchmark Effect | 2017 | JIE | 5 | GWU / World Bank (SD paywall) |
| 6 | Pandolfi & Williams — Index Rebalancings | 2019 | JFE | 4 | author PDF (SD paywall) |
| 7 | Da & Shive — ETFs & Return Correlations | 2018 | Eur Fin Mgmt | 4 | ND PDF / SSRN |
| 8 | Petajisto — Inefficiencies in ETF Pricing | 2017 | FAJ | 5 | author PDF / SSRN |
| 9 | Jiang, Vayanos & Zheng — Tracking Biased Weights | 2024 | (WP/JF) | 4 | LSE FMG / NBER / SSRN |
| 10 | Bhattacharya & O'Hara — ETFs & Market Fragility | 2018 | WP/CFA | 3 | NBER conf PDF / SSRN |
| 11 | Broman & Shum — Relative Liquidity & ETF Flows | 2018 | Fin Review | 3 | Wiley direct-PDF |
| 12 | Broman — Price of International Equity ETFs | 2020 | JIFMIM | 4 | **SD paywall** |
| 13 | Madhavan & Sobczyk — Price Dynamics & Liquidity of ETFs | 2016 | JOIM | 3 | SSRN |
| 14 | Arslanalp et al. — Benchmark-Driven EM Bond Investments | 2020 | IMF WP | 4 | IMF PDF / SSRN |
| 15 | Ben-Rephael, Kandel & Wohl — Sentiment with Fund Flows | 2012 | JFE | 3 | TAU PDF / SSRN (SD paywall) |
| 16 | Rappoport & Tuzun — Arbitrage & Liquidity, Panel of ETFs | 2020 | Fed FEDS | 3 | Fed PDF |
| 17 | Koepke & Mohammed — Capital Flow Data Guide | 2024 | IJFE/IMF WP | 3 | IMF PDF |
