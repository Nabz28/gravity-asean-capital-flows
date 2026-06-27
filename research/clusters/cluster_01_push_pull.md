# Cluster 01 — Push vs Pull Determinants of EM Capital Flows

Core macro-driver literature for **Gravity-ASEAN**. This cluster establishes *what moves* cross-border capital into emerging markets — the global "push" forces (US rates, VIX/risk aversion, the Global Financial Cycle) versus domestic "pull" forces (growth, returns, country risk). For our purposes this literature is the **detection prior**: it tells us which observable global/local variables co-move with (and partly cause) the flows we want to detect and trade the price consequence of. It is explicitly *not* a flow-forecasting toolkit — most of these papers find flows are hard to forecast but their *drivers and waves* are identifiable, which is exactly the regime/feature layer our algo needs.

**Notation:** Relevance N/5 is for the Gravity-ASEAN build, not academic prestige. Alpha-source tags refer to the project layers: A1 flow momentum, A2 cross-sectional market-neutral L/S, A3 lead-lag/spillover, A4 mechanical/index-rebalancing, A5 carry + risk-regime switch.

---

### [1] What Drives Capital Flows to Emerging Markets? A Survey of the Empirical Literature (2019) — Robin Koepke · Journal of Economic Surveys 33(2), 516–540
- **Link:** https://onlinelibrary.wiley.com/doi/10.1111/joes.12273
- **OA PDF:** https://mpra.ub.uni-muenchen.de/62770/1/MPRA_paper_62770.pdf  (MPRA working-paper version, 2015; verified resolves, 316KB)
- **Relevance:** 5/5
- **Key findings:**
  - Synthesizes ~40 empirical studies into a clean push/pull/global taxonomy; the field's standard reference map.
  - Push factors (global risk aversion / VIX, external/US interest rates, advanced-economy growth) dominate **portfolio debt and equity** flows — the most tradable, highest-frequency flows.
  - Pull factors (domestic output growth, asset returns, country risk) matter across all flow types but relatively more for FDI and banking flows.
  - Driver importance is **time-varying and flow-type-specific** — the same variable flips sign/magnitude across crisis vs calm and across debt/equity/FDI.
- **Why it matters for our algo:** Defines the canonical feature set (VIX, US rates, AE growth, domestic growth/returns/risk) that should seed the detection model behind A1/A3/A5, and warns us to make those features regime-conditional rather than static.
- **Method/Data:** Narrative + tabular meta-survey of the empirical push/pull literature; no new estimation.

---

### [2] Capital Inflows and Real Exchange Rate Appreciation in Latin America: The Role of External Factors (1993) — Guillermo Calvo, Leonardo Leiderman, Carmen Reinhart · IMF Staff Papers 40(1), 108–151
- **Link:** https://www.elibrary.imf.org/view/journals/024/1993/004/article-A005-en.xml
- **OA PDF:** https://mpra.ub.uni-muenchen.de/7125/1/MPRA_paper_7125.pdf  (MPRA repost; uncertain exact-file, see note)
- **Relevance:** 4/5
- **Key findings:**
  - The foundational "external factors" paper: capital inflows to Latin America in the early 1990s were driven largely by conditions *outside* the region (US recession, falling US interest rates).
  - Introduced the empirical push-factor logic that the entire later literature builds on.
  - Common external shocks produced *correlated* inflows and real-exchange-rate appreciation across countries simultaneously — the original "common driver / co-movement" observation.
- **Why it matters for our algo:** The intellectual origin of detecting flow via *external* observables; underpins A3 (regional co-movement / spillover) — if a US-rate shock hits, expect synchronized ASEAN-6 moves, which is a detectable cross-sectional signature.
- **Method/Data:** Principal-components + VAR on monthly reserves/real-exchange-rate data for ~10 Latin American countries, early 1990s.
- **Note:** Authoritative text is the IMF Staff Papers page (paywalled). The MPRA/RePEc handle (pra/mprapa/7125) hosts a reposted version; treat the exact PDF path as *uncertain* — fall back to the IMF eLibrary landing page if it 404s.

