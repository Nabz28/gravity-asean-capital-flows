# Cluster 11 — Cross-Sectional Country / Asset Allocation

**Scope:** Cross-sectional country/asset allocation; momentum / value / carry across markets; signal combination and factor timing. This is the literature backbone for **Gravity-ASEAN Alpha A2** — a cross-sectional, market-neutral long/short that goes long the strongest-flow / best-pull ASEAN markets and shorts the weakest. The papers below establish (a) that value/momentum/carry/defensive premia exist *across countries and across asset classes*, (b) how to rank markets cross-sectionally, and (c) how to combine multiple signals into one robust composite rather than timing any single one.

Total papers: **16** · Open-access (free PDF) verified or near-certain: **15** · ScienceDirect/journal-paywalled with a free preprint route: **5** (all have SSRN/NBER/author-PDF fallbacks).

---

## A. Foundational multi-asset factor papers (the "everywhere" canon)

### 1. Asness, Moskowitz & Pedersen (2013) — "Value and Momentum Everywhere"
- **Link:** Journal of Finance 68(3), 929–985. https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.12021 · DOI: 10.1111/jofi.12021
- **OA PDF:** Author copy (NYU Stern): https://w4.stern.nyu.edu/facdir/lpederse/papers/ValMomEverywhere.pdf (verified: live 2 MB PDF). AQR landing: https://www.aqr.com/Insights/Research/Journal-Article/Value-and-Momentum-Everywhere
- **Relevance:** 5/5 — the single most important reference for A2. Establishes that value and momentum are jointly priced *across* eight markets/asset classes including country equity indices.
- **Key findings:** Consistent value and momentum premia in individual stocks (US, UK, Europe, Japan) AND in non-stock asset classes (country equity index futures, currencies, government bonds, commodities). Value and momentum are negatively correlated *within* a market but their respective returns are positively correlated *across* markets/asset classes → a global three-factor (market, value-everywhere, momentum-everywhere) model. A 50/50 combination of value and momentum is far more efficient (higher Sharpe) than either alone; common funding-liquidity exposure helps explain the comovement.
- **Why it matters for our algo:** Direct theoretical license for cross-sectional ranking of country indices on value+momentum, and the core insight behind A2's signal blend — combine negatively-correlated signals, don't pick one. The cross-market comovement result warns that ASEAN value/momentum sleeves will share a common factor, so risk-budget accordingly.
- **Method/Data:** Cross-sectional rank portfolios; long/short tertile spreads; 1972–2011; pooled three-factor regressions and correlation decomposition.

### 2. Moskowitz, Ooi & Pedersen (2012) — "Time Series Momentum"
- **Link:** Journal of Financial Economics 104(2), 228–250. DOI: 10.1016/j.jfineco.2011.11.003 · https://ideas.repec.org/a/eee/jfinec/v104y2012i2p228-250.html
- **OA PDF:** Author copy: https://w4.stern.nyu.edu/facdir/lpederse/papers/TimeSeriesMomentum.pdf · AQR: https://www.aqr.com/Insights/Research/Journal-Article/Time-Series-Momentum · original-paper dataset: https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Original-Paper-Data
- **Relevance:** 4/5 — TSMOM is the time-series sibling of A2; defines the "trend / pull" leg conceptually and is the natural overlay/benchmark for a flow-pull signal.
- **Key findings:** A security's own past 12-month excess return positively predicts its next-month return across 58 futures/forwards (country equity indices, currencies, commodities, sovereign bonds); effect persists ~12 months then partially reverses; profits concentrated around return extremes; speculators profit, hedgers pay.
- **Why it matters for our algo:** Gravity's "pull" is closely related to trend. This paper shows trend signals work on country equity indices specifically and how to scale positions by volatility — directly reusable for A2 sizing. Distinguishes time-series (own-history) from cross-sectional (relative-rank) momentum, a design fork A2 must make explicit.
- **Method/Data:** Pooled predictive regressions of returns on lagged returns; volatility-scaled (constant-vol) TSMOM portfolios; 1985–2009 futures.

