---
title: "What Drives Different Types of Capital Flows and Their Volatilities in Developing Asia?"
authors: "Rogelio Mercado & Cyn-Young Park (Asian Development Bank)"
year: 2011
venue: "ADB Working Paper Series on Regional Economic Integration No. 84 (July 2011)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [panel-data, Arellano-Bond-GMM, flow-type-decomposition, volatility-determinants, regional-dummies, panel-unit-root]
alpha: [A2, A4, L2, L5]
markets: [global, IDN, CHN, IND, KOR, MYS, PHL, THA, SGP, HKG]
relevance: 4
pdf: "research/papers/mercadoPark_2011_developingasia.pdf"
tags: [gravity/lit]
---

# Mercado & Park 2011 — Drivers of Flow Types & Volatilities in Developing Asia
> **One-line:** For developing Asia, **PULL factors dominate** both the size and volatility of capital flows — per-capita income growth, trade openness, and rising stock-market cap drive inflows, while a higher stock-market cap and institutional quality *reduce* volatility — and crucially there is **no significant "Asia" regional factor** (unlike Europe and Latin America, which do load a regional common factor).

## Citation
Mercado, R. & Park, C.-Y. (2011). "What Drives Different Types of Capital Flows and Their Volatilities in Developing Asia?" ADB Working Paper Series on Regional Economic Integration No. 84. JEL F21, F32, F36.

## The question
Two refinements on the standard push-pull question: (1) do drivers differ across *flow types* — FDI vs portfolio vs "other investment" (mostly bank credit)? and (2) what drives the *volatility* of each flow type, not just its size? And does developing Asia differ from other EM regions — is there a distinct *regional* factor? The volatility focus and the flow-type decomposition are what make this paper useful beyond the generic push-pull canon, and the Asian country coverage maps directly onto Gravity's universe (IDN, CHN, IND, KOR, MYS, PHL, THA, SGP, HKG, etc.).

## Method & data
- **Panel:** annual data 1980-2009 (30 years), **50 EM economies** = 17 developing Asia + 13 emerging Europe + 10 emerging Latin America + 9 other. Source: IMF IFS.
- **Dependent variables (8):** size AND 5-year-rolling-SD volatility of each of total / FDI / portfolio / other-investment inflows, all scaled by nominal GDP.
- **Estimator: Arellano-Bond GMM** (dynamic panel) — uses lagged independent variables + domestic GDP growth as instruments, explicitly to address the flows↔fundamentals endogeneity that biases OLS/2SLS.
- **Regressors:** domestic — per-capita income growth (PGDP), inflation, trade openness, change in stock-market cap (STOCK, first-differenced for stationarity), financial openness (KAOPEN), interest-rate differential (domestic minus US); global/push — lagged global GDP-growth expectation (GGDP), global stock-price growth (GSP), global broad-money/liquidity growth (GBM); plus institutional-quality index, real-FX volatility (RFOREX), and regional dummies (ASIA, EUROPE, AMERICA).

## Key findings (with numbers)
- **Flow-type volatility ordering:** "other investment" (bank credit) is consistently the MOST volatile, then portfolio, then FDI (least volatile, most stable through crises). Equity flows more stable than debt flows. Developing Asia's overall flow volatility is *lower* than the full EM sample.
- **Pull dominates in developing Asia (and the full sample):** the significant size drivers are **per-capita income growth, trade openness, and change in stock-market cap** — all domestic pull factors. Institutional quality, financial openness, and FX volatility also matter for the full sample.
- **Stock-market cap growth is a double signal:** it *increases* the size of (other-investment + total) inflows AND *reduces* the volatility of all flow types except FDI. Interpreted as a market-liquidity signal — investors read rising cap as ability to enter/exit. Implies deepening equity markets stabilizes flows.
- **Trade openness raises volatility of ALL flow types** (significant across the board) — trade-reliant economies are more exposed to global investment-condition swings; the effect on FDI size is *larger* for developing Asia (export-sector orientation).
- **Institutional quality** raises inflow size (full sample, via other-investment) and lowers volatility; for developing Asia specifically it lowers FDI volatility but (oddly) reduces FDI *size*.
- **FX volatility** reduces inflow size (portfolio for full sample; FDI for Asia) and raises portfolio-flow volatility — exchange-rate flexibility helps damp volatile flows.
- **Push factors are surprisingly weak:** global GDP-growth expectation only significantly affects *FDI* size (full sample) and is *insignificant* for developing Asia. **Global liquidity growth (GBM)** significantly *reduces* FDI-flow volatility in Asia (contrary to prior literature that found it raises volatility) — interpreted as liquidity shifting investment to shorter-term vehicles, lowering FDI variability.
- **The "no Asia regional factor" result (key):** regional dummies are significant and positive for **emerging Europe** (FDI size + FDI/portfolio volatility) and **Latin America** (portfolio volatility), but the **developing-Asia regional factor is INSIGNIFICANT** for both size and volatility. Asia's flows are explained by country fundamentals, not a regional common shock.
- **Two clean nulls:** interest-rate differentials have **no significant effect** on size or volatility (no carry-trade support — converges with Koepke); domestic inflation and global stock-price growth also insignificant.

