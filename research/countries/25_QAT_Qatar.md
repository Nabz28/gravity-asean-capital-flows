# Qatar (QAT) — Gravity Country Dossier

> Scope: Qatar-only capital-flow microstructure and the best Qatar-specific empirical literature.
> Compiled 2026-06-27. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF/order-flow theory) is intentionally excluded — see the 12 global clusters.

---

## 1. Market structure (foreigner view)

**FX — regime & convertibility.** The Qatari riyal (QAR) is **hard-pegged to the USD at QAR 3.64**, a de facto peg since June 1980 and formalized in law by Royal Decree No. 34 of 2001. The Qatar Central Bank (QCB) maintains a narrow intervention band (purchase/sale of USD with onshore banks at QAR 3.6385–3.6415); commercial banks add ~0.24% margin to the public. **The QAR is fully convertible** with no formal capital controls on portfolio flows — a foreign investor faces essentially **zero FX risk** onshore as long as the peg holds. Because monetary policy is subordinated to the peg, **QCB policy rates track the US Fed**, so the "rate" channel for Qatar is really the US rate channel. There is a thin **offshore/forward (NDF-like) market** that gaps from the onshore peg in stress episodes — most visibly during the **June 2017 GCC blockade**, when 1Y QAR forwards blew out and offshore QAR traded weaker than 3.64 before normalizing. So for Gravity: the tradable FX "flow consequence" in Qatar is not spot (pinned), but **peg-stress / forward-points / reserve-drawdown risk** and the **CDS / sovereign-spread channel**.

**Equity — limits, index, size.** The **Qatar Stock Exchange (QSE / "Qatar Exchange", legacy ticker DSM)** is the sole securities market; main benchmarks are the **QE Index (QE20, price-weighted, 20 large caps)** and the **QE All Share Index**. Market cap ≈ **QAR 617 bn (April 2025) ≈ USD 165–180 bn** (~QAR 656 bn / ~USD 180 bn late 2025). **Foreign-ownership history is the central fact for flows:** Qatar was a **frontier market** until **MSCI upgraded it to Emerging Market status in June 2013 (effective May/June 2014)**, jointly with the UAE. Pre-upgrade FOLs were a binding ~25%; post-upgrade, **most listed companies (including state-controlled ones) raised foreign-ownership limits to 100%** (residual 49% caps remain in insurance and commercial agencies absent Cabinet dispensation). This staged FOL liberalization is the single biggest structural driver of measured foreign inflows and is a clean **event-study laboratory** (index-inclusion passive demand + active rerating). Qatar sits in **MSCI EM** (MSCI All Qatar / All Qatar Capped Index) and **FTSE EM**.

**Government bonds — foreign access & index membership.** Qatar issues USD sovereign bonds and **sovereign sukuk** (e.g., a USD 3 bn sukuk within a USD 4 bn 2024 offering at a record-tight spread). Foreign access to **hard-currency** Qatari sovereigns is open and index-driven; the local-currency QAR govvie market is small and largely bank-held. **Index path:** Qatar (with Saudi, UAE, Bahrain, Kuwait) was **added to the JP Morgan EMBI from Jan 2019** (Qatar ~2.6% weight; the GCC tranche drew an estimated up-to-USD-60 bn of active+passive inflows). **In Feb 2025 JPMorgan reclassified Qatar (and Kuwait) as DEVELOPED markets and phased them OUT of the EMBI** over six months — Qatar **formally exited the EMBI end-August 2025**. Net: the EMBI passive bid that supported 2019–2025 is gone; future flow is on a **developed-market / GCC-aggregate** basis rather than EM-index technicals. Qatar is **not** in JPM GBI-EM or FTSE WGBI in a meaningful way (no large free-floating local-currency curve).

---

## 2. Foreign-flow data sources

