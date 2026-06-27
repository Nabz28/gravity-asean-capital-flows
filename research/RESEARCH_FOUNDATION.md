# Gravity-ASEAN — Research Foundation (the literature base for the algo)

> **Built:** 2026-06-27 by a 12-agent parallel harvest of the OA literature (arXiv, NBER, IMF, BIS, ECB, SSRN, RePEc, central banks).
> **Contents:** 167 papers across 12 clusters, each annotated (link · OA PDF · relevance · key findings · why-it-matters-for-our-algo · method/data).
> **76 PDFs (80 MB) downloaded** to `research/papers/` (the full canon + all OA working papers; see `papers/_INDEX.txt`). The remaining ~91 are either duplicate venue-versions or paywalled with **content already captured in the annotations** — the acquisition queue (free stragglers + ScienceDirect criticals) is in [PENDING_PDFS.md](PENDING_PDFS.md).
> Per-cluster bibliographies in `research/clusters/`. Download URLs in `research/urls/`. Download status in `research/download_log.tsv`.
> Pairs with the design docs: [ALPHA_ENGINE.md](../docs/ALPHA_ENGINE.md) · [ASEAN_FLOW_MASTERPLAN.md](../docs/ASEAN_FLOW_MASTERPLAN.md) · [FEASIBILITY_VERDICT.md](../docs/FEASIBILITY_VERDICT.md).

---

## 0. How to use this library

The algo rests on one chain of logic, and each link now has its academic backing:

> **Forecasting flow is impossible** (cluster 12 + verdict) → **but flow has persistent, gradual price impact** (cluster 03, 04) → **so detect flow and trade its price consequence** (cluster 01, 02, 05) → **isolate the cross-section and hedge the un-forecastable global beta** (cluster 11, 01) → **front-run the *scheduled* flows that are certain** (cluster 09) → **switch off in risk-off** (cluster 07, 06) → **and don't fool yourself in the backtest** (cluster 12).

Read in that order. The 24-paper canon (§2) is the minimum; the cluster files are the depth.

---

## 1. The 12 clusters

| # | Cluster | What it grounds | Top paper |
|---|---|---|---|
| 01 | [Push/pull determinants](clusters/cluster_01_push_pull.md) | the driver taxonomy + push-vs-pull split | Koepke 2019 survey |
| 02 | [Nowcasting & HF flow data](clusters/cluster_02_nowcasting.md) | building the flow detector itself | Koepke-Paetzold 2020 (IMF) |
| 03 | [Order flow & price impact](clusters/cluster_03_order_flow.md) | **why detection makes money** (A1) | Evans-Lyons 2002 |
| 04 | [Foreign flows & returns EM/Asia](clusters/cluster_04_foreign_flows_returns.md) | foreign-flow persistence + predictability | Richards 2005 |
| 05 | [ETF & fund flows](clusters/cluster_05_etf_fund_flows.md) | **the daily ETF create/redeem proxy** | Converse-Levy Yeyati-Williams 2023 |
| 06 | [Diebold-Yilmaz connectedness](clusters/cluster_06_connectedness.md) | lead-lag/spillover (A3) + contagion risk | Diebold-Yilmaz 2012 |
| 07 | [Carry, UIP, crash risk](clusters/cluster_07_carry_uip.md) | carry-with-switch (A5); explains −0.72 | Brunnermeier-Nagel-Pedersen 2009 |
| 08 | [ML for flows + early-warning](clusters/cluster_08_ml_ews.md) | the model engine + surge/stop classifier | Gu-Kelly-Xiu 2020; ML-flow-episodes 2025 |
| 09 | [Index inclusion/rebalancing](clusters/cluster_09_index_rebal.md) | **mechanical-flow front-running** (A4) | Greenwood-Sammon 2025; Pandolfi-Williams 2019 |
| 10 | [ASEAN & Indonesia-specific](clusters/cluster_10_asean_idn.md) | the home-market driver sets + structure | Soedarmono et al (BI WP 03/2022) |
| 11 | [Cross-sectional allocation](clusters/cluster_11_xs_allocation.md) | the market-neutral L/S book (A2) | Asness-Moskowitz-Pedersen 2013 |
| 12 | [Backtest rigor](clusters/cluster_12_backtest_rigor.md) | the honesty firewall | Meese-Rogoff 1983; Bailey-LdP Deflated Sharpe |