### 3. Koijen, Moskowitz, Pedersen & Vrugt (2018) — "Carry"
- **Link:** Journal of Financial Economics 127(2), 197–225. DOI: 10.1016/j.jfineco.2017.11.002 · https://econpapers.repec.org/RePEc:eee:jfinec:v:127:y:2018:i:2:p:197-225
- **OA PDF:** NBER w19325: https://www.nber.org/system/files/working_papers/w19325/w19325.pdf · CBS accepted manuscript: https://research-api.cbs.dk/ws/portalfiles/portal/57294842/lasse_heje_pedersen_et_al_carry_acceptedmanuscript.pdf · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2298565
- **Relevance:** 5/5 — generalizes carry to *any* asset and shows it predicts returns both cross-sectionally and in time series; the third leg of the value/momentum/carry country triad.
- **Key findings:** Model-free decomposition of expected return into "carry" (observable today) + expected price appreciation. Carry predicts returns across global equities, bonds, currencies, commodities, US Treasuries, credit and options. A diversified carry strategy is highly profitable; carry portfolios suffer in "carry-unwind" recessions/liquidity crises (downside-risk story).
- **Why it matters for our algo:** Gives A2 a third orthogonal country signal beyond value/momentum — e.g. dividend yield / bond-equity carry / FX carry as a "pull" proxy for capital. The carry-unwind drawdown profile is a crucial risk warning for a market-neutral ASEAN book during EM stress.
- **Method/Data:** Cross-sectional carry-rank portfolios per asset class + global; carry-timing regressions; ~1980s–2012; futures/forwards.

### 4. Asness, Frazzini & Pedersen (2019) — "Quality Minus Junk" (QMJ)
- **Link:** Review of Accounting Studies 24(1), 34–112. DOI: 10.1007/s11142-018-9470-2 · https://link.springer.com/article/10.1007/s11142-018-9470-2
- **OA PDF:** Yale copy: http://www.econ.yale.edu/~shiller/behfin/2013_04-10/asness-frazzini-pedersen.pdf · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2312432 · AQR landing page also hosts it.
- **Relevance:** 4/5 — the "defensive/quality" style; QMJ earns risk-adjusted returns in the US and *globally across 24 countries*, so it ports to a country-rotation context.
- **Key findings:** Quality = profitability + growth + safety; high-quality stocks command only modestly higher prices yet earn high risk-adjusted returns (the "quality" anomaly). QMJ factor is significant in the US and across 24 countries; price of quality is time-varying and low quality-prices predict high QMJ returns.
- **Why it matters for our algo:** Supplies the "defensive" pillar of the four-style (value/momentum/carry/defensive) framework that A2 can aggregate at the country level — quality/safety screens help de-risk the short leg (avoid shorting cheap-but-stressed markets purely on value).
- **Method/Data:** Cross-sectional quality-score sorts; QMJ long/short; global (24 countries); ~1957–2016 US, ~1989–2016 global.

### 5. Frazzini & Pedersen (2014) — "Betting Against Beta" (BAB)
- **Link:** Journal of Financial Economics 111(1), 1–25. DOI: 10.1016/j.jfineco.2013.10.005 · https://econpapers.repec.org/RePEc:eee:jfinec:v:111:y:2014:i:1:p:1-25
- **OA PDF:** Author copy: https://pages.stern.nyu.edu/~lpederse/papers/BettingAgainstBeta.pdf (ScienceDirect also lists it under CC/OA)
- **Relevance:** 3/5 — the low-risk / leverage-constraint anomaly; matters as a defensive signal and as an explanation for *why* cross-sectional risk ranking has a premium.
- **Key findings:** A betting-against-beta factor — long leveraged low-beta, short de-leveraged high-beta — earns positive risk-adjusted returns in US stocks, 20 international stock markets, Treasury/credit/futures. Driven by leverage-constrained investors bidding up high-beta assets; BAB returns fall when funding constraints tighten.
- **Why it matters for our algo:** Suggests a low-beta / low-vol country tilt as another defensive A2 input, and frames a funding-liquidity risk that is shared with carry — important when ASEAN markets co-move in a crisis.
- **Method/Data:** Beta-rank, beta-neutral BAB portfolios; US + 20 countries + multiple asset classes; long sample to 2012.