---

### [3] Capital Flow Waves: Surges, Stops, Flight, and Retrenchment (2012) — Kristin Forbes, Francis Warnock · Journal of International Economics 88(2), 235–251 (NBER WP 17351)
- **Link:** https://www.nber.org/papers/w17351
- **OA PDF:** https://www.nber.org/system/files/working_papers/w17351/w17351.pdf  (NBER OA, verified pattern)
- **Relevance:** 5/5
- **Key findings:**
  - Defines the four canonical *gross-flow* episodes by separating foreigner vs domestic activity: **Surge** (foreign inflow spike), **Stop** (foreign inflow collapse), **Flight** (domestic outflow spike), **Retrenchment** (domestic outflow collapse).
  - Extreme episodes are driven primarily by **global factors** (especially global risk) and **contagion**, far more than by domestic macro fundamentals.
  - Gross flows, not net, carry the signal — a critical data-construction lesson.
- **Why it matters for our algo:** This is the episode-detection blueprint. Our "detect a flow event then trade the price consequence" design maps almost 1:1 onto Surge/Stop/Flight/Retrenchment; directly seeds A1 (flow momentum) and the event-trigger layer.
- **Method/Data:** Threshold/standard-deviation episode-dating on quarterly gross capital flows, ~50 countries, 1980–2009; probit on global vs domestic vs contagion regressors.

---

### [4] Capital Flows, Push versus Pull Factors and the Global Financial Crisis (2012) — Marcel Fratzscher · Journal of International Economics 88(2), 341–356 (ECB WP 1364)
- **Link:** https://ideas.repec.org/p/ecb/ecbwps/20111364.html
- **OA PDF:** https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1364.pdf  (ECB OA, verified pattern)
- **Relevance:** 5/5
- **Key findings:**
  - During the 2008 crisis, **common (push) shocks** drove the collapse and rebound in flows; in the 2009–10 recovery, **country-specific (pull)** factors dominated cross-country differentiation, especially for EM.
  - Countries with stronger institutions, deeper markets, and better fundamentals attracted disproportionate inflows in the recovery — pull factors are *cross-sectional* differentiators.
  - Uses high-frequency EPFR fund-flow data — directly relevant to our high-frequency detection.
- **Why it matters for our algo:** Establishes the push=common / pull=cross-sectional decomposition that underlies A2 (cross-sectional market-neutral L/S): rank ASEAN-6 on pull characteristics when push is favorable. Also validates EPFR-type data as a flow proxy.
- **Method/Data:** Factor model + panel regressions on EPFR weekly/monthly equity & bond fund flows, 50 countries, 2005–2010.

---

### [5] Push Factors and Capital Flows to Emerging Markets: Why Knowing Your Lender Matters More Than Fundamentals (2019) — Eugenio Cerutti, Stijn Claessens, Damien Puy · Journal of International Economics 119, 133–149 (IMF WP 15/127)
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S002219961930039X
- **OA PDF:** https://www.imf.org/-/media/websites/imf/imported-full-text-pdf/external/pubs/ft/wp/2015/_wp15127.pdf  (IMF WP 15/127, 2015; fetcher 403'd but canonical IMF path — high confidence). Journal version is PAYWALLED (ScienceDirect).
- **Relevance:** 5/5
- **Key findings:**
  - Sensitivity of a country's inflows to global push factors depends on **the composition of its investor/lender base**, not on its own fundamentals.
  - Countries reliant on global funds/few common lenders are far more exposed to push-factor swings; only ~half of EMs are strongly push-sensitive.
  - "Fundamentals" provide much weaker insulation than commonly assumed — investor base is the key conditioning variable.
