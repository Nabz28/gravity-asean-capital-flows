# South Africa (ZAF) — Gravity Country Dossier

South Africa is the deepest, most foreign-accessible capital market in sub-Saharan Africa and, for our purposes, an *unusually clean* gravity laboratory: a fully floating, freely convertible currency; one of the highest non-resident shares of local-currency government debt in the EM universe (peaked ~42% in 2018); the JSE publishes **daily** non-resident net buy/sell for both equities and bonds; and there is a liquid US-listed single-country ETF (EZA). The rand (ZAR) is one of the most liquid, most-traded EM currencies in the world and is widely used as a *proxy hedge* for broad EM/risk sentiment — so flows and the price consequence are tightly coupled, but the rand also moves on global risk independent of measured SA-specific flows.

---

## 1. Market structure (foreigner view)

**FX — currency, regime, convertibility**
- Currency: South African rand (ZAR). **Free-floating** since the abolition of the dual-currency "financial rand" system in **March 1995** (the financial rand had ring-fenced non-resident capital 1985–1995). SARB tolerates large swings and does not target a level; intervention is rare.
- **Fully convertible for non-residents.** Non-residents may freely buy/sell local securities and repatriate capital and income without restriction; transactions are *reported* (not approved) under the Currency & Exchanges / FinSurv surveillance regime (Exchange Control Regulations 1961, being modernised into a "Capital Flow Management" framework). Residual exchange controls bind *residents*, not foreign portfolio investors.
- **Onshore + deep offshore market. NDF: not needed / minimal.** ZAR is deliverable and freely convertible, so unlike INR/KRW/TWD there is no material NDF market; offshore deliverable spot/forward ZAR trades 24h in London/NY. ZAR is among the top ~20 most-traded currencies globally (BIS), with enormous offshore turnover dwarfing onshore — a key reason rand moves can *lead* measured onshore flows.
- Currency derivatives: JSE lists USD/ZAR (and other) currency futures/options; a deep OTC FX market exists alongside.

**Equity — JSE**
- Main exchange: **Johannesburg Stock Exchange (JSE)**, the largest in Africa. Approx. market cap on the order of **US$1.0–1.3 trillion** (heavily inflated by dual-/foreign-domiciled giants).
- Benchmark indices: **FTSE/JSE All-Share Index (ALSI / J203)**; **FTSE/JSE Top 40 (J200)**. International benchmark exposure via **MSCI South Africa** (and the MSCI SA 25/50 capped index used by EZA).
- **No statutory foreign-ownership limits** on listed equities (sector-specific rules exist in regulated industries, e.g. banking/media approvals, but no general FOL). Foreigners can hold up to 100% of most listed companies.
- Structural quirk: index weight is dominated by a handful of names with offshore earnings — **Naspers/Prosus (Tencent proxy)**, **resources/gold miners (AngloGold Ashanti, Gold Fields, Anglo/Valterra Platinum)**, and large financials (FirstRand, Standard Bank, Capitec). The resources block is strongly correlated to the USD/ZAR and global commodity prices — so JSE equity returns embed a big *commodity + rand + global-tech* beta, not just domestic fundamentals.

**Government bonds — foreign access & index membership**
- Local-currency RSA government bonds (the "R-bonds": benchmark issues historically R186, R2030, R2032, R2035, R2048; now rolling). **Fully open to non-residents**, settled locally, no quota.
- Index membership: **FTSE World Government Bond Index (WGBI)** — South Africa is the *only* African and one of few EM members; **JPMorgan GBI-EM Global Diversified** (a top-weight constituent, near the per-country cap historically ~10%); Bloomberg EM local-currency indices. Index membership is the single biggest structural driver of the foreign bid (passive + benchmarked active inflows).
- **Foreign-holding share of domestic government bonds: very high but declining.** Peaked at **~42.8% (March 2018)**; fell to ~28% (end-2021), ~25.6% (2022), with a COVID-2020 cliff (non-resident ownership dropped ~12pp to ~30% during the March-2020 dash-for-cash). Current foreign share of sovereign bonds roughly **~25–30% (local-currency) / ~38% if all sovereign incl. external is counted** (RisCura/Bright Africa). This high foreign share makes RSA bonds and the rand *acutely* sensitive to global risk and to index events.