---

## B. Country-rotation & cross-section-of-countries papers (closest to A2's exact problem)

### 6. Bhojraj & Swaminathan (2006) — "Macromomentum: Returns Predictability in International Equity Indices"
- **Link:** Journal of Business 79(1), 429–451. https://www.jstor.org/stable/10.1086/497416 · DOI: 10.1086/497416
- **OA PDF:** SSRN working-paper version (free): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=356940 · related currencies version: https://www.researchgate.net/publication/228170703 (PAYWALLED journal; SSRN preprint is the OA route)
- **Relevance:** 5/5 — the canonical country-index momentum paper; precisely A2's cross-section (rank country indices, long winners / short losers).
- **Key findings:** Country stock indices show momentum in the first ~12 months after formation and *reversal* over the following 2 years. Currency momentum interacts: positive currency momentum predicts *lower* future USD index returns, weakening momentum and strengthening reversals in USD terms. Underreaction-then-correction story.
- **Why it matters for our algo:** Direct evidence that cross-sectional country-index momentum is tradable (supports the "long strongest-flow" leg) but with a hard warning: at 1–3 year horizons momentum *reverses*, so A2's lookback/holding windows must be tuned and the FX leg matters for a USD-based ASEAN book.
- **Method/Data:** Cross-sectional momentum portfolios of country indices and currencies; international equity indices; ~1980s–2000s; formation/holding event-time returns.

### 7. Zaremba (2019) — "The Cross-Section of Country Equity Returns: A Review of Empirical Literature"
- **Link:** Journal of Risk and Financial Management (JRFM) 12(4), 165. DOI: 10.3390/jrfm12040165 · https://www.mdpi.com/1911-8074/12/4/165
- **OA PDF:** Fully open access (MDPI): https://www.mdpi.com/1911-8074/12/4/165/pdf · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3451465
- **Relevance:** 5/5 — a literature map of *exactly* our cluster: which characteristics predict the cross-section of country returns. Best single survey to seed A2's signal menu.
- **Key findings:** Surveys 30 years of country-level cross-sectional predictability. Robust country-level premia: value (CAPE, BM, dividend yield), momentum, size (small-country), low-risk/low-vol, and skewness/seasonality; quality and liquidity weaker. Premia are stronger in small/medium markets and frequently survive in emerging markets. Catalogs the methodological pitfalls (currency choice, weighting, microcaps).
- **Why it matters for our algo:** A ready-made shortlist of country signals to engineer for ASEAN plus the empirical caveats (small-market bias, FX denomination, weighting) that A2 must control for. Essentially the design spec for the cross-sectional ranking layer.
- **Method/Data:** Survey / meta-review; no new data, but tabulates dozens of country-factor studies and their samples.

### 8. Zaremba (2018/2019) — "Combining Equity Country Selection Strategies"
- **Link:** SSRN working paper (published as Zaremba & Andreu / in QREF-adjacent outlets). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3176555
- **OA PDF:** SSRN free download: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3176555 (use the "Download This Paper" link)
- **Relevance:** 5/5 — directly about *combining* multiple country-selection signals, which is the second half of A2's mandate (signal combination across markets).
- **Key findings:** Compares ways of aggregating country-selection signals (value, momentum, etc.): equal-weight signal averaging vs. multivariate / "integrated" combination vs. mixing single-factor portfolios. Finds combined multi-signal country strategies dominate single signals on Sharpe and robustness; simple averaging is hard to beat and avoids overfitting relative to fancier optimization.
- **Why it matters for our algo:** Empirical guidance on *how* A2 should fuse flow/pull/value/momentum/carry country scores — favors a simple, robust composite over an optimized weighting scheme, reducing overfit risk in a small ASEAN universe.
- **Method/Data:** Country-index portfolios across ~70+ markets; cross-sectional sorts on composite scores; compares combination schemes out-of-sample.