- **Why it matters for our algo:** Tells us *which* ASEAN-6 markets will react hardest to a detected global-push shock — a conditioning weight for A2/A3. Indonesia/Philippines (foreign-fund-heavy local-bond bases) should show higher push-beta than Vietnam.
- **Method/Data:** Panel on BoP gross inflows + fund-level investor-base data, 34 EMs incl. 8 Asian, 2001–2013.

---

### [6] How Important is the Global Financial Cycle? Evidence from Capital Flows (2019) — Eugenio Cerutti, Stijn Claessens, Andrew K. Rose · IMF Economic Review 67(1), 24–60 (NBER WP 23699 / BIS WP 661)
- **Link:** https://link.springer.com/article/10.1057/s41308-019-00073-5
- **OA PDF:** https://www.bis.org/publ/work661.pdf  (BIS WP 661, 2017; verified resolves, 1.1MB)
- **Relevance:** 5/5
- **Key findings:**
  - The *skeptical* counterpoint to Rey: a single Global Financial Cycle factor + VIX rarely explains more than ~25% of the variation in capital flows.
  - Co-movement is real but **partial and concentrated** — much flow variation is idiosyncratic/country-specific.
  - GFCy explanatory power varies a lot by flow type and by country group.
- **Why it matters for our algo:** A direct quantification of the *detectable common component* — tells us roughly how much of ASEAN-6 flow variance a global-factor detector can capture (a quarter) vs how much must come from local/cross-sectional signals (A2). Critical for sizing expectations on A1 vs A2.
- **Method/Data:** Dynamic factor models on BoP flows disaggregated by type/direction, 85 countries, 1990Q1–2015Q4.

---

### [7] Dilemma not Trilemma: The Global Financial Cycle and Monetary Policy Independence (2015) — Hélène Rey · NBER WP 21162 (Jackson Hole 2013)
- **Link:** https://www.nber.org/papers/w21162
- **OA PDF:** https://www.nber.org/system/files/working_papers/w21162/w21162.pdf  (NBER OA, verified pattern)
- **Relevance:** 5/5
- **Key findings:**
  - There is a **Global Financial Cycle** in capital flows, asset prices, and credit that co-moves globally and tracks the **VIX**.
  - The GFCy collapses the Mundellian trilemma to a *dilemma*: independent monetary policy requires capital-account management regardless of the exchange-rate regime.
  - US monetary policy is a central driver of the cycle, transmitted through global risk appetite and leverage.
- **Why it matters for our algo:** The theoretical backbone for using **VIX / US-rate / risk-appetite as the master push regime switch** — directly the A5 risk-regime gate (carry only when GFCy is risk-on) and a global state variable for the whole detection stack.
- **Method/Data:** VAR + factor analysis on global asset prices, gross flows, credit; conceptual synthesis.

---

### [8] U.S. Monetary Policy and the Global Financial Cycle (2020) — Silvia Miranda-Agrippino, Hélène Rey · Review of Economic Studies 87(6), 2754–2776 (NBER WP 21722)
- **Link:** https://academic.oup.com/restud/article/87/6/2754/5834728
- **OA PDF:** https://www.nber.org/system/files/working_papers/w21722/w21722.pdf  (NBER OA, verified pattern)
- **Relevance:** 4/5
- **Key findings:**
  - Identifies that **US monetary tightening** causes a significant fall in the single global factor pricing risky assets worldwide — a quantified causal push channel.
  - One global factor explains a large share of co-movement in world risky-asset prices; it contracts after US tightening, with global financial conditions, leverage and credit following.
  - Provides clean SVAR identification of the GFCy's US-policy driver.
- **Why it matters for our algo:** Gives the **lead variable** (US monetary-policy surprises) for A3 lead-lag: a Fed shock should mechanically precede ASEAN-6 risk-asset and flow moves, creating a detectable lead-lag we can trade.
- **Method/Data:** SVAR with external instruments (high-frequency monetary surprises), monthly, 1980–2010s.

---