## Mechanism
Different flow types have different "stickiness": FDI is anchored in real plant/equipment and long-term fundamentals (stable); portfolio is liquid and financial (procyclical); bank/"other" flows are the most footloose (sudden-stop carriers). Pull factors dominate developing Asia because the region's post-1997 reforms made country fundamentals (growth, openness, market depth, institutions) the binding determinant of where capital settles. The absence of an Asia regional factor means contagion/co-movement is *not* automatic within Asia — countries are differentiated by fundamentals — whereas Europe and Latin America move more as regional blocs.

## -> Gravity application
This paper sharpens Gravity's **A2 cross-sectional ranking**, **A4 mechanical/structural flows**, **L2 regime/volatility modeling**, and the spillover-graph design — and it is directly on-universe for Gravity's Asian countries.
- **A2 cross-sectional scoring inputs (Asia book).** The robust size drivers — per-capita income growth, trade openness, stock-market-cap growth, institutional quality — are the natural fundamental factors for ranking Asian markets long/short in a market-neutral book. Rising stock-market-cap is especially attractive: it predicts *both* larger inflows *and* lower volatility, a clean risk-adjusted long signal.
- **Volatility is a separate modeling target (L2).** The paper's core methodological lesson: the drivers of flow *volatility* differ from drivers of flow *size*. Gravity's L2 should model expected flow *volatility* (regime risk) with its own factor set — trade-openness (↑vol), stock-market-cap (↓vol), institutional quality (↓vol), FX volatility (↑vol) — and size positions/risk-budgets accordingly, not assume size signals carry volatility information.
- **Flow-type weighting for L1.** Volatility ordering (other/bank > portfolio > FDI; debt > equity) tells Gravity which flow channels are the high-variance, high-signal ones to instrument: bank/"other" and portfolio-debt flows are where the tradeable sudden-stop dynamics live; FDI is near-noise for a flow-detection engine (third paper to say drop FDI).
- **Spillover graph (A3) must be empirically gated, NOT geographic.** The "no Asia regional factor" result is a strong warning: do *not* wire automatic intra-Asia contagion edges. Asian markets are fundamentals-differentiated; Europe/LatAm load regional commonality but Asia does not. Gravity's spillover/connectedness layer should learn edges from data, and may legitimately find Asia *less* internally connected than a naive geography prior assumes (converges with Fratzscher: external exposure ≠ heterogeneity driver).
- **A4 / structural-flow tilt.** Trade openness and export-sector orientation amplify both size and volatility of Asian flows — a structural tilt Gravity can use to scale expected flow-impact for export-heavy economies (e.g., Korea, Taiwan, ASEAN manufacturers).
- **Drop interest-rate-differential and global-equity signals.** The clean null on rate differentials (carry) and global stock-price growth reinforces dropping these from Asian portfolio-flow signals.
- **L5 — annual data is the ceiling, not the floor.** GMM-on-annual is too low-frequency for Gravity's trading horizon; use this paper for *structural cross-sectional priors and volatility factors*, then validate at the daily/weekly frequency Gravity actually trades.

## Limitations & caveats
- **Annual frequency (1980-2009):** far too coarse for trade timing — this is a structural/cross-sectional study, useless for high-frequency signal generation. Provides priors, not signals.
- **Size measured as gross-inflow/GDP, volatility as 5-yr rolling SD:** smooths over exactly the abrupt regime shifts Gravity cares about; volatility metric is backward-looking.
- **Some counter-intuitive / fragile coefficients:** institutional quality *reduces* FDI size in Asia; global liquidity *reduces* FDI volatility (opposite of prior lit) — the authors flag these as anomalous; don't over-trust.
- **No equity/bond price-impact, no returns:** purely a flow-determinants study; says nothing about the price consequence Gravity trades.
- **30-year span mixes regimes** (pre-liberalization 1980s, Asian crisis, GFC) — pooled coefficients average across structurally different eras.
- **Push factors weakly identified** (few significant) — partly because annual data washes out high-frequency risk-aversion dynamics where push factors actually bite (per Koepke's frequency argument).

## Verdict
**Supporting (strong).** Not a high-frequency signal source, but a valuable *structural-prior* paper precisely on Gravity's Asian universe. Its three durable contributions: (1) flow *volatility* needs its own factor model distinct from flow size (directly shapes L2 risk sizing); (2) the volatility ordering and "drop FDI" verdict (converges with Koepke 2019); and (3) the **no-Asia-regional-factor** finding, which disciplines Gravity's spillover graph against naive geographic contagion edges. Plus a third independent rejection of interest-rate-differential/carry signals for portfolio flows. Docked from higher because the annual frequency and some fragile coefficients limit its direct signal use.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
