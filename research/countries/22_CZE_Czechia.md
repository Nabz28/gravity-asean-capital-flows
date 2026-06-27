# Czechia (CZE) — Gravity Country Dossier

> Scope: Czech Republic only. Capital-flow microstructure + best country-specific empirical literature for a cross-border-flow detection/trading algo (instruments: CZK FX, Czech equities, Czech govvies). Global/methodology canon (push-pull, Diebold-Yilmaz, carry theory, ETF/order-flow theory) lives elsewhere — not repeated here.
> Last harvested: 2026-06-27.

---

## 1. Market structure (foreigner view)

**The one-line takeaway:** Czechia is the *cleanest convertible EM-adjacent market in CEE* — a fully open capital account, free-floating CZK, no foreign-ownership limits, no NDF need (deep deliverable onshore + offshore CZK), and a govt-bond market where non-residents already hold ~30–40% of stock. It is "developed-market plumbing on an emerging-market beta." This makes it a near-ideal laboratory for flow detection: the frictions are low, so price moves track flow with little distortion.

### FX — convertibility & regime
- **Currency:** Czech koruna (CZK / Kč). **Fully convertible**, open capital account, **no capital controls**.
- **Regime:** Free float since the **May 1997 currency crisis** ended the prior peg; inflation-targeting since 1998 under the **Czech National Bank (CNB / Česká národní banka)**.
- **NDF?** Not needed — CZK is **deliverable onshore and offshore**; deep EUR/CZK spot, FX swap and forward markets (Reuters/EBS matching, London/Frankfurt liquidity). Foreign hedging is done in real deliverable forwards, not NDFs.
- **Single most important regime episode = the 2013–2017 FX floor.** On **7 Nov 2013** the CNB adopted a one-sided exchange-rate commitment (**floor at EUR/CZK ≈ 27**, koruna not allowed to appreciate through it), held with unlimited intervention. Interventions intensified from **mid-2015** (ECB QE pushed CZK to the floor) and totalled **~EUR 75bn** by exit. The commitment was discontinued **6 April 2017**. In Q1-2017 the run-up to exit drew an estimated **EUR 50–60bn of "hot money"** convergence/appreciation bets via spot and FX-forward markets — a textbook speculative inflow event and the single richest natural experiment in this dossier. This is the canonical CZK event-study window for any flow-detection model.
- **Day-to-day FX drivers (consensus):** CNB–ECB–Fed policy-rate differential; euro-area (esp. German) cycle given trade dependence; global risk sentiment (VIX); commodity/energy import prices.

### Equity — limits, index, cap
- **Foreign-ownership limits:** **None.** No restrictions on foreign equity ownership; full repatriation.
- **Exchange:** **Prague Stock Exchange (PSE / Burza cenných papírů Praha, BCPP)** — ~99.5% owned by **Wiener Börse AG** (part of the CEESEG / Vienna group). Markets: Prime (blue chips), Standard, Free (MTF), Start.
- **Main index:** **PX Index** (free-float cap-weighted, real-time; formerly PX 50 / PX-D). Very concentrated — a handful of blue chips (ČEZ, Komerční banka, Erste Group Bank dual-listing, Moneta Money Bank, VIG, Philip Morris ČR, Kofola, Colt CZ).
- **Approx market cap / liquidity:** total market cap reported ~**CZK 25.3tn (2025, all listed)** but the *investable/free-float* PX universe is small — roughly **€30–35bn** free float; PX average daily turnover only **~€20–25m**. Liquidity is thin and concentrated, so foreign flow has outsized price impact in a few names (a feature, not a bug, for detection — but a constraint on capacity).
- **Index membership:** classified **Emerging** by MSCI (MSCI Czech Republic Index, ~85% free-float coverage) and FTSE; **Secondary Emerging** in FTSE equity classification. Eurex lists MSCI Czech Republic Index futures (FMCZ).

### Government bonds — foreign access & index membership
- **Access:** Fully open; non-residents trade Czech government bonds (CZGBs) freely, settle via the standard CSD; CNB runs the primary-dealer/treasury-securities framework, the **Ministry of Finance (MoF)** is the debt manager.
- **Foreign-holding share:** **~30–40% of CZGB stock.** End-2023 crossed **CZK 1.05tn (~35.4% of issued bonds)** for the first time — though MoF flagged the sharp jump as partly a *methodological reclassification* (legal vs economic ownership of bonds held between Czech banks and foreign parents), so treat the exact level with care; the underlying trend is a high and rising non-resident share.
- **Index membership:** CZGBs are **NOT in FTSE WGBI** and **NOT in JPM GBI-EM Global Diversified** in the way larger EMs are — Czechia sits awkwardly between developed and EM bond benchmarks (high rating, but small/illiquid relative to WGBI thresholds; historically excluded from GBI-EM-GD by the index rules / its own market access being "too developed"). Net: Czech govvie foreign demand is **driven by active rates/relative-value money and bank treasuries, not passive index trackers** — important, because it means flows are discretionary and rate-differential-sensitive rather than mechanical index rebalances.