> Bottom line for Gravity: ZAF is a high-beta, high-foreign-share, fully-convertible market with **daily-frequency foreign-transaction data on both equities AND bonds** — among the best instrumentation in the whole EM book. The main caveat (see §2) is that JSE "non-resident transactions" are *secondary-market transactions*, not balance-of-payments cross-border flows: a foreigner can buy with cash already onshore.

---

## 2. Foreign-flow data sources

Per the SARB's April-2025 Topical Briefing (Mamburu & Ngwenya), there are **three** candidate datasets, with explicit trade-offs:

1. **JSE non-resident transactions (DAILY)** — *the workhorse for high-frequency work.*
   - JSE publishes daily and weekly **net non-resident buy/sell** for **equities** and (separately) **bonds**. Covers all secondary-market transactions with a foreign counterparty.
   - Publisher: **JSE** — Market Data / "Market Statistics" (weekly trading data) at `https://www.jse.co.za/services/market-data/market-statistics` and `https://www.jse.co.za/market-data`. Also redistributed via SARB, Bloomberg, Iress/Profile (ShareData, Sharenet), and the SARB Quarterly Bulletin.
   - **CRITICAL CAVEAT (use this):** these are *transactions*, not BoP flows — a non-resident can buy with funds already inside SA or sell without repatriating. SARB validated it anyway: JSE-vs-BoP **equity** flows correlate ~0.89 (median, 8-qtr rolling); **bond** ~0.62. So JSE equity net-buy is a strong daily proxy; bond net-buy is decent but noisier. **This is the best daily flow series in our entire book and should be the primary Y-driver/feature for ZAF.**

2. **SARB Balance-of-Payments (net foreign liabilities)** — the academic benchmark; well-established methodology, true cross-border position, but **quarterly + lagged** → too slow for our event/price work. Source: SARB Quarterly Bulletin (`resbank.co.za`).

3. **EPFR fund flows (monthly/daily)** — country/asset-class fund flows covering >95% of fund AUM; good for *cross-country comparison*. Weakness: only investment funds (excludes pension/hedge/real-money institutions); SARB found EPFR-BoP bond correlation deteriorated sharply after 2022Q1, so SARB now uses JSE transactions as the flow proxy and EPFR only for cross-country comparison.

**Bond foreign-ownership level series** (stocks, not flows):
- **National Treasury Investor Relations — "Holdings of domestic bonds"**: `https://investor.treasury.gov.za/Holdings of domestic bonds` (monthly non-resident holding % of RSA local bonds). Mirrored/visualised at RisCura **Bright Africa** (`https://brightafrica.riscura.com/sovereign-bonds/holders-of-sovereign-bonds/`).
- **SARB** non-resident bond statistics — see SARB QB Box (Dec-2021) "Understanding non-resident bond statistics and recent changes" for methodology breaks (a 2021 revision changed the series — beware structural breaks).

**US-listed single-country ETF (premium/discount + creation/redemption as an offshore flow proxy):**
- **EZA — iShares MSCI South Africa ETF** (BlackRock; tracks MSCI South Africa 25/50; launched 2003-02-03; ~0.59% TER). Top holdings: AngloGold Ashanti, Gold Fields, Naspers, FirstRand, Valterra Platinum. **This is the cleanest real-time, US-hours proxy for foreign equity sentiment toward SA** and tradeable in our FX/equity instrument set. (Broader Africa: VanEck AFK — not SA-specific.)

> Recommended Gravity wiring: **X (driver) = JSE daily non-resident net-buy (equity, primary; bond, secondary) + EPFR + non-resident bond-holding % (level/Δ) + EZA flows/premium**; **Y (tradeable consequence) = USD/ZAR, RSA 10y (R2035-area) yield, FTSE/JSE Top 40 / EZA.**