---

## 2. The canon — 24 must-reads (read these first)

**The money mechanism (flow → price impact):**
1. **Evans & Lyons (2002), Order Flow and Exchange Rate Dynamics** — order flow explains >60% of daily FX moves. The seed of A1.
2. **Lou (2012), A Flow-Based Explanation for Return Predictability** — persistent institutional flow → same-direction drift then reversal. Sets the holding period.
3. **Gabaix & Koijen (2021), Inelastic Markets Hypothesis** — $1 of flow → ~$5 of price impact. Why a known inflow is a tradable price move.
4. **Richards (2005), Big Fish in Small Ponds** — foreign flow in Indonesia/Thailand/Philippines/Korea/Taiwan is persistent with outsized impact. The most ASEAN-on-point.
5. **Froot, O'Connell & Seasholes (2001), Portfolio Flows of International Investors** — foreign inflows forecast EM returns and persist long enough to trade.
6. **Jotikasthira, Lundblad & Ramadorai (2012), Asset Fire Sales… in EM** — fundamentals-orthogonal, ex-ante-predictable flow price pressure. The cleanest mechanism to monetize.

**Detecting the flow (data + nowcast):**
7. **Koepke & Paetzold (2020/2024), Capital Flow Data** — the data-engineering bible; EPFR cuts nowcast error 80–90% vs AR. Coincident, not predictive.
8. **Converse, Levy-Yeyati & Williams (2023), How ETFs Amplify the GFC in EM** — single-country EM ETF flows ~2.5× more cycle-sensitive than mutual funds and amplify local returns. Validates the EIDO/EWM/THD/EPHE/VNM/EWS proxy.
9. **Filippou, Gozluklu & Rozental (2024)** — country-ETF order imbalance *predicts* the underlying MSCI country return. Our exact universe.
10. **Brown, Davies & Ringgenberg (2021), ETF Flows & Return Predictability** — creation/redemption isolates non-fundamental demand. The feature-construction template.

**Push/pull & the global cycle (the regime gate):**
11. **Koepke (2019), What Drives Capital Flows to EM — A Survey** — the driver taxonomy; defines the whole feature set.
12. **Forbes & Warnock (2012), Capital Flow Waves** — Surge/Stop/Flight/Retrenchment; global risk is the only consistent driver. Maps to the regime classifier.
13. **Rey (2015), Dilemma not Trilemma** — the VIX-driven Global Financial Cycle. The theoretical basis for the A5 risk switch.
14. **Cerutti, Claessens & Puy (2019), Push Factors… Knowing Your Lender** — push-sensitivity depends on the investor base, not fundamentals. Tells us which ASEAN markets react hardest.

**Cross-section & carry (A2, A5):**
15. **Asness, Moskowitz & Pedersen (2013), Value and Momentum Everywhere** — the canonical cross-sectional-across-countries case + why to combine negatively-correlated signals.
16. **Zaremba (2019), Cross-Section of Country Equity Returns** — the menu of which characteristics predict country returns. The A2 design spec.
17. **Brunnermeier, Nagel & Pedersen (2009), Carry Trades and Currency Crashes** — the mechanism behind our −0.72; carry is negatively skewed, crashes on VIX/funding shocks.
18. **Kalemli-Özcan & Varela (2021), Five Facts about the UIP Premium** — in EM the UIP premium rises with VIX and falls with inflows. The exact observables for the A5 switch.