### [9] Surges (2014) — Atish Ghosh, Mahvash Qureshi, Jun Il Kim, Juan Zalduendo · Journal of International Economics 92(2), 266–285 (IMF WP 12/22)
- **Link:** https://ideas.repec.org/a/eee/inecon/v92y2014i2p266-285.html
- **OA PDF:** https://papers.ssrn.com/sol3/Delivery.cfm/wp1222.pdf?abstractid=1997735&mirid=1  (IMF WP 12/22 via SSRN; uncertain — SSRN delivery links can be session-gated). Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 4/5
- **Key findings:**
  - Global push factors (US rates, global risk aversion) act as **"gatekeepers"** — they determine *whether* a surge season opens at all.
  - *Conditional* on the gate being open, *which* EM gets the surge and *how big* is governed by domestic pull (financing need, capital-account openness, exchange-rate regime).
  - Liability-driven surges (nonresident inflows) are far more push/contagion-sensitive than asset-driven ones.
- **Why it matters for our algo:** Formalizes a **two-stage detector**: a global gate (push regime) AND a cross-sectional selector (pull characteristics) — exactly the A5-gate-then-A2-selection architecture.
- **Method/Data:** Surge-dating + two-stage probit/multinomial on gross inflows, ~50 EMs, 1980–2009.

---

### [10] Capital Flow Waves—or Ripples? Extreme Capital Flow Movements Since the Crisis (2021) — Kristin Forbes, Francis Warnock · Journal of International Money and Finance 116 (NBER WP 26851)
- **Link:** https://www.nber.org/papers/w26851
- **OA PDF:** https://dspace.mit.edu/bitstream/handle/1721.1/144125/SSRN-id3554872.pdf?sequence=2&isAllowed=n  (MIT DSpace OA; fetcher 405'd on auto-HEAD but standard bitstream path — high confidence). Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 5/5
- **Key findings:**
  - Post-GFC, extreme episodes shrank from "waves" to "ripples" — smaller, less globally synchronized.
  - Crucially, post-crisis episodes are **less correlated with global risk (VIX)** and **more correlated with oil prices** and other specific shocks.
  - The structural break warns that pre-2010 push-factor relationships are not stable out-of-sample.
- **Why it matters for our algo:** A direct regime-stability warning — any VIX-centric detector calibrated on 2000s data will be mis-weighted for the 2010s+; argues for adaptive weights and adding commodity/oil features. Updates the [3] episode dictionary to the modern sample.
- **Method/Data:** Same Forbes-Warnock episode methodology extended through 2019 + COVID onset; ~50 countries.

---

### [11] Capital Flows to Emerging Market Economies: A Brave New World? (2014) — Shaghil Ahmed, Andrei Zlate · Journal of International Money and Finance 48(B), 221–248 (Fed IFDP 1081)
- **Link:** https://www.federalreserve.gov/econres/ifdp/capital-flows-to-emerging-market-economies-a-brave-new-world.htm
- **OA PDF:** https://www.federalreserve.gov/pubs/ifdp/2013/1081/ifdp1081.pdf  (Fed IFDP 1081, 2013; verified URL from search)
- **Relevance:** 4/5
- **Key findings:**
  - Growth and interest-rate **differentials** (EM minus AE) and global risk appetite are the robust drivers of net private EM inflows.
  - Finds a structural change post-crisis: greater sensitivity of flows to these differentials in the QE era.
  - Unconventional US monetary policy (QE) had an additional, statistically distinct effect on EM inflows beyond the rate differential.
- **Why it matters for our algo:** Confirms **rate/growth differentials** as a core carry-detection feature for A5, and that the differential's *price* (flow sensitivity) is itself regime-dependent — a feature, not a bug, for our switch.
- **Method/Data:** Panel regressions on net private flows, ~12 EMs, 2002–2013; differential + risk-appetite + QE-dummy specification.

---