---

## 3. Country-specific drivers

What empirically moves SA foreign flows, the rand, RSA yields and JSE equities (SA-specific, beyond the global canon):

- **The rand is a global-risk barometer.** ZAR is so liquid it's used to *express* and *hedge* broad EM/risk views. Higher **VIX → immediate rand depreciation and bond outflows**; the rand often moves *before/independent of* measured onshore SA flows. (Hassan; SARB studies; "Rand, Rates, Returns".)
- **Bond flows are carry/VIX-driven; sensitivity is time-varying and rose after 2010.** Kavli & Viegi: bond (non-resident purchase) flows became *more* VIX-sensitive post-2010; constant-parameter models are biased. Hassan: bond flows track carry-trade conditions (high rate differential + low vol). → condition any ZAF flow model on a **carry × inverse-VIX** state and allow time-varying betas.
- **Index events are first-order.** Inclusion/weight changes in **WGBI / GBI-EM / MSCI** drive large benchmarked flows. The **2020 WGBI exit risk + sovereign credit downgrade to sub-investment-grade (Moody's Mar-2020; S&P/Fitch earlier)** triggered forced selling — see SARB WP 2203 on the bond-market impact of the downgrade/exclusion.
- **High foreign share ⇒ amplified retrenchment.** Because non-residents held up to ~42% of RSA bonds, SA suffered one of the largest EM outflows in the **March-2020 COVID dash-for-cash** (non-resident bond ownership fell ~12pp to ~30%; yields spiked; rand collapsed). High foreign share = high gap-risk on the downside.
- **Commodity prices & gold.** JSE is resource-heavy and the rand is a commodity currency: **rising gold/commodity prices → stronger rand, stronger miners, supportive flows.** USD-denominated commodity returns Granger-cause the rand. Gold-price volatility historically explained a chunk of rand volatility post-liberalisation.
- **Domestic idiosyncratics:** policy/fiscal credibility (debt trajectory, SOE/Eskom risk, load-shedding), SARB policy-rate differential vs Fed (carry), and political risk events repeatedly produce sharp rand + yield repricings that pull/push foreign flows.
- **Equity flows track *relative* equity performance,** not just domestic prices: SARB finds non-resident **equity** flows track SA equities *relative to DM equities*; **debt** flows co-move more with *global* asset prices (US Treasury yields) than domestic. → model equity flows on relative-return momentum, bond flows on global rates/risk.

---

## 4. Key papers

1. **The Relationship between Portfolio Flows and Asset Prices in South Africa** — Mamburu & Ngwenya, 2025 (SARB Topical Briefing TB/02/2025). Link: https://www.resbank.co.za/content/dam/sarb/what-we-do/financial-stability/TB-02%20%20The%20Relationship%20between%20Portfolio%20Flows%20and%20Asset%20Prices%20in%20South%20Africa.pdf — OA PDF (direct). Relevance **5/5**. Findings: (a) compares BoP vs EPFR vs **JSE non-resident transactions** datasets and validates JSE as daily proxy (equity corr ~0.89, bond ~0.62 vs BoP); (b) **debt** flows co-move more with *global* prices (UST yields), **equity** flows track SA-vs-DM relative equity; (c) traces taper-tantrum, COVID, index-inclusion episodes. *Why it matters:* this is the rulebook for which ZAF flow series to feed Gravity and what each flow predicts.

2. **Are Determinants of Portfolio Flows Always the Same? — South African Results from a Time-Varying-Parameter VAR Model** — Kavli & Viegi, 2017, *South African Journal of Economics* 85(1):3–27. Link: https://onlinelibrary.wiley.com/doi/10.1111/saje.12137 (RePEc: https://ideas.repec.org/a/bla/sajeco/v85y2017i1p3-27.html) — PAYWALLED (Wiley). Relevance **5/5**. Findings: VIX/spread sensitivity is **highly time-varying** (constant-param models biased); **bond flows became more VIX-sensitive after 2010**; equity flows spiked in sensitivity only at the 2008 GFC peak. *Why:* mandates time-varying / regime-switching betas in our ZAF flow model.

3. **Speculative Flows, Exchange Rate Volatility and Monetary Policy: the South African Experience** — Hassan (Shakill), 2015, SARB Working Paper WP/15/02. Link: https://www.resbank.co.za/en/home/publications/publication-detail-pages/working-papers/2015/6610 (RePEc: https://ideas.repec.org/p/rbz/wpaper/6610.html) — OA (SARB). Relevance **5/5**. Findings: SA **bond flows are carry-trade-driven** (high rate-differential + low vol); rand vol persistently exceeds MXN/KRW; speculative carry inflows can be destabilising and erode monetary-policy autonomy. *Why:* gives the carry×vol state variable for conditioning ZAF flow/FX models.

4. **The bond-market impact of the South African sovereign credit-rating downgrade** — SARB Working Paper WP/22/03, 2022. Link: https://www.resbank.co.za/content/dam/sarb/publications/working-papers/2022/WP%202203.pdf — OA PDF (direct). Relevance **5/5**. Findings: quantifies how the 2020 downgrade to sub-IG and WGBI-exclusion risk drove non-resident bond selling, yield spikes and rand weakness. *Why:* models the index-event / downgrade shock channel that produces the biggest ZAF gravity moves.

5. **Are Determinants of Portfolio Flows Always the Same?** companion / **Modelling the Time-Varying Determinants of Portfolio Flows to Emerging Markets** — Kavli & Viegi (working-paper version). Link: https://www.researchgate.net/publication/356301518 — RG (often OA copy). Relevance **4/5**. *Why:* method/robustness backstop to paper #2 with the underlying WP detail.

6. **The dynamics of capital flows in South Africa: an empirical investigation** — (academia.edu hosted). Link: https://www.academia.edu/3207202/The_dynamics_of_capital_flows_in_South_Africa_an_empirical_investigation — likely OA (academia.edu). Relevance **4/5**. Findings: portfolio bias of SA capital flows since mid-1990s; identifies push/pull determinants of level and composition. *Why:* baseline empirical map of SA flow composition.

7. **The composition of capital flows to South Africa** — Ahmed (F.), 2007, *Journal of International Development* 19(8) (Wiley). Link: https://onlinelibrary.wiley.com/doi/abs/10.1002/jid.1324 — PAYWALLED (Wiley). Relevance **4/5**. Findings: SA capital inflows are heavily tilted to **portfolio** (vs FDI); lower exchange-rate volatility would shift composition toward FDI. *Why:* establishes the portfolio-heavy structure that makes ZAF flow-tradeable.

8. **Commodity Prices and Exchange-Rate Volatility: Lessons from South Africa's Capital-Account Liberalisation** — (2014), *Emerging Markets Review* (ScienceDirect). Link: https://www.sciencedirect.com/science/article/abs/pii/S1566014114000028 (RG: https://www.researchgate.net/publication/241760460) — PAYWALLED (ScienceDirect). Relevance **4/5**. Findings: post-liberalisation, flow composition tilted to portfolio; **gold-price volatility** explains much of rand volatility and the share of speculative inflows. *Why:* links the commodity/gold driver to rand vol and flow type.

9. **The impact of capital-flow reversal shocks in South Africa: a stock-and-flow-consistent analysis** — Akın? / (Review of Political Economy / *Int'l Review of Applied Economics*), 2021. Link: https://www.tandfonline.com/doi/full/10.1080/02692171.2021.1888897 — PAYWALLED (T&F). Relevance **4/5**. Findings: models macro/financial transmission of a sudden non-resident outflow shock (rand, yields, balance sheets). *Why:* the downside-gap scenario our risk overlay must price for high-foreign-share ZAF.

10. **Rand, Rates, and Returns: Unravelling the Volatility Nexus in South Africa's Financial Markets** — 2026, *Journal of Risk and Financial Management* 19(3):230 (MDPI, OA). Link: https://doi.org/10.3390/jrfm19030230 — OA. Relevance **4/5**. Findings: **exchange-rate volatility is the dominant, most persistent** driver of SA financial-market risk; rand is the central conduit transmitting global shocks to domestic bonds/equities. *Why:* confirms USD/ZAR should be the lead Y instrument; vol spillover is rand-centric.

11. **An Empirical Analysis of the Impact of Global Risk Sentiment, Gold Prices and Interest-Rate Differentials on Exchange-Rate Dynamics in South Africa** — 2025, *International Journal of Financial Studies* 13(3):120 (MDPI, OA). Link: https://doi.org/10.3390/ijfs13030120 — OA. Relevance **4/5**. Findings (ARDL, 2005–2023): higher global risk → immediate rand depreciation; **rising gold + favourable rate differential → rand strength + inflows**. *Why:* gives the exact regressors (VIX, gold, carry) for a ZAF FX/flow nowcast.

12. **What Drives the Rand/U.S.-Dollar Exchange-Rate Volatility?** — IMF Working Paper WP/16/205 (2016). Link: https://www.imf.org/-/media/websites/imf/imported-full-text-pdf/external/pubs/ft/wp/2016/_wp16205.pdf — OA PDF (direct). Relevance **3.5/5**. Findings: decomposes rand volatility into global vs domestic; large share is global risk/commodity-driven. *Why:* benchmarks how much of ZAR vol is exogenous global vs SA-specific (signal vs noise for our flow attribution).

13. **The South African rand, fundamentals and commodity prices** — (ResearchGate). Link: https://www.researchgate.net/publication/372622013 — RG (often OA). Relevance **3.5/5**. Findings: commodity terms-of-trade and fundamentals jointly explain rand level; commodity causality runs to the rand. *Why:* reinforces commodity overlay for ZAF FX modelling.

14. **What makes the rand so volatile: global or home-made factors?** — Econ3x3 (policy brief, OA). Link: https://www.econ3x3.org/article/what-makes-rand-so-volatile-global-or-home-made-factors — OA. Relevance **3/5**. *Why:* concise accessible decomposition of global vs domestic rand drivers; good sanity check on attribution.

15. **Modelling the rand and commodity prices: a Granger-causality and cointegration analysis** — 2014, *South African Journal of Economic and Management Sciences* (SciELO SA, OA). Link: https://scielo.org.za/scielo.php?script=sci_arttext&pid=S2222-34362014000500011 — OA. Relevance **3/5**. Findings: long-run cointegration + Granger causality from commodity prices → rand. *Why:* validates a commodity feature for the ZAF FX leg.

---

## 5. ScienceDirect / paywalled queue

Retrieve full text via institutional access / ScienceDirect / publisher:
- Kavli & Viegi (2017), *SAJE* 85(1):3–27 — Wiley — https://onlinelibrary.wiley.com/doi/10.1111/saje.12137 (try ResearchGate WP #356301518 for OA).
- Ahmed (2007), "Composition of capital flows to South Africa", *J. Int. Development* — Wiley — https://onlinelibrary.wiley.com/doi/abs/10.1002/jid.1324
- "Commodity Prices & Exchange-Rate Volatility: SA Capital-Account Liberalisation" (2014), *Emerging Markets Review* — **ScienceDirect** — https://www.sciencedirect.com/science/article/abs/pii/S1566014114000028 (RG: 241760460).
- "Impact of capital-flow reversal shocks in South Africa: SFC analysis" (2021) — Taylor & Francis — https://www.tandfonline.com/doi/full/10.1080/02692171.2021.1888897
- "The dynamic influence of the global financial cycle… South Africa's financial cycle" (2025) — T&F (Cogent Econ. & Fin., may be OA) — https://www.tandfonline.com/doi/full/10.1080/23322039.2025.2451051
- Dafe et al. (2023) "Local Currency Bond Markets in Africa: Resilience and Subordination", *Development & Change* — Wiley — https://onlinelibrary.wiley.com/doi/10.1111/dech.12797 (context on SA's high non-resident bond share / subordination).