- **QSE "Shareholder activity" daily file** — the gold-standard flow series. Daily buy/sell **value and volume broken down by nationality (Qatari / GCC / Arab / Foreign) AND by type (retail / institutional)**, per-stock and market-aggregate. Publisher: Qatar Stock Exchange, Other Data Products. URL: https://www.qe.com.qa/other-data-products and market-performance pages https://www.qe.com.qa/market-performance . Subscription/API via realtime@qe.qa. **This 4-investor-group daily series is exactly the dataset every Qatar microstructure paper below uses (foreign individual, foreign institutional, domestic individual, domestic institutional).**
- **QSE daily foreign-ownership / share-ownership file** — daily ownership by demographic (Qatari / GCC individual / Foreign) and remaining FOL headroom in number of shares per stock. Same QSE data-products portal.
- **QSE Market Watch / indices** — live QE Index, QE All Share. https://www.qe.com.qa/market-performance , https://www.qe.com.qa/overview .
- **Qatar Central Bank** — FX reserves, monetary survey, QMR/policy rates, balance-of-payments financial account (portfolio investment). https://www.qcb.gov.qa . Reserve drawdowns are the best high-frequency proxy for peg-stress capital outflow (cf. 2017 blockade).
- **Planning & Statistics Authority (PSA) / Ministry of Finance** — BoP and portfolio-investment stock data; sovereign issuance via the debt office / QCB.
- **US-listed single-country ETF: `QAT` — iShares MSCI Qatar ETF** (BlackRock, launched 2014), tracks **MSCI All Qatar Capped Index**, ~99 holdings, top-10 ≈ 73%. This is the **tradable foreign-demand proxy + the price-consequence instrument** for Gravity (NAV premium/discount, creation/redemption, and US-hours flow). Factsheet: https://www.ishares.com/us/products/264273/ishares-msci-qatar-capped-etf . (No active VanEck single-country Qatar fund found — `QAT` is the one.)
- **Aggregators**: Trading Economics (QE General), Investing.com Qatar indices, Bloomberg DSM:IND — convenient but secondary to the QSE primary files.

---

## 3. Country-specific drivers

What empirically moves Qatari foreign flows / FX / yields / equities (Qatar-specific, evidence-backed):