### 9. Fieberg, Liedtke, Zaremba & Cakici (2025) — "A Factor Model for the Cross-Section of Country Equity Risk Premia"
- **Link:** Journal of Banking & Finance 171, 107373. DOI: 10.1016/j.jbankfin.2024.107373 · https://www.sciencedirect.com/science/article/pii/S0378426624002875 — **PAYWALLED (ScienceDirect)**
- **OA PDF:** SSRN working-paper version (free): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4228736
- **Relevance:** 5/5 — a *modern* (IPCA) cross-sectional model of country returns that ranks which signals matter most; state-of-the-art for A2's feature selection.
- **Key findings:** Uses Instrumented PCA on 71 equity markets, conditioning betas on a large "signal zoo" of accounting/market characteristics. A four-factor conditional model best captures country-return variation and beats prominent benchmark factor models. Most important predictors of cross-country return differences: **size, momentum, volatility, political risk, and valuation.**
- **Why it matters for our algo:** Tells A2 which five characteristics carry the most cross-sectional signal at the country level (and that a low-dimensional conditional model suffices) — a strong prior for ASEAN feature engineering, especially the inclusion of *political risk*, often ignored. ScienceDirect-only journal, but the SSRN preprint is fully readable.
- **Method/Data:** Instrumented PCA (Kelly-Pruitt-Su style); 71 countries; large characteristic set; out-of-sample model comparison.

### 10. Blitz & Van Vliet (2008) — "Global Tactical Cross-Asset Allocation: Applying Value and Momentum Across Asset Classes"
- **Link:** Journal of Portfolio Management 35(1), 23–38. https://jpm.pm-research.com/content/35/1/23 · DOI: 10.3905/JPM.2008.35.1.23
- **OA PDF:** Robeco/Elm copy: https://elmwealth.com/wp-content/uploads/2017/06/robeco_am_paper.pdf (verified live PDF) · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1079975 · RePEc: https://repub.eur.nl/pub/12598
- **Relevance:** 4/5 — practitioner template for cross-asset value+momentum ranking with an explicit combined signal; directly analogous to A2's mechanics.
- **Key findings:** A long top-quartile / short bottom-quartile GTAA strategy across 12 asset classes, using a combined momentum + value signal, returns ~12%/yr over 1986–2007; performance is stable, present out-of-sample, survives transaction costs, and is not explained by risk-premium tilts or Fama-French-Carhart factors.
- **Why it matters for our algo:** A clean, implementable blueprint for A2: rank a cross-section, take long-short quartile/tertile spreads, and combine value with momentum into one score. Shows the approach clears realistic trading costs — important for less-liquid ASEAN markets.
- **Method/Data:** Quartile cross-sectional sorts; 12 asset classes; combined momentum+value z-scores; 1986–2007, OOS extension.

---

## C. Signal combination, factor momentum & factor timing

### 11. Asness, Ilmanen, Israel & Moskowitz (2015) — "Investing with Style"
- **Link:** Journal of Investment Management 13(1), 27–63. https://joim.com/investing-with-style/
- **OA PDF:** AQR: https://images.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/JOIM-Investing-With-Style.pdf
- **Relevance:** 5/5 — the manifesto for the four-style (value, momentum, carry, defensive) multi-asset framework and *how to combine* them; the conceptual spine of A2's signal set.
- **Key findings:** Four styles — value, momentum, carry, defensive — hold up across asset classes, markets and time and form the core of cross-sectional return explanation. A diversified multi-style portfolio is far more efficient than any single style; the authors argue for *combining* styles rather than timing them, and discuss implementation (liquid instruments, long/short, netting).
- **Why it matters for our algo:** Defines the canonical four-signal palette A2 should compute per ASEAN market and the case for a diversified blend over single-signal bets. Practical guidance on netting and trading liquid instruments fits a market-neutral country book.
- **Method/Data:** Synthesis/review with illustrative multi-style backtests across asset classes; long/short style portfolios.