**Spillover network (A3):**
19. **Diebold & Yilmaz (2012), Better to Give than to Receive** — directional TO/FROM/NET connectedness. The transmitter-vs-receiver signal.
20. **Antonakakis, Chatziantoniou & Gabauer (2020), TVP-VAR connectedness** — the estimator to actually implement (no window tuning).

**Mechanical flows (A4):**
21. **Pandolfi & Williams (2019), Capital Flows & Sovereign Debt: Index Rebalancings** — builds the informationless flow instrument for GBI-EM. The bond-side A4 template.
22. **Greenwood & Sammon (2025), The Disappearing Index Effect** — the risk warning: the index trade self-destructs once crowded. Why Vietnam (under-arbitraged frontier→EM) still works.

**The honesty firewall:**
23. **Meese & Rogoff (1983)** — the random-walk wall; the FX benchmark we must beat OOS.
24. **Bailey & López de Prado (2014), Deflated Sharpe Ratio / Pseudo-Mathematics** — log the number of trials; report deflated, not raw, Sharpe.

---

## 3. Literature → algo mapping (every design choice has a citation)

| Algo element | Justified by |
|---|---|
| **A1 flow momentum** (detect → ride price impact) | Evans-Lyons 02 · Lou 12 · Gabaix-Koijen 21 · Richards 05 · Froot-O'Connell-Seasholes 01 · Froot-Ramadorai 08 |
| **A2 cross-sectional L/S** | Asness-Moskowitz-Pedersen 13 · Zaremba 19 · Blitz-Van Vliet 08 · Koijen et al "Carry" · Cerutti-Claessens-Puy 19 (pull governs the cross-section) |
| **A3 lead-lag / spillover** | DY 09/12/14 · Antonakakis-Chatziantoniou-Gabauer 20 · Baruník-Křehlík 18 · SEACEN flow-connectedness · Mateus et al 24 (SGP=net transmitter) |
| **A4 mechanical-flow front-running** | Pandolfi-Williams 19 · Raddatz-Schmukler-Williams 17 · Greenwood-Sammon 25 · Petajisto 11 · Gabaix-Koijen 21 · Pegoraro-Sammon-Shim |
| **A5 carry + risk switch** | Brunnermeier-Nagel-Pedersen 09 · Kalemli-Özcan-Varela 21 · Menkhoff et al 12 · Lustig-Roussanov-Verdelhan 11 · Daniel-Hodrick-Lu 17 |
| **L1 flow sensor** (DV = measured flow) | Koepke-Paetzold 20 · Converse-LY-Williams 23 · Brown-Davies-Ringgenberg 21 · Gyntelberg et al (BIS, Asian net-buy) · Ebeke-Lu 14 (bond holdings→yields) |
| **L2 regime detector** | Rey 15 · Forbes-Warnock 12/21 · Miranda-Agrippino-Rey 20 · Gelos et al Flows-at-Risk · Hamilton 89 (regime-switching) |
| **L3 signal engine / ML** | Gu-Kelly-Xiu 20 · ML-flow-episodes 25 · Kraevskiy et al 24 · Salas-Alaminos 20 · Bluwstein et al 23 (+public code) |
| **L4 portfolio construction** | Asness-Moskowitz-Pedersen 13 · Zaremba combine-strategies · Blitz-Van Vliet 08 · Ilmanen |
| **L5 validation** | Meese-Rogoff 83 · Bailey-LdP Deflated Sharpe · Harvey-Liu-Zhu 16 · Clark-West 07 · Goyal-Welch 08 · Novy-Marx-Velikov 16 (costs) · NBER w32900 (EM net-of-cost) |
| **ASEAN/IDN specifics** | Soedarmono et al BI 22 · Ebeke-Lu 14 · Sulistiono-Ishida 19 · BSP WP 2016-02 · Vo (Vietnam room) · Mercado-Park 11 (Asia regional factor) |

---

## 4. The intellectual spine — 8 load-bearing findings the strategy rests on