1. **Index events (dominant).** MSCI frontier→EM upgrade (2013/14) and FOL liberalization to 100% drove the largest structural foreign inflows; MSCI/FTSE semi-annual reviews still move passive demand. On the bond side, **EMBI inclusion (2019)** then **EMBI exit (2025, on DM reclassification)** flip the passive sovereign bid on/off. **Watch index-event calendars — they are the cleanest Qatar flow signal.**
2. **LNG / natural-gas prices, not oil.** Qatar's listed corporates are gas/LNG-oriented; studies find QSE is **insensitive to oil *volatility* but highly sensitive to natural-gas/LNG *price levels*** and to trade-policy uncertainty. This distinguishes Qatar from oil-beta GCC peers.
3. **The peg / US Fed.** With QAR pinned, the **US rate cycle is transmitted directly**; the FX "flow consequence" shows up in **forward points, QCB reserves, and sovereign CDS** rather than spot.
4. **Geopolitical / blockade risk.** The **June 2017 Saudi/UAE/Bahrain/Egypt blockade** caused sharp foreign-fund withdrawals (Moody's flagged outflows ~36% of system liabilities; ~15% GDP hit cited), reserve drawdown, equity drawdown, and volatility-spillover regime shifts vs. GCC peers. Reconciliation (Jan 2021) reversed much of it. Qatar-specific tail risk = regional diplomatic rupture.
5. **Foreign-institutional order flow itself moves volatility.** The headline microstructure finding: **foreign institutional SALES raise market volatility, purchases reduce it** (asymmetric, contemporaneous price impact) — flow is not passive noise but a volatility driver.
6. **Hydrocarbon-fiscal cycle & sovereign liquidity (QIA).** Government/QIA balance-sheet strength underwrites the peg and absorbs shocks; energy revenue cycle sets the macro backdrop.

---

## 4. Key papers

1. **Cross-border equity flows and market volatility: the case of Qatar Exchange** — Walid M.A. Ahmed — 2016 — *International Journal of Emerging Markets* 11(3):395–418. Link: https://www.emerald.com/ijoem/article-abstract/11/3/395/147414 — PAYWALLED (Emerald). Relevance **5/5**. Findings: (a) substantial **contemporaneous price impact** of foreign equity flows on QSE; (b) **foreign institutional sales increase volatility, purchases reduce it** (asymmetric); (c) foreign individual sell trades also raise volatility; GMM estimation on the 4-investor-group daily series. *Why it matters:* the canonical Qatar flow→volatility mapping — directly validates trading the price/vol consequence of foreign net-sells.

2. **The trading patterns and performance of individual vis-à-vis institutional investors in the Qatar Exchange** — Walid M.A. Ahmed — 2014 — *Review of Accounting and Finance* 13(1):24–42. Link: https://www.emerald.com/raf/article-abstract/13/1/24/360083 — PAYWALLED (Emerald). Relevance **5/5**. Findings: institutions are **positive-feedback (momentum)** traders, individuals **negative-feedback (contrarian)**; both herd; institutions outperform across most of the sample; bivariate VAR on daily QSE flows. *Why it matters:* tells us foreign/institutional flow is momentum-driven and predictive of short-horizon returns — core to a flow-following signal.

3. **Analyzing Foreign Investors Behavior in the Emerging Stock Market: Evidence from Qatar Stock Market** — Elsayed Elsiefy & Moustafa Ahmed AbdElaal — 2017 — *Accounting and Finance Research* 6(4):197. Link: https://www.sciedupress.com/journal/index.php/afr/article/view/12306 — OA PDF: https://www.sciedupress.com/journal/index.php/afr/article/download/12306/7571 . Relevance **5/5**. Findings: **Markov-switching** with investor types; foreign institutions **herd but cannot act as market makers**; neither foreign nor domestic investors trigger regime shifts; foreign institutions still **lead market direction in both bull and bear states**; correlations are time-varying. *Why it matters:* regime-conditional view of foreign-flow leadership — informs state-dependent signal weighting.

4. **Predictable returns in an emerging stock market: Evidence from Qatar** — Hesham I. Almujamed — 2018 — *Cogent Business & Management* 5(1):1497573. Link: https://www.tandfonline.com/doi/full/10.1080/23311975.2018.1497573 — **OA (CC-BY)**; EconStor mirror: https://www.econstor.eu/handle/10419/206094 . Relevance **4/5**. Findings: moving-average / technical rules **beat buy-and-hold** on QSE; **weak-form EMH rejected** — prices show exploitable trends/patterns. *Why it matters:* QSE is technically predictable, so flow-driven momentum overlays have a structural edge here.

5. **Are the regional Gulf stock markets weak-form efficient…? (time-varying efficiency, incl. Qatar)** — Lanouar Charfeddine & Karim Ben Khediri — 2016 — *Research in International Business and Finance* / efficiency literature (GCC 2005–2013, wavelet). Link: https://www.researchgate.net/publication/266619653 — PAYWALLED (Elsevier/RIBAF). Relevance **4/5**. Findings: **QSE is not weak-form efficient**; efficiency is **time-varying** and **deteriorates around oil-price crashes**. *Why it matters:* confirms exploitable inefficiency and that the inefficiency is conditional on commodity shocks — a regime gate.

6. **Stock market dependence in crisis periods: Evidence from oil price shocks and the Qatar blockade** — (GCC dependence study) — 2019 — *Research in International Business and Finance*. Link: https://www.sciencedirect.com/science/article/abs/pii/S0275531918311115 — PAYWALLED (ScienceDirect). Relevance **4/5**. Findings: the **2017 blockade significantly raised Qatar–GCC dependence and volatility spillovers** (except Bahrain); oil shocks and the blockade jointly reshape co-movement. *Why it matters:* identifies the blockade as a structural break in Qatar's spillover/flow regime — essential for backtest period-splitting.

7. **Effect of Qatar diplomatic and economic isolation on GCC stock markets: An event study approach** — 2020 — *Finance Research Letters* 37:101782. Link: https://www.sciencedirect.com/science/article/abs/pii/S1544612319304921 — PAYWALLED (ScienceDirect); RePEc: https://ideas.repec.org/a/eee/finlet/v37y2020ics1544612319304921.html . Relevance **4/5**. Findings: Qatar's index **reacted significantly negatively over short event windows, less over longer windows** (resilience); blockading countries saw little/positive abnormal returns. *Why it matters:* quantifies the equity price-consequence of a Qatar-specific geopolitical flow shock and its mean-reversion horizon.

8. **The impact of economic blockade on the performance of Qatari Islamic and conventional banks** — 2020 — *ISRA International Journal of Islamic Finance* 12(3):419. Link: https://www.emerald.com/ijif/article/12/3/419/134797 — likely OA (Emerald IJIF). Relevance **3/5**. Findings: period- and group-wise comparison shows blockade stress on Qatari banks (the dominant QSE sector), with differential Islamic vs conventional resilience. *Why it matters:* banks dominate the QE Index, so bank-level blockade stress maps to index-level foreign-flow sensitivity.

9. **Dynamic spillovers among natural gas, LNG, trade-policy uncertainty, and stock markets (incl. Qatar)** — 2023 — *Resources Policy*. Link: https://www.sciencedirect.com/science/article/abs/pii/S0301420723003999 — PAYWALLED (ScienceDirect). Relevance **4/5**. Findings: Qatar's market shows **highest sensitivity to LNG / natural-gas prices**; QSE insensitive to oil *volatility* but driven by gas *price level* and TPU. *Why it matters:* identifies LNG/gas price as the right commodity driver to feed into a Qatar flow/return model (not Brent).

10. **Dynamic spillovers between oil and stock markets in the GCC (incl. Qatar)** — Lanouar Charfeddine & co. — 2014 — *Energy Economics* 36 (and Awartani & Maghyereh 2013, *Energy Economics*). Link: https://www.sciencedirect.com/science/article/abs/pii/S0140988312003222 — PAYWALLED (ScienceDirect). Relevance **3/5**. Findings: directional oil→equity spillovers across GCC; Qatar's transmission is comparatively muted on oil vs gas. *Why it matters:* baseline energy-spillover map that situates Qatar's distinctive gas (not oil) beta.

11. **Economic Growth and Foreign Direct Investment Inflows: The Case of Qatar** — 2013 — *Procedia (CY-ICER)*. Link: https://www.sciencedirect.com/science/article/pii/S1877042813052257 — likely OA (Procedia/Elsevier OA). Relevance **2/5**. Findings: FDI–growth relationship for Qatar (FDI, not portfolio flow). *Why it matters:* macro backdrop on Qatar's external-financing structure; weak direct portfolio-flow relevance.

12. **GCC's inclusion in JP Morgan's EM Bond Index (Qatar weighting & flow impact)** — Marmore MENA (Kuwait Financial Centre) — practitioner research. Link: https://www.marmoremena.com/en/insights/gccs-inclusion-in-j-p-morgans-em-bond-index-the-hurray-moment/ — OA (open web). Relevance **3/5** (grey lit, but the cleanest source on Qatar's **2.6% EMBI weight** and ~USD 60 bn GCC inflow estimate). *Why it matters:* sizes the passive sovereign bond bid that switched ON in 2019 and OFF in 2025 — direct bond-flow signal.

13. **Effect of Qatar Diplomatic and Economic Isolation on Qatar Stock Market Volatility: An Event Study Approach** — 2020 — (journal/working version). Link: https://www.researchgate.net/publication/342011266 — RG copy. Relevance **3/5**. Findings: event-study GARCH on Qatar-only index volatility around the 2017 isolation. *Why it matters:* Qatar-specific volatility response curve to a geopolitical flow shock — calibrates expected vol expansion.

> Index/structure references (non-paper, primary): MSCI All Qatar Capped Index (https://www.msci.com/www/fact-sheet/msci-all-qatar-index/010321879); BlackRock `QAT` factsheets; Bloomberg/Al-Monitor on the Feb-2025 JPMorgan DM reclassification and EMBI exit (https://www.al-monitor.com/originals/2025/02/jpmorgan-reclassify-qatar-kuwait-developed-markets-what-it-means).

---

## 5. ScienceDirect / paywalled queue

Request via institutional access / ILL:

- **W. Ahmed (2016)** — *Cross-border equity flows and market volatility: the case of Qatar Exchange*, IJOEM 11(3):395–418 — Emerald (DOI 10.1108/IJOEM-11-2013-0177). **HIGHEST PRIORITY** — the core flow→volatility paper.
- **W. Ahmed (2014)** — *Trading patterns and performance of individual vs institutional investors in the Qatar Exchange*, Review of Accounting and Finance 13(1):24–42 — Emerald. **HIGH PRIORITY** — momentum/herding by investor type.
- **Charfeddine & Ben Khediri (2016)** — GCC time-varying efficiency (incl. Qatar), RIBAF — ScienceDirect.
- **Stock market dependence in crisis periods: oil shocks & Qatar blockade (2019)** — RIBAF — ScienceDirect (S0275531918311115).
- **Effect of Qatar diplomatic & economic isolation on GCC stock markets (2020)** — Finance Research Letters 37:101782 — ScienceDirect (S1544612319304921).
- **Dynamic spillovers among natural gas, LNG, TPU & stock markets (2023)** — Resources Policy — ScienceDirect (S0301420723003999).
- **Charfeddine et al. (2014) / Awartani & Maghyereh (2013)** — oil–GCC equity spillovers — Energy Economics — ScienceDirect.
- **Impact of economic blockade on Qatari Islamic & conventional banks (2020)** — ISRA IJIF 12(3) — Emerald (check OA).

Confirmed OA (no queue needed): Almujamed (2018, Cogent/EconStor); Elsiefy & AbdElaal (2017, Sciedu Press); Procedia FDI–Qatar (2013); Marmore EMBI note.
