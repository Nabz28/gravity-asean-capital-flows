# Cluster 06 — Diebold-Yilmaz Connectedness & Spillover Networks

**Alpha source served:** A3 — lead-lag / spillover. Detect that one ASEAN market (or a global push factor) transmits flow shocks to others, trade the *receiver* before it catches up, and use a total-connectedness index as a contagion risk-control / regime gauge.

**Cluster scope:** The Diebold-Yilmaz (DY) generalized-FEVD connectedness machinery, its TVP-VAR refinement (Antonakakis-Chatziantoniou-Gabauer), the frequency-domain extension (Baruník-Křehlík), the methodological foundations (Pesaran-Shin generalized VAR), and applications to capital/portfolio flows and Asian/ASEAN equity & FX markets.

**Status legend:** OA = direct open-access PDF verified or strongly available · PAYWALLED = journal version behind paywall · SD = ScienceDirect-only for the version of record.

---

## A. Core methodology (the DY program)

### 1. Diebold & Yilmaz (2009) — Measuring Financial Asset Return and Volatility Spillovers, with Application to Global Equity Markets
- **Link:** https://academic.oup.com/ej/article-abstract/119/534/158/5089555 (Economic Journal 119(534):158-171) · DOI 10.1111/j.1468-0297.2008.02208.x
- **OA PDF:** Author page http://www.ssc.upenn.edu/~fdiebold/papers/paper75/DY2final.pdf · NBER WP w13811 https://www.nber.org/papers/w13811 · Koç working paper https://ideas.repec.org/p/koc/wpaper/0705.html
- **Relevance:** 5/5 — the seed paper; defines the spillover index our A3 contagion gauge descends from.
- **Key findings:** Single intuitive "spillover index" from FEVD of a VAR over 19 global equity markets (early-1990s on). Return spillovers trend gently upward but show no bursts; volatility spillovers show no trend but clear crisis bursts. First demonstration that one scalar can track cross-market transmission through time via rolling windows.
- **Why it matters for our algo:** Establishes the rolling total-connectedness index = our contagion risk-control dial. The return-vs-volatility split tells us return spillovers are the tradeable lead-lag signal while volatility spillovers are the risk-off regime flag.
- **Method/Data:** Cholesky-orthogonalized VAR FEVD (order-dependent — superseded by #2). Weekly global equity returns/volatilities, rolling windows.

### 2. Diebold & Yilmaz (2012) — Better to Give than to Receive: Predictive Directional Measurement of Volatility Spillovers
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S016920701100032X (Int. J. Forecasting 28(1):57-66) · DOI 10.1016/j.ijforecast.2011.02.006 — **SD** for version of record
- **OA PDF:** SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1536123 (working-paper version, downloadable)
- **Relevance:** 5/5 — the workhorse. *Directional* (TO/FROM/NET) decomposition is exactly the transmitter-vs-receiver split A3 needs.
- **Key findings:** Replaces Cholesky with the **generalized VAR (KPPS) FEVD**, making the index invariant to variable ordering. Introduces directional spillovers: TO-others, FROM-others, NET (TO minus FROM), and NET-pairwise. Applies to US stock/bond/FX/commodity 1999-2010; cross-market spillovers limited pre-crisis then spike post-Lehman, mostly *from* equities.
- **Why it matters for our algo:** NET-directional and NET-pairwise are the literal A3 trade signal — a positive NET-pairwise from market X to market Y means X leads Y, so trade Y on X's shock. Order-invariance removes the arbitrary-ordering objection that would otherwise plague an ASEAN VAR.
- **Method/Data:** Generalized FEVD (Pesaran-Shin), rolling 200-day windows, total/directional/net/pairwise tables.

### 3. Diebold & Yilmaz (2014) — On the Network Topology of Variance Decompositions: Measuring the Connectedness of Financial Firms
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304407614000037 (J. Econometrics 182(1):119-134) · DOI 10.1016/j.jeconom.2014.04.012 — **SD** for version of record
- **OA PDF:** Author page (verified, 2MB) https://www.sas.upenn.edu/~fdiebold/papers/paper106/dieboldandyilmaz2011.pdf · NBER w17490 https://www.nber.org/papers/w17490
- **Relevance:** 5/5 — formalizes connectedness as a weighted, directed **network**; bridges DY indices and network science.
- **Key findings:** Variance decompositions ARE adjacency matrices of weighted directed networks. Total connectedness = mean off-diagonal; TO/FROM = weighted out-/in-degree. Tracks daily connectedness of major US financial institutions' return volatilities with emphasis on 2007-08.
- **Why it matters for our algo:** Gives us the node-level vocabulary (in-degree/out-degree, net transmitter/receiver) to rank ASEAN markets as systematic transmitters vs receivers — the static backbone behind A3 pair selection.
- **Method/Data:** Generalized FEVD as network adjacency; rolling windows; US financials' realized volatilities.

### 4. Pesaran & Shin (1998) — Generalized Impulse Response Analysis in Linear Multivariate Models
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0165176598000099 (Economics Letters 58(1):17-29) · DOI 10.1016/S0165-1765(97)00214-0 — **SD** for version of record
- **OA PDF:** No clean author OA; preprint via York https://pure.york.ac.uk/portal/en/publications/generalised-impulse-response-analysis-in-linear-multivariate-mode/ ; widely mirrored. Mark **PAYWALLED** for the version of record.
- **Relevance:** 4/5 — the econometric foundation the whole DY-2012-onward edifice rests on.
- **Key findings:** Generalized impulse responses / generalized FEVD that do not require orthogonalization and are invariant to variable ordering. This is the exact device DY (2012/2014) imported.
- **Why it matters for our algo:** We must implement this GFEVD correctly (own-shock normalization, row-sum rescaling). Citing the primitive keeps our method defensible and lets us reason about the assumptions (no structural identification — connectedness ≠ causal).
- **Method/Data:** Pure econometric theory for unrestricted and cointegrated VARs.

### 5. Diebold & Yilmaz (2022/2023) — On the Past, Present, and Future of the Diebold-Yilmaz Approach to Dynamic Network Connectedness
- **Link:** https://arxiv.org/abs/2211.04184 (J. Econometrics, retrospective/Jubilee)
- **OA PDF:** **OA** https://arxiv.org/pdf/2211.04184 (CC-BY 4.0)
- **Relevance:** 4/5 — best single map of the entire program, including extensions and open problems.
- **Key findings:** Authors' own retrospective + prospective survey of the connectedness research line, centered on DY-2014; discusses estimation choices, network interpretation, and future directions.
- **Why it matters for our algo:** Fast orientation to which variants matter and the known pitfalls — saves us from re-deriving the design space for the A3 connectedness module.
- **Method/Data:** Survey / methodological essay.

---

## B. Refinements & extensions (TVP-VAR, frequency, asymmetry)

### 6. Antonakakis, Chatziantoniou & Gabauer (2020) — Refined Measures of Dynamic Connectedness based on Time-Varying Parameter Vector Autoregressions
- **Link:** https://www.mdpi.com/1911-8074/13/4/84 (J. Risk & Financial Management 13(4):84) · DOI 10.3390/jrfm13040084 — **OA journal**
- **OA PDF:** MDPI OA (above) · earlier MPRA version (verified, 2.4MB) https://mpra.ub.uni-muenchen.de/78282/1/MPRA_paper_78282.pdf
- **Relevance:** 5/5 — the **TVP-VAR connectedness** standard; what we should actually implement for A3.
- **Key findings:** Replaces rolling-window VAR with a Kalman-filtered **time-varying parameter VAR** + time-varying covariance. Removes the arbitrary window-length choice, eliminates rolling-window outlier sensitivity, and yields connectedness at every t with no observation loss — better for short ASEAN samples.
- **Why it matters for our algo:** This is the engine of choice: no window to tune, smooth daily NET-directional series, robust at sample edges (critical for live trading near the most recent date). The companion `ConnectednessApproach` R package operationalizes it.
- **Method/Data:** TVP-VAR (forgetting-factor Kalman filter) + generalized FEVD; illustrated on 4 major FX rates.

### 7. Baruník & Křehlík (2018) — Measuring the Frequency Dynamics of Financial Connectedness and Systemic Risk
- **Link:** https://academic.oup.com/jfec/article-abstract/16/2/271/4868603 (J. Financial Econometrics 16(2):271-296) · DOI 10.1093/jjfinec/nby001
- **OA PDF:** **OA** arXiv https://arxiv.org/abs/1507.01729 → https://arxiv.org/pdf/1507.01729 ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2627599
- **Relevance:** 5/5 — **frequency-domain** decomposition: separates short-run vs long-run connectedness.
- **Key findings:** Spectral representation of the FEVD splits connectedness into frequency bands (short/medium/long horizon). Empirically, much volatility connectedness in US financials is created at *long* horizons (low frequencies) = persistent systemic risk; returns connect more at short horizons.
- **Why it matters for our algo:** A3 lead-lag is fundamentally a horizon question. Short-frequency (1-5 day) connectedness is the tradeable fast-spillover band; long-frequency connectedness is the slow contagion/risk regime. Lets us build the receiver trade on the high-frequency band while gating risk on the low-frequency band.
- **Method/Data:** Spectral (frequency-band) generalized FEVD; the `frequencyConnectedness` R package.

### 8. Baruník, Kočenda & Vácha (2016) — Asymmetric Connectedness on the U.S. Stock Market: Bad and Good Volatility Spillovers
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1386418115000622 (J. Financial Markets 27:55-78) · DOI 10.1016/j.finmar.2015.09.003 — **SD** for version of record
- **OA PDF:** **OA** arXiv https://arxiv.org/pdf/1308.1221 ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2306489 ; code https://github.com/barunik/sam
- **Relevance:** 4/5 — **sign-asymmetric** connectedness (bad vs good volatility) — directional risk for A3.
- **Key findings:** Spillover Asymmetry Measure (SAM): downside ("bad") and upside ("good") volatility spill at different magnitudes that vary over time and sector. Bad-volatility spillovers often dominate in stress.
- **Why it matters for our algo:** Contagion we care about is asymmetric — receivers catch *downside* shocks harder. Decomposing NET spillovers into bad/good lets A3 weight the short-the-receiver case more aggressively than the long case.
- **Method/Data:** Realized semivariances → DY connectedness on bad/good components; liquid US stocks across 7 sectors.

### 9. Baruník, Kočenda & Vácha (2017) — Asymmetric Volatility Connectedness on the Forex Market
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0261560617301109 (J. International Money & Finance 77:39-56) · DOI 10.1016/j.jimonfin.2017.06.003 — **SD** for version of record
- **OA PDF:** **OA** arXiv https://arxiv.org/pdf/1607.08214 ; SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2815151 ; code https://github.com/barunik/sam2N
- **Relevance:** 4/5 — asymmetric connectedness applied to **FX**, the channel through which ASEAN flow shocks transmit.
- **Key findings:** On major currencies, asymmetries in volatility spillovers are driven mainly by *bad* volatility; spillover asymmetry is sizable and time-varying.
- **Why it matters for our algo:** ASEAN cross-border flow shocks hit FX first. A bad/good FX-connectedness layer feeds A3's currency leg and the contagion control directly.
- **Method/Data:** Realized semivariance connectedness on G-x FX rates; intraday data.

---

## C. Applications — networks, banks, sovereigns

### 10. Demirer, Diebold, Liu & Yilmaz (2018) — Estimating Global Bank Network Connectedness
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1002/jae.2585 (J. Applied Econometrics 33(1):1-15) · DOI 10.1002/jae.2585
- **OA PDF:** **OA** author page (verified, title confirmed, 1.6MB) https://www.sas.upenn.edu/~fdiebold/papers2/DDLYpaper.pdf · NBER w23140 https://www.nber.org/papers/w23140
- **Relevance:** 4/5 — high-dimensional (LASSO) connectedness; geographic structure of equity connectedness.
- **Key findings:** LASSO-regularized VAR over the top 150 global banks (2003-2014). Equity connectedness has a strong **geographic** component and rises in crises (GFC, each European-debt wave), driven by *cross-country* linkages; sovereign-bond connectedness lacks the geographic clustering.
- **Why it matters for our algo:** Validates two A3 priors: (a) connectedness is regional/geographic — ASEAN-vs-global blocks are real; (b) crisis spikes come from *cross-border* links, exactly the flow-contagion A3 hedges. LASSO shows how to keep the VAR estimable as we add markets.
- **Method/Data:** LASSO/adaptive-elastic-net VAR + generalized FEVD; 150 banks' equity & CDS.

### 11. Diebold & Yilmaz (2016) — Trans-Atlantic Equity Volatility Connectedness: U.S. and European Financial Institutions, 2004-2014
- **Link:** https://academic.oup.com/jfec/article/14/1/81/2412318 (J. Financial Econometrics 14(1):81-127) · DOI 10.1093/jjfinec/nbv021
- **OA PDF:** SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3680198 (downloadable working-paper version). Version of record **PAYWALLED** (Oxford).
- **Relevance:** 4/5 — clean two-region directional-connectedness case study; template for ASEAN-vs-global.
- **Key findings:** 2007-08 directional connectedness ran US→Europe; turned bi-directional late 2008; an unprecedented Europe→US surge in June 2011 tracked EU financial deterioration. Demonstrates how NET-directional flips diagnose who is leading whom in real time.
- **Why it matters for our algo:** Direct prototype for A3 — substitute "US/Europe" with "global push / ASEAN" or "Singapore-HK / rest-of-ASEAN" and the NET-directional-flip is the entry trigger.
- **Method/Data:** Generalized FEVD connectedness; realized volatilities of US & EU financial institutions.

### 12. Bostancı & Yilmaz (2020) — How Connected is the Global Sovereign Credit Risk Network?
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0378426620301552 (J. Banking & Finance 113:105761) · DOI 10.1016/j.jbankfin.2020.105761 — **SD** for version of record
- **OA PDF:** SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2638908 (working-paper version, downloadable). Mark **PAYWALLED** for VoR.
- **Relevance:** 4/5 — connectedness of sovereign CDS; **trade and capital flows determine pairwise connectedness**.
- **Key findings:** Builds a sovereign-credit-risk connectedness network across countries; shows pairwise connectedness is driven by bilateral **trade and capital flows** and geographic proximity — a direct empirical link from capital flows to connectedness.
- **Why it matters for our algo:** Justifies using bilateral capital-flow intensity as a *prior/weighting* on the ASEAN connectedness graph, and supports the contagion-control use case (sovereign-risk spillover as a macro gate on A3 positions).
- **Method/Data:** Generalized FEVD on sovereign CDS spreads; gravity-style regressions on trade/capital-flow determinants.

---

## D. Applications — capital / portfolio flows (closest to A3 data)

### 13. Bathia, Demirer, Ferrer & Raheem (2023) — Cross-border Capital Flows and Information Spillovers across the Equity and Currency Markets in Emerging Economies
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0261560623001493 (J. International Money & Finance 139:102795) · DOI 10.1016/j.jimonfin.2023.102795 — **SD** for version of record
- **OA PDF:** Queen Mary repository record https://qmro.qmul.ac.uk/xmlui/handle/123456789/91102 (accepted manuscript likely deposited — check "View/Open"). Mark **PAYWALLED + SD** if AM not retrievable.
- **Relevance:** 5/5 — capital flows *driving* equity-FX return spillovers in EMs — almost exactly the A3 thesis.
- **Key findings:** Across 12 EMs, causal effects of international **debt and equity flows** on equity↔FX return spillovers are concentrated at *lower quantiles* of connectedness — i.e., capital-flow information tends to *ease* transmission in calm states but the relationship is state-dependent.
- **Why it matters for our algo:** Direct evidence that the X-side (capital flows) Granger-informs the Y-side (cross-market spillovers) we trade in A3 — and that the effect is nonlinear/quantile-dependent, so the flow-shock signal should be conditioned on the connectedness regime.
- **Method/Data:** DY connectedness (equity & FX returns) + quantile causality on debt/equity flow series; 12 emerging economies.

### 14. SEACEN Working Paper 04/2022 (Sla & co-authors) — Portfolio Capital Flows and the US Dollar Exchange Rate: Viewed from the Lens of Time and Frequency Dynamics of Connectedness
- **Link:** https://ideas.repec.org/p/sea/wpaper/wp48.html ; journal version https://www.sciencedirect.com/science/article/abs/pii/S1057521923002703 (Int. Rev. Financial Analysis) — **SD** for VoR
- **OA PDF:** **OA** (verified, downloadable 43-page PDF, 3.5MB) https://www.seacen.org/publications/RePEc/702001-100482-PDF.pdf
- **Relevance:** 5/5 — connectedness of **daily non-resident portfolio flows** + USD, time AND frequency domain. Best single methodological template for A3 on flow data.
- **Key findings:** Constructs DY (2009/2012/2014) + Baruník-Křehlík frequency connectedness of daily non-resident debt and equity portfolio flows for a set of EMs; assesses how a broad-EM USD shock reshapes flow interconnections over calm vs turbulent times and across horizons.
- **Why it matters for our algo:** This is the closest published blueprint to A3's exact construction — daily portfolio-flow connectedness, frequency-split, USD as the global push factor. Directly portable to an ASEAN non-resident flow panel.
- **Method/Data:** DY total/directional + Baruník-Křehlík frequency connectedness on daily non-resident portfolio-flow series and the EM USD index.

---

## E. Applications — Asian / ASEAN equity & FX markets

### 15. Mateus, Bagirov & Mateus (2024) — Return and Volatility Connectedness and Net Directional Patterns in Spillover Transmissions: East and Southeast Asian Equity Markets
- **Link:** https://onlinelibrary.wiley.com/doi/10.1111/irfi.12435 (International Review of Finance 24(1):83-103) · DOI 10.1111/irfi.12435
- **OA PDF:** Not confirmed OA; check Wiley + author ResearchGate. Mark **PAYWALLED** (Wiley) unless AM posted.
- **Relevance:** 5/5 — **the** core ASEAN5+5 connectedness paper; identifies the net transmitters A3 must trade around.
- **Key findings:** Over ASEAN5+5 (Jan-2003–Jul-2021), **Singapore, Hong Kong and South Korea are the constant, largest net transmitters**; Singapore is the sole net transmitter to all others; **China is the sole net recipient** despite its size. Return spillovers intensify in turmoil (GFC, COVID) then revert.
- **Why it matters for our algo:** Hands A3 its transmitter/receiver ranking on a plate — trade ASEAN receivers (and China) on shocks emanating from Singapore/HK/Korea. The mean-revert-after-stress pattern bounds the holding horizon.
- **Method/Data:** Generalized-VAR FEVD connectedness + Bai-Perron structural-break controls; ASEAN5+5 daily equity returns & volatilities.

### 16. Kuo & Chiang (2025) — Spillover Effects and Network Connectedness among Stock Markets: Evidence from the U.S. and Asia
- **Link:** https://link.springer.com/article/10.1007/s11156-024-01291-3 (Review of Quantitative Finance & Accounting 64(1)) · DOI 10.1007/s11156-024-01291-3
- **OA PDF:** Not confirmed OA; check Springer / ResearchGate https://www.researchgate.net/publication/384015463. Mark **PAYWALLED** (Springer) unless AM posted.
- **Relevance:** 4/5 — US↔Asia directional spillover network across GFC/COVID sub-periods.
- **Key findings:** Total & net-pairwise spillovers larger in GFC than COVID (except Hong Kong); US→Asia directional spillover stronger in GFC, Asia→US stronger in COVID — the global push direction is regime-dependent.
- **Why it matters for our algo:** Confirms the global-push (US) → Asia leg of A3 and warns that its direction/strength shifts across crisis types, so the lead-lag sign must be estimated dynamically (supports the TVP-VAR choice in #6).
- **Method/Data:** DY spillover index + network; US & Asian equity indices across crisis sub-periods.

### 17. The Impact of COVID-19 on the Connectedness of Stock Index in ASEAN+3 Economies (2022, Mathematics, MDPI)
- **Link:** https://www.mdpi.com/2227-7390/10/9/1417 (Mathematics 10(9):1417) · DOI 10.3390/math10091417 — **OA journal**
- **OA PDF:** **OA** MDPI (PDF link on the article page; landing page returned HTTP 403 to the fetcher but the article is gold-OA and freely downloadable in-browser).
- **Relevance:** 4/5 — ASEAN+3 connectedness with COVID emphasis; JKSE (Indonesia) flips to net transmitter.
- **Key findings:** Total connectedness moderate/stable until early 2020 then spikes with COVID; pre-pandemic DJIA/EURO were the transmitters, but **JKSE (Indonesia) becomes the primary transmitter during COVID**; COVID impact exceeds GFC and the European debt crisis for ASEAN+3.
- **Why it matters for our algo:** Direct ASEAN-with-Indonesia evidence; shows transmitter identity is *not* fixed — Indonesia can lead in stress — reinforcing dynamic estimation and giving an Indonesia-specific A3 hook.
- **Method/Data:** DY (2012) generalized connectedness; ASEAN+3 daily equity indices around COVID.

---

## Implementation notes for the A3 module

- **Estimator of choice:** TVP-VAR connectedness (#6) for the live signal — no window to tune, smooth daily NET series, robust at the sample edge. Cross-check against rolling DY-2012 (#2) for stability.
- **Horizon split:** add the Baruník-Křehlík frequency layer (#7) — trade the receiver on the short-frequency band, gate risk on the long-frequency band.
- **Signal:** NET-pairwise directional connectedness (X→Y) > 0 and rising ⇒ X leads Y ⇒ trade Y. Transmitter ranking seeded from Mateus et al. (#15): SG/HK/KR (+ global push via US, #16) as transmitters; China, and stress-dependent JKSE (#17), as receivers.
- **Risk control:** total connectedness index (#1-#3) as a contagion regime gauge; asymmetric (bad-vol) connectedness (#8/#9) to weight the short-the-receiver leg.
- **Flow data path:** replicate SEACEN WP (#14) and Bathia et al. (#13) on an ASEAN non-resident daily portfolio-flow panel; use bilateral capital-flow intensity (Bostancı-Yilmaz #12) as a graph prior.
- **Caveat:** connectedness ≠ structural causality (Pesaran-Shin GFEVD, #4 — no identification). Treat NET-directional as predictive lead-lag evidence, not a causal claim; validate with out-of-sample lead-lag backtests.

## Tooling (open-source, referenced by the authors)
- `ConnectednessApproach` R package (Gabauer) — TVP-VAR + DY + BK in one: https://gabauerdavid.github.io/ConnectednessApproach/
- `frequencyConnectedness` R package (Baruník-Křehlík) and SAM/SAM2N MATLAB code (github.com/barunik).