### 12. Gupta & Kelly (2019) — "Factor Momentum Everywhere"
- **Link:** Journal of Portfolio Management 45(3), 13–36. https://jpm.pm-research.com/content/45/3/13.short · DOI: 10.3905/jpm.2019.45.3.013
- **OA PDF:** AQR: https://images.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/Factor-Momentum-Everywhere-JPM-Quant-19.pdf · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3300728
- **Relevance:** 4/5 — factors themselves trend; lets A2 *time* its own signals based on their recent performance, a disciplined alternative to contrarian timing.
- **Key findings:** 65 widely-studied equity factors globally exhibit robust momentum — recent factor winners keep winning. A time-series factor-momentum portfolio earns an annual Sharpe ~0.84; factor momentum subsumes much of individual-stock momentum and is distinct from it.
- **Why it matters for our algo:** Suggests A2 can dynamically up/down-weight its country signals by their own trailing performance (factor-momentum overlay) rather than holding fixed weights — a defensible, data-driven timing layer.
- **Method/Data:** Time-series and cross-sectional momentum applied to factor return series; 65 global factors; long history.

### 13. Asness, Chandra, Ilmanen & Israel (2017) — "Contrarian Factor Timing is Deceptively Difficult"
- **Link:** Journal of Portfolio Management 43(5), 72–87. https://jpm.pm-research.com/content/43/5/72 · DOI: 10.3905/jpm.2017.43.5.072
- **OA PDF:** AQR landing (+ supplement): https://www.aqr.com/Insights/Research/Journal-Article/Contrarian-Factor-Timing-is-Deceptively-Difficult · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2928945
- **Relevance:** 4/5 — the cautionary counterweight to factor timing; tells A2 *not* to over-engineer value-spread-based timing of its signals.
- **Key findings:** Timing factors (value, momentum, defensive) by their value spreads adds little after accounting for the implicit value tilt it introduces; standalone contrarian factor timing is weak and easily overstated. Diversified static factor exposure is hard to beat.
- **Why it matters for our algo:** Disciplines A2's combination layer — favor a stable diversified blend; be skeptical of contrarian "this signal is cheap, overweight it" timing. Pairs with Gupta-Kelly (momentum-style timing is more defensible than contrarian).
- **Method/Data:** Value-spread-based timing backtests across factors; decomposition of timing returns into a passive value tilt; US factor data.

### 14. Baltussen, Swinkels & Van Vliet (2021) — "Global Factor Premiums"
- **Link:** Journal of Financial Economics 142(3), 1128–1154. DOI: 10.1016/j.jfineco.2021.06.030 · https://econpapers.repec.org/RePEc:eee:jfinec:v:142:y:2021:i:3:p:1128-1154 — **journal version PAYWALLED (ScienceDirect)**
- **OA PDF:** SSRN free: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3325720 · dataset: https://datarepository.eur.nl/articles/dataset/Global_Factor_Premiums_dataset_with_raw_data_series/14237024
- **Relevance:** 4/5 — out-of-sample / deep-history robustness test of the very factors A2 relies on; the strongest evidence against data-mining.
- **Key findings:** Replicates 24 global factor premiums (trend/momentum, value, carry, seasonality, low-risk, etc.) across equity-index, bond, currency, commodity markets and validates them out-of-sample on 1800–2016 data. Trend, momentum and carry are especially robust across the long pre-sample period; some premia are weaker than originally reported but survive.
- **Why it matters for our algo:** Reassurance that the cross-sectional/time-series premia A2 monetizes are not in-sample artifacts, plus an honest haircut on expected magnitudes — useful for setting realistic A2 return assumptions and choosing the most durable signals (trend, carry).
- **Method/Data:** Replication + 217-year out-of-sample test; 24 factors × 4 asset classes; newly collected historical data.