---

## 2. Foreign-flow data sources

| What | Publisher | Where / notes |
|---|---|---|
| **Govt-bond holdings by type of holder (incl. non-residents)** — the single best hard flow series | **Ministry of Finance CR (MoF)** | "Treasury Securities by Type of Holder", monthly. `mf.gov.cz/en/fiscal-policy/state-debt/debt-statistic/by-type-of-holder/`. This is the cleanest measured-foreign-flow proxy for Czechia. |
| **Treasury securities / primary-dealer / secondary-market stats** | **Czech National Bank (CNB)** | `cnb.cz/en/financial-markets/treasury-securities-market/` |
| **Balance of payments — portfolio investment (assets/liabilities), FDI** | **CNB (BoP statistics)** | `cnb.cz` statistics → balance of payments; quarterly + monthly. The official registered portfolio-flow source. |
| **FX reserves & intervention footprint** | **CNB** | Reserves ballooned during the 2013–17 floor; reserve changes are a usable intervention/flow proxy. |
| **PSE trading / turnover (no official daily foreign net-buy series)** | **Prague Stock Exchange** | `pse.cz/en/` — PSE does **not** publish a clean daily foreign-investor net-buy series like Korea/Taiwan/India do. This is a real data gap; foreign equity flow must be inferred from BoP portfolio data, custodian data, or ETF creations. |
| **Market-cap / volume time series** | **CEIC** (republishing PSE) | `ceicdata.com/en/czech-republic/...` |
| **US-listed single-country ETF** | — | **None active.** The old **iShares MSCI Czech Republic Capped (CZH)** was delisted years ago. No live US-listed pure-Czech ETF. |
| **EU-listed single-country ETF (the usable proxy)** | **Expat Asset Management** | **Expat Czech PX UCITS ETF — ticker CZX** (Xetra/Frankfurt, EUR; ISIN BGCZPX003174). Explicitly built as a "conduit for capital flows between international markets and the Czech capital market." Creations/redemptions are a partial foreign-equity-flow proxy. TER ~1.38%. |

**Practical flow-detection stack for CZE:** (1) MoF non-resident bond-holding series = primary hard signal; (2) CNB BoP portfolio-investment liabilities = registered flow; (3) CNB FX-reserve / intervention data = official-flow overlay; (4) EUR/CZK spot + FX-forward points + Expat CZX ETF flow = high-frequency market-side proxies. There is **no Korea-style daily exchange foreign net-buy print**, so equity-side detection leans on BoP + ETF + custodian data.

---

## 3. Country-specific drivers

What empirically moves Czech flows / CZK / yields / equities (country-specific, beyond global push-pull):

1. **CNB–ECB–Fed policy-rate differential.** Czechia ran one of the highest policy rates in the EU post-2022 (CNB hiked early and hard), making CZK a *regional carry/relative-value receiver*. Rate-diff is the dominant CZK and CZGB-foreign-demand driver. Mean-reversion risk: when CNB cuts toward the ECB, the carry edge compresses and flows reverse.
2. **Euro-area / German real economy.** Czechia is a hyper-open economy trading disproportionately with Germany (autos, manufacturing supply chain). German IP/PMI and euro-area cycle transmit fast into CZK and equities. Effectively a **levered Germany/euro proxy**, so euro-area shocks are a first-order driver, not a tail risk.
3. **ECB & Fed monetary-policy spillovers.** Empirically (Hájek–Horváth), ECB conventional shocks move CZK/EUR via *short-term speculative capital* in the first months and move CZGB yields; SMP/QE announcements appreciate CZK and lower Czech yields. Czech monetary autonomy is partial — a key constraint to model.
4. **The 2013–17 FX-floor regime & 2017 exit.** A structural break: floor period = artificially suppressed CZK + reserve build + convergence-bet inflows; exit = repricing and position unwind. Any CZK time-series model must dummy this window.
5. **Productivity / convergence (BEER fundamentals).** Long-run CZK appreciation trend driven by Czech-vs-euro-area labour-productivity differential, terms of trade, and net FDI; the trend flattened after ~2009 as domestic productivity growth slowed. Sets the "equilibrium gravity" the flow trades around.
6. **Global risk aversion (VIX) & EM-CEE risk-on/off.** CZK weakens on VIX spikes; co-moves with PLN/HUF as the CE3 bloc — contagion/co-movement within Visegrad is strong, so idiosyncratic Czech signal must be separated from the CE3 common factor.
7. **Non-resident bond demand & bank-treasury behaviour.** Because CZGBs are *not* heavily index-tracked, foreign bond flow is discretionary RV/bank money — sensitive to rate-diff, hedging cost (cross-currency basis), and fiscal/supply news (MoF funding strategy, deficit path).
8. **Equity concentration risk.** PX is dominated by financials (KB, Erste, Moneta, VIG) and ČEZ (utility, state-controlled, energy/regulatory sensitive). Foreign equity flow is really a bet on European banks' rates margin + Czech energy policy, not a broad-economy bet.