### [12] Tapering Talk: The Impact of Expectations of Reduced Federal Reserve Security Purchases on Emerging Markets (2015) — Barry Eichengreen, Poonam Gupta · Emerging Markets Review 25, 1–15 (World Bank PRWP 6754)
- **Link:** https://documents.worldbank.org/curated/en/876841468149666997
- **OA PDF:** https://documents1.worldbank.org/curated/en/876841468149666997/pdf/WPS6754.pdf  (World Bank PRWP 6754, 2014; verified URL from search)
- **Relevance:** 4/5
- **Key findings:**
  - In the May–Aug 2013 taper tantrum, the cross-sectional impact was governed by **market size/liquidity** and by *prior* real-appreciation and current-account widening — **not** by headline fundamentals (deficit, debt, reserves, growth).
  - Investors differentiated on *exit-ability* (deep, liquid markets sold off more because they could be sold).
  - A clean natural experiment of a pure push shock hitting a cross-section of EMs.
- **Why it matters for our algo:** The cleanest evidence on the **cross-sectional shape of a push shock** — tells our A2 layer which ASEAN-6 markets are most exposed to a Fed-driven sell-off (the liquid ones: Indonesia, Thailand) and that liquidity, not fundamentals, is the right cross-sectional sort key.
- **Method/Data:** Cross-sectional regressions of exchange-rate/reserve/equity changes on country characteristics across ~50 EMs, April–August 2013 window.

---