1. **Order flow moves prices, persistently and gradually** (Evans-Lyons; Gabaix-Koijen ~5× multiplier) → detection is tradable.
2. **Foreign flows in Asian EMs are persistent and have outsized price impact** (Richards; Froot-O'Connell-Seasholes) → ASEAN is the right venue.
3. **Some flows are fundamentals-orthogonal and ex-ante predictable** (Jotikasthira et al fire-sales; Pandolfi-Williams index rebalancings) → cleanest, least-crowded alpha.
4. **Single-country EM ETF create/redeem is a real, amplifying, daily flow proxy** (Converse-LY-Williams; Filippou et al predicts the index) → our free data unlock is legitimate.
5. **The global cycle (VIX/US rates/DXY) governs *when*; fundamentals govern *who*** (Rey; Forbes-Warnock; Cerutti-Claessens-Puy) → regime-gate the timing, cross-section the allocation.
6. **Carry is compensation for crash risk that detonates in risk-off** (Brunnermeier-Nagel-Pedersen; Kalemli-Özcan-Varela) → A5 must be a switch, not static carry. Confirms our −0.72.
7. **Connectedness is directional and time-varying; SGP/HK/KOR transmit** (Diebold-Yilmaz; Mateus et al) → A3 lead-lag + contagion control are real.
8. **The index effect decays as it gets crowded** (Greenwood-Sammon) → A4 only pays in under-arbitraged corners (Vietnam upgrade, GBI-EM EM names), and must be sized for that.

---

## 5. ScienceDirect / paywall acquisition queue (pull via the UI remote-lib proxy)

These have **no clean OA copy** and are high-value; everything else in the library has a free working-paper substitute already downloaded. Priority order:

| Pri | Paper | Venue | Why worth the proxy |
|---|---|---|---|
| 1 | **Net purchase by foreign investors & IDX returns (2024)** | Economic Modelling | Indonesia equity foreign-net-buy → return, our exact home-market signal |
| 2 | **Ülkü & Weber (2014), foreign-flow↔return** | Review of Finance | the identification of flow↔return simultaneity — critical to an unbiased detector |
| 3 | **Broman (2020), The price of international equity ETFs** | J. Empirical Finance | most on-point premium/discount for US-listed country ETFs (our universe) |
| 4 | **Sentiment, foreign equity flows & returns: Thailand SET (2017)** | Res. in Int'l Bus. & Finance | Thailand foreign-flow→return + VIX push |
| 5 | **Vo (2015/2017), Vietnam foreign ownership & informativeness/volatility** | RIBAF / JMFM | the only dedicated Vietnam foreign-room microstructure |
| 6 | **Hasbrouck (1991), Measuring the information content of stock trades** | J. Finance | the canonical price-impact VAR estimator |
| 7 | **Bathia, Demirer, Ferrer & Raheem (2023), capital-flow connectedness** | J. Int'l Money & Finance | the most A3-relevant capital-flow connectedness paper |
| 8 | **Sulistiono & Ishida (2019), Indonesia CDS/yield/flow lead-lag** | Singapore Econ. Review | lead-lag among foreign holdings/yield/CDS/rupiah with regime switch |

(Meese-Rogoff 1983 and Fama 1984 are paywalled-classic but widely mirrored; cite from RePEc if a PDF isn't needed.)

---

## 6. Notable honesty flags from the harvest (carried from the agents)

- Several **IMF / SSRN / ADB / ThaiJo** links return HTTP 403 to automated fetchers (user-agent blocking) but open in a browser — flagged in the url files; the downloader retries with a browser UA.
- A few **author/venue attributions** were corrected by the agents (e.g., Griffin-Nardari-Stulz is Rev. Econ. Stat. not RFS; Pandolfi-Williams is JFE not JIE) — corrections live in the cluster files.
- **Bhattacharya-O'Hara** and **Jiang-Vayanos-Zheng** are working papers, not journal articles — cited as such.
- VinaCapital Vietnam-upgrade magnitudes are an **institutional note**, not peer-reviewed — corroborate $-figures against FTSE Russell primary statements before trading A4.