---

## 4. Key papers

> Empirical, Czechia-specific, capital-flow / foreign-investor / microstructure relevant. Relevance scored for a flow-detection-and-trade algo.

1. **Is foreign exchange intervention effective? Some micro-analytical evidence from the Czech Republic** — Antonio Scalia, 2008. *Journal of International Money and Finance* 27(4): 529–546. Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560608000387 · WP/OA copy (Banca d'Italia Temi 579 / Georgetown mirror): https://faculty.georgetown.edu/evansm1/New%20Micro/Scalia%20intervention.pdf · **Relevance 5/5.** Findings: (a) Evans–Lyons-style two-equation rate/order-flow model on hourly CZK/EUR, H2-2002; (b) **order flow moves the rate ~7.6 bp per €10m, ~80% persistent intraday**; (c) news of CNB intervention *raises* the price impact of order flow by ~3.9 bp/€10m. **Why it matters:** the single best microstructure proof that *order flow is the proximate driver of CZK* — exactly the causal link a flow-detection algo monetises, with a measured price-impact coefficient.

2. **International spillovers of (un)conventional monetary policy: The effect of the ECB and the US Fed on non-euro EU countries** — Jan Hájek & Roman Horváth, 2018. *Emerging Markets Review* (Elsevier). Link: https://www.sciencedirect.com/science/article/abs/pii/S0939362518300566 · **Relevance 5/5.** Findings: (a) ECB conventional shocks > unconventional in real-economy impact; (b) **CZK/EUR driven by short-term speculative capital spillover in the first months after an ECB shock**; (c) ECB SMP/QE announcements appreciate CZK and cut Czech yields. **Why it matters:** quantifies the external monetary trigger that *sets off* the speculative CZK flows we want to front-run; directly maps ECB/Fed events to CZK + yield responses.

3. **Foreign Exchange Interventions Under Inflation Targeting: The Czech Experience** — Adam Geršl & Tomáš Holub, 2006. *Contemporary Economic Policy* 24(4): 475–491. Link: https://onlinelibrary.wiley.com/doi/10.1093/cep/byj028 (PAYWALLED) · CNB WP 7/2003 OA: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_2003_07.pdf · **Relevance 4/5.** Findings: (a) catalogues CNB interventions 1997–2002 and their (limited, short-lived) effectiveness; (b) intervention works mainly through signalling/coordination not portfolio-balance; (c) sterilised intervention had modest, decaying impact. **Why it matters:** the institutional baseline on how CNB official flow interacts with private flow — needed to separate central-bank from foreign-private order flow.

4. **A look back at the discontinued exchange rate commitment** / **From float to currency floor and back to float: the CNB's temporary exchange rate commitment** — Czech National Bank (Inflation Report box) & CNB authors in BIS Papers No. 113 (2020). Links: https://www.cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/A-look-back-at-the-discontinued-exchange-rate-commitment · https://www.bis.org/publ/bppdf/bispap113_g.pdf (OA PDF) · **Relevance 5/5.** Findings: (a) full anatomy of the 2013–17 floor: ~€75bn intervention, reserve doubling; (b) **Q1-2017 convergence-bet inflows of ~€50–60bn ahead of exit**; (c) orderly post-exit unwind of financial-investor koruna positions. **Why it matters:** the definitive primary account of Czechia's biggest speculative-flow event — the event window to calibrate/backtest a flow detector on.

5. **The Czech Government Yield Curve Decomposition at the Lower Bound** — Adam Kučera, Michal Dvořák, Zlatuše Komárková, 2019. *Czech Journal of Economics and Finance (Finance a úvěr)* 69(1): 2–36. OA PDF: https://journal.fsv.cuni.cz/storage/1427_02_36_kucera_final_issue_1_2019_.pdf · (prior CNB WP 12/2017: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_2017_12.pdf) · **Relevance 4/5.** Findings: (a) decomposes CZGB yields into expectations + term premium + risk components via affine/VAR model; (b) isolates how global/foreign factors compress the term premium; (c) lower-bound period distorts the curve. **Why it matters:** gives the term-premium component of Czech yields — the channel foreign bond demand actually moves, so the algo can target *premium* rather than noisy headline yield.

6. **Equilibrium Exchange Rate in the Czech Republic: How Good is the Czech BEER?** — Ian Babetskii (Jan Babecký) & Balázs Égert, 2005. CNB Working Paper / SSRN. SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=770405 · CNB WP 5/2005 OA: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_2005_05.pdf · **Relevance 4/5.** Findings: (a) BEER determinants = productivity differential, real rate differential, terms of trade, net FDI; (b) CZK ~7% undervalued on average 1994–2004; (c) long-run appreciation = Balassa–Samuelson convergence. **Why it matters:** defines the fundamental "gravity center" CZK trades around — the mean-reversion anchor the flow signal perturbs.

7. **The Behavioural Equilibrium Exchange Rate of the Czech Koruna** — (Égert / Babecký line of work), 2007. *Transition Studies Review* 14(2). Link: https://link.springer.com/article/10.1007/s11300-007-0136-1 (PAYWALLED) · OA preprint: https://www.researchgate.net/publication/4825626 · **Relevance 3/5.** Findings: (a) BEER estimated with nonstationary methods; (b) CZK strengthens with productivity/terms-of-trade/capital formation, weakens with VIX; (c) confirms risk-aversion channel into CZK. **Why it matters:** explicitly identifies **VIX (global risk aversion) as a CZK driver** — a usable real-time risk-off feature.

8. **Macroeconomic Factors and the Balanced Value of the Czech Koruna/Euro Exchange Rate** — (Czech Journal of Economics and Finance / Finance a úvěr) 56(7-8): 318–343, 2006. RePEc: https://ideas.repec.org/a/fau/fauart/v56y2006i7-8p318-343.html · **Relevance 3/5.** Findings: equilibrium CZK/EUR tied to fundamentals incl. net foreign assets, govt consumption, openness; significant long-run appreciation trend. **Why it matters:** corroborates the fundamentals set; useful as a second equilibrium estimate for robustness.

9. **Did the Exchange Rate Floor Prevent Deflation in the Czech Republic?** — IMF Working Paper 2017/206 (and related IMF Article-IV staff analysis). Link: https://www.elibrary.imf.org/view/journals/001/2017/206/article-A001-en.xml · OA PDF via IMF: https://www.imf.org/en/Publications/WP/Issues/2017/09/19/ · **Relevance 3/5.** Findings: (a) floor was effective at the lower bound; (b) documents reserve accumulation and capital-inflow pressure during the commitment; (c) exit-timing dynamics. **Why it matters:** third-party (IMF) quantification of the floor-era flow pressure and reserve build — corroborates the CNB account for the event study.

10. **Longer-term Yield Decomposition: An Analysis of the Czech Government Yield Curve** — Adam Kučera, Michal Dvořák, Zlatuše Komárková, CNB Working Paper 12/2017. RePEc: https://ideas.repec.org/p/cnb/wpaper/2017-12.html · OA PDF: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_2017_12.pdf · **Relevance 4/5.** Findings: (a) VAR-based decomposition of CZGB yields into macro/financial shock responses; (b) quantifies foreign/global vs domestic contributions to yield moves; (c) basis for the 2019 journal version (#5). **Why it matters:** the working-paper methodology to attribute Czech yield moves to foreign-demand vs domestic shocks — the attribution engine a bond-flow detector needs.

11. **Testing the Effectiveness of the Czech National Bank's Foreign-Exchange Interventions** — *Czech Journal of Economics and Finance (Finance a úvěr)* 56(9-10): 398–415, 2006. OA PDF: https://journal.fsv.cuni.cz/storage/1066_s_398_415.pdf · **Relevance 3/5.** Findings: (a) event-study/time-series test of CNB intervention episodes; (b) interventions had detectable but short-lived exchange-rate effects; (c) effectiveness conditional on market conditions. **Why it matters:** complements Scalia (#1) — confirms that observable official order flow temporarily bends CZK, validating the flow→price link at lower frequency.

12. **The Exchange Rate as an Instrument at Zero Interest Rates: The Case of the Czech Republic** — Lubomír Lízal & Jiří Schwarz, CNB Research Policy Note 2014/03. RePEc: https://ideas.repec.org/p/cnb/rpnrpn/2014-03.html · OA PDF: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_rpn/rpn_3_2014.pdf · **Relevance 3/5.** Findings: (a) rationale + early assessment of the FX floor as a ZLB tool; (b) transmission via import prices and inflation expectations; (c) capital-flow and reserve implications. **Why it matters:** the policy logic behind the floor regime — needed to interpret why and when official flow dominated private flow 2013–17.

13. **Can we still benefit from international diversification? The case of the Czech and German stock markets** — (working paper, 2013). OA PDF: https://arxiv.org/pdf/1308.6120 · **Relevance 3/5.** Findings: (a) long-run cointegration between PX and DAX → limited diversification; (b) Czech equities increasingly driven by German/euro-area co-movement; (c) integration rising over time. **Why it matters:** confirms PX is a **levered euro-area/German equity proxy** — so foreign equity flow into Prague is partly a spillover of European flow, a cross-asset signal to exploit.

14. **Impact of the CNB's exchange rate commitment** — CNB authors, BIS Papers No. 89 (2016). OA PDF: https://www.bis.org/publ/bppdf/bispap89j.pdf · **Relevance 3/5.** Findings: (a) reserve growth and balance-sheet effects of the floor; (b) intervention frequency rose as speculators entered pre-exit; (c) financial-stability angle of large non-resident positioning. **Why it matters:** documents the *build-up of speculative foreign positioning* into the floor exit — the positioning data a detector would want to anticipate the unwind.

15. **(CE3 context) Co-movement & contagion of CZK/PLN/HUF and CEE equity integration with the euro area** — multiple CEE-integration studies (e.g., Égert–Kočenda strand on CE3 FX/equity co-movement). Representative OA: https://www.cnb.cz/en/economic-research/research-publications/ (CNB working-paper series, CE3 integration entries). · **Relevance 3/5.** Findings: (a) strong CZK–PLN–HUF common factor; (b) CE3 equity/FX move together on global risk; (c) idiosyncratic Czech signal is the residual after the CE3 factor. **Why it matters:** tells the algo to *demean against the CE3 common factor* before attributing a move to Czech-specific foreign flow — avoids false positives from regional risk-on/off.

---

## 5. ScienceDirect / paywalled queue

Items to pull via institutional / ScienceDirect / publisher access (abstract-only or paywalled at harvest; OA mirror noted where one exists):

- **Scalia (2008)**, *J. International Money & Finance* 27(4):529–546 — ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/S0261560608000387 — *(OA mirror exists: Georgetown/Banca d'Italia Temi 579 — already linked above; pull official version for final coefficients.)*
- **Hájek & Horváth (2018)**, *Emerging Markets Review* — ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/S0939362518300566 — paywalled; check RePEc/ResearchGate for WP version.
- **Geršl & Holub (2006)**, *Contemporary Economic Policy* 24(4) — Wiley: https://onlinelibrary.wiley.com/doi/10.1093/cep/byj028 — paywalled *(CNB WP 7/2003 OA linked above)*.
- **The Behavioural Equilibrium Exchange Rate of the Czech Koruna (2007)**, *Transition Studies Review* 14(2) — Springer: https://link.springer.com/article/10.1007/s11300-007-0136-1 — paywalled *(RG preprint linked above)*.
- **ECB Spillovers and domestic monetary policy effectiveness in small open economies** — ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/S0014292119301989 — paywalled (European Economic Review); CE3/Czech-relevant, verify Czech coverage before citing.

**Notes / honesty flags:**
- WGBI / GBI-EM-GD membership for CZGBs stated as *excluded* based on index-rule reasoning and absence from 2024–25 FTSE classification announcements; **verify against the live FTSE Fixed Income Country Classification and JPM index guides** before trading on it.
- The end-2023 "35.4% foreign holding" figure includes a MoF-flagged methodological reclassification — use the trend, not the precise level.
- No live US-listed single-country Czech ETF (iShares CZH delisted); EU-listed Expat **CZX** is the only single-country proxy.
- Some CNB working-paper PDF URLs follow the pattern `cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_YYYY_NN.pdf` — exact filenames should be confirmed on the CNB working-paper series page if a direct fetch 404s.