### 15. Geczy & Samonov (2017) — "Two Centuries of Multi-Asset Momentum"
- **Link:** SSRN; later in Financial Analysts Journal-adjacent outlets. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2607730
- **OA PDF:** SSRN free download (link above); mirror: https://www.smallake.kr/wp-content/uploads/2018/05/SSRN-id2607730.pdf
- **Relevance:** 3/5 — extreme-long-history evidence for *cross-sectional* multi-asset momentum, including country equities and country bonds/currencies.
- **Key findings:** Builds a 215-year (1800–2014) cross-sectional momentum history across country equities, government bonds, currencies, commodities, sectors and US stocks. Momentum is significant and persistent in every asset class over two centuries; cross-asset momentum diversifies well; the premium is not a recent or single-market artifact.
- **Why it matters for our algo:** Deep-sample confirmation that cross-sectional country-equity and country-bond/currency momentum (A2's core) is durable, strengthening the prior on the momentum leg specifically for country indices.
- **Method/Data:** Cross-sectional momentum portfolios per asset class; 1800–2014; newly assembled long-history dataset.

### 16. Ilmanen (2011) — "Expected Returns: An Investor's Guide to Harvesting Market Rewards"
- **Link:** Wiley (book). https://www.wiley.com/en-us/Expected+Returns%3A+An+Investor%27s+Guide+to+Harvesting+Market+Rewards-p-9781119990727 · ISBN 978-1-119-99072-7 — **PAYWALLED (book, no free full PDF)**
- **OA PDF:** No legitimate free full text. Closest free companion: Ilmanen's "Understanding Expected Returns" article series and AQR pieces (e.g. https://www.aqr.com — search "Ilmanen expected returns"). Treat as a reference text, not an OA download.
- **Relevance:** 4/5 — the integrating reference for *why* value/carry/momentum/defensive premia exist across asset classes and how to think about combining them into an expected-return view.
- **Key findings:** Comprehensive framework decomposing expected returns into factor/risk premia (term, credit, equity, value, carry, momentum, volatility, liquidity), across asset classes and through the cycle; emphasizes diversifying across return sources and humility about timing.
- **Why it matters for our algo:** Conceptual scaffolding for translating A2's cross-sectional signal scores into expected-return estimates and for reasoning about which premia to harvest in ASEAN; informs risk-premia thinking behind the long/short construction.
- **Method/Data:** Book-length synthesis of academic + practitioner evidence; many asset classes; descriptive/illustrative, not a single dataset.

---

## Notes on access

- **ScienceDirect / paywalled journal versions** with a free preprint route: #6 (Bhojraj-Swaminathan, SSRN), #9 (Fieberg et al., SSRN 4228736), #14 (Baltussen et al., SSRN 3325720). Also #3 (Carry) and #5 (BAB) appear on ScienceDirect but have free author/NBER PDFs.
- **No free full PDF:** #16 (Ilmanen, *Expected Returns*) is a Wiley book — reference only; use the free article series as a proxy.
- **Most reliable OA hosts here:** AQR (`images.aqr.com`/`aqr.com`), author pages (NYU Stern `w4.stern.nyu.edu`), NBER, MDPI (#7, fully OA), and SSRN working-paper downloads.
- SSRN and MDPI abstract pages return HTTP 403 to automated fetchers but serve fine in a browser; the underlying PDFs (e.g. NYU Stern, AQR, Elm/Robeco mirror) were confirmed to resolve as live binary PDFs during verification.