### [13] Emerging Market Volatility: Lessons from the Taper Tantrum (2014) — Ratna Sahay, Vivek Arora, et al. · IMF Staff Discussion Note SDN/14/09
- **Link:** https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf
- **OA PDF:** https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf  (IMF SDN OA, verified URL from search)
- **Relevance:** 3/5
- **Key findings:**
  - EMs with stronger macro fundamentals and deeper/more-liquid markets fared *somewhat* better in subsequent tantrum waves (a partial counterpoint to Eichengreen-Gupta's "fundamentals didn't matter").
  - Better-communicated, more-credible policy frameworks reduced volatility transmission.
  - Differentiation across EMs increased through 2013–14 as markets re-priced country risk.
- **Why it matters for our algo:** Adds a fundamentals/credibility dimension to the cross-sectional sort for A2, and characterizes the *time path* of a spillover episode (waves, not a single shock) relevant to A3 holding-period design.
- **Method/Data:** Event-study + cross-country panel around 2013 tantrum episodes; policy-oriented IMF note.

---

### [14] What Drives Different Types of Capital Flows and Their Volatilities in Developing Asia? (2011) — Rogelio Mercado Jr., Cyn-Young Park · ADB Working Paper on Regional Economic Integration 84 (pub. in Intl. Economic Journal 2011)
- **Link:** https://www.adb.org/publications/what-drives-different-types-capital-flows-and-their-volatilities-developing-asia
- **OA PDF:** https://www.adb.org/sites/default/files/publication/29154/wp84-mercado-park-types-volatilities-capital-flows-0.pdf  (ADB OA; fetcher 403'd but URL is direct from ADB site — high confidence)
- **Relevance:** 4/5
- **Key findings:**
  - **Developing-Asia-specific** push/pull decomposition by flow type (FDI, portfolio, other/bank).
  - Pull factors generally dominate flow *levels*; a distinct **regional factor** is significant — Asia co-moves as a bloc beyond global push.
  - Volatility of flows (not just levels) has its own push/pull determinants — portfolio and bank flows are the volatile, push-sensitive ones.
- **Why it matters for our algo:** The most directly on-target regional paper: confirms an **ASEAN/Asia regional common factor** above the global one — the empirical basis for an Asia-bloc detector and for A3 intra-ASEAN lead-lag (Singapore/regional hub leading the periphery).
- **Method/Data:** Panel regressions on flow levels and volatilities by type, developing-Asia sample, 1980s–2009.

---

### [15] Capital Flow Data — A Guide for Empirical Analysis and Real-Time Tracking (2024) — Robin Koepke, Simon Paetzold · International Journal of Finance & Economics 29(1), 311–331 (IMF WP 20/171)
- **Link:** https://onlinelibrary.wiley.com/doi/full/10.1002/ijfe.2687
- **OA PDF:** https://www.econstor.eu/bitstream/10419/288216/1/IJFE_IJFE2687.pdf  (EconStor OA published version; verified URL from search)
- **Relevance:** 5/5
- **Key findings:**
  - Definitive map of the capital-flow datasets: **BoP (slow, authoritative)** vs **high-frequency proxies (IIF, EPFR)** — what each measures, their biases, and how to reconcile them.
  - In a nowcasting horse-race, IIF and EPFR proxies cut BoP-portfolio-flow forecast error by 80–90% vs an AR baseline; **daily/weekly** proxies beat monthly in the first half of a quarter; IIF generally beats EPFR.
  - High-frequency proxies flagged the March-2020 COVID reversal in near-real-time — proof the proxies carry tradable, timely signal.
- **Why it matters for our algo:** This is our **data-engineering bible** for the detection layer — it tells us exactly which high-frequency series (EPFR fund flows, IIF tracker) to ingest as the flow-proxy target for A1, and how they map to ground-truth BoP. Foundational for building the detector at all.
- **Method/Data:** Dataset survey + nowcasting evaluation; constructs a monthly portfolio-flow series reconciled to BoP, EMs, 2000s–2020.

---

### [16] Fed Policy Expectations and Portfolio Flows to Emerging Markets (2018) — Robin Koepke · Journal of International Financial Markets, Institutions & Money 55, 170–194 (IIF WP / MPRA 63519)
- **Link:** https://ideas.repec.org/a/eee/intfin/v55y2018icp170-194.html
- **OA PDF:** https://mpra.ub.uni-muenchen.de/63519/1/MPRA_paper_63519.pdf  (MPRA OA, 2015; verified URL from search). Journal version PAYWALLED (ScienceDirect).
- **Relevance:** 4/5
- **Key findings:**
  - It is the **surprise/expectations component** of Fed policy (not the level) that moves EM portfolio inflows — shifts toward expected easier policy pull inflows in, and vice versa.
  - Uses high-frequency EPFR portfolio-flow data and market-implied Fed-path measures.
  - Provides a directly constructible *push-surprise* regressor.
- **Why it matters for our algo:** Hands us a concrete, real-time **push-surprise feature** (change in market-implied Fed path) that leads EM portfolio flows — a prime input to the A1 detector and the A3 lead-lag signal, and the trigger logic for A5's risk gate.
- **Method/Data:** Time-series regressions of EPFR EM portfolio flows on Fed-funds-futures-implied expectation changes, 2010s monthly/weekly.

---

## Cluster coverage notes
- **Canonical/seminal:** [2] Calvo-Leiderman-Reinhart, [3] Forbes-Warnock, [4] Fratzscher, [7] Rey, [9] Ghosh et al. — the spine of the field.
- **Method-applicable (directly buildable features/detectors):** [1], [8], [12], [15], [16].
- **EM/Asia-specific:** [5] (8 Asian EMs), [12]/[13] (taper tantrum incl. Indonesia "fragile five"), [14] (developing-Asia regional factor — most on-target).
- **Recent (2019–2026):** [1] 2019, [5] 2019, [6] 2019, [8] 2020, [10] 2021, [15] 2024. (Watch-item, not catalogued separately: IMF GFSR April-2026 ch.2 on EM capital flows and the role of global investors — newest institutional synthesis; landing https://www.imf.org/-/media/files/publications/gfsr/2026/april/english/ch2.pdf.)
- **ScienceDirect/Elsevier-paywalled (we have proxy access) where the journal version is the citable one:** [5], [9], [10], [16] all have free WP/OA versions listed above, so proxy is a backup, not a necessity. Calvo et al. [2] journal text (IMF Staff Papers) is the main paywall risk.
