---
title: "Assessing the CNH-CNY pricing differential: role of fundamentals, contagion and policy"
authors: "Michael Funke, Chang Shu, Xiaoqiang Cheng, Sercan Eraslan"
year: 2015
venue: "BIS Working Papers No 492"
type: literature-note
category: "Country Microstructure Index"
methods: [GARCH, extended-GARCH, time-series, event-study]
alpha: [A3, A5, L1, L2]
markets: [CHN, HKG]
relevance: 3
pdf: "research/papers/bis2015_cnh_cny_pricing_differential.pdf"
tags: [gravity/lit]
---

# Funke Shu Cheng Eraslan 2015 — CNH-CNY Pricing Differential

> **One-line:** The offshore-onshore renminbi gap is a *liquidity-and-segmentation* spread, not a fundamentals spread — relative CNH/CNY **bid-ask spread loads +0.074–0.078*** on the gap level, global risk (lnVIX) loads **+0.012–0.014*** on its volatility, and every renminbi-liberalisation measure that fed the offshore pool (trade settlement, outflows) cut gap volatility (coeffs −0.0004 to −0.003***), while hitting the conversion-quota ceiling moved the level ~30% in a day.

## Citation
Funke, M., Shu, C., Cheng, X. & Eraslan, S. (2015). "Assessing the CNH-CNY pricing differential: role of fundamentals, contagion and policy." *BIS Working Papers No 492*, February 2015. JEL F31, C22, C52.

## The question
Why do the offshore (CNH, Hong Kong free-float) and onshore (CNY, PBoC-managed-float) renminbi/USD spot rates persistently and sometimes violently diverge — e.g. the gap swung from 97 pips (24 Jan 2014) to ~400 pips (7 Feb 2014) back to 21 pips weeks later? The paper decomposes both the **level** and the **volatility** of the CNH-CNY gap into (i) macro fundamentals, (ii) market liquidity, (iii) global contagion/risk appetite, and (iv) China's capital-account-liberalisation policy steps, to see which actually drives the wedge between two prices of the same currency.

## Method & data
- **Data:** Daily close-of-business CNH and CNY spot rates, **24 Aug 2010 – 20 Sep 2013** (CNH quotes became regular in Aug 2010), weekends/holidays excluded. Sources: Bloomberg, CEIC, HKMA, PBoC. Dependent variable Dt = CNH-CNY differential (in renminbi-per-USD; positive = CNH weaker/cheaper).
- **Liquidity proxy:** ratio of CNH to CNY bid-ask spreads (SPREAD); higher = worse offshore liquidity. (Onshore spread ~17 pips vs offshore ~33 pips in 2013 Q4; offshore had narrowed from 30–300 pips in 2010.)
- **Fundamentals:** Bloomberg macro *surprises* (GDP, IP, PMI, inflation, export growth — deviations of outturns from forecasts, dodging the generated-regressor problem) and SHARE = ratio of Hong Kong to mainland dual-listed equity prices (Hang Seng dual-listed sub-index / Shanghai Composite).
- **Contagion:** VIX (risk appetite), 10-yr UST yield and US 5-yr swap (global liquidity).
- **Policy dummies (Table 2):** trading-band width (TB, ±0.5%→1%), conversion-quota depletion episodes (QUOTA1 Oct-2010, QUOTA2 Sep-2011), inward RMB-flow liberalisation (IF, 5 steps), outward RMB-flow (OF, 3 steps), cross-border trade settlement (TS, monthly growth), HKMA offshore liquidity facility (OL, from Jun 2012).
- **Econometrics:** benchmark **GARCH(1,1)**, then **extended GARCH(1,1)** with exogenous regressors added to *both* the conditional-mean equation (Eq. 4) and the conditional-variance equation (Eq. 5). BFGS estimation with simplex-seeded starting values to dodge the multimodal-likelihood trap that dummy-augmented GARCH suffers (Doornik & Ooms 2008).

## Key findings (with numbers)
- **Benchmark GARCH(1,1):** very persistent volatility — α₁=0.248, β₁=0.737 → **half-life of a volatility shock = 45.9 days** (ln0.5 / ln(0.248+0.737)). AR(1) on the level ≈0.918***.
- **Liquidity dominates the level.** In the extended mean equation, **SPREAD coefficient = +0.074 to +0.078*** across all seven specs — worse offshore liquidity → CNH trades at a discount to CNY, exactly as Amihud-Mendelson illiquidity-discount theory predicts.
- **Relative equity prices matter:** SHARE coefficient = **−0.172 to −0.227***; richer HK dual-listed shares vs mainland → CNH appreciates relative to CNY.
- **Macro surprises mostly don't bite:** of GDP/IP/PMI/inflation/exports surprises, **only GDP-surprise is significant (+0.251 to +0.264**, p≈0.03–0.04)**; the rest insignificant/fragile — SHARE seems to absorb most macro information.
- **Global risk drives volatility, not level:** **lnVIX = +0.011 to +0.017*** in the variance equation in every spec; a rise in global risk aversion widens the *volatility* of the gap (CNH being more globally connected) but does **not** significantly move its size. 10-yr UST and US swap rates were insignificant everywhere and dropped for parsimony.
- **Conversion-quota ceiling is a big level shock:** **QUOTA1 = −0.284 to −0.310*** — ceteris paribus the CNY was priced ~30% more expensively than CNH during the Oct-2010 quota-depletion episode. QUOTA2 (late 2011) only significant in a *5-day-lead* spec (strains built ahead of depletion).
- **Liberalisation lowers gap volatility — and which kind matters.** Each policy dummy entered individually in the variance equation is significant with a **negative** sign: TS −0.0004*/−0.003***, IF −0.0002***, OF −0.001/−0.003***, TB −0.001***, OL −0.001***. When entered jointly, **TS (trade settlement) and OF (renminbi outflows) stay robust**, while IF, TB, OL can flip sign / go insignificant. → the binding constraint was *offshore renminbi pool size*; measures that fed funds offshore did the most to calm the gap. Extended models beat the benchmark on log-likelihood (655–666 vs 596).

## Mechanism
CNH and CNY are the same currency priced in two segmented markets: CNY is managed-float, ±2% band, central-bank-intervened, access restricted to onshore banks/SOEs; CNH is free-float, no band, no PBoC/HKMA intervention, open to exporters/importers/hedge funds. Leaky-but-effective capital controls keep arbitrage narrow, so a gap persists. The gap *widens to a CNH discount* when offshore liquidity dries up (small renminbi pool, narrow arbitrage channels) and *becomes more volatile* when global risk-off hits the more-globally-connected offshore market harder than the insulated onshore market. Liberalisation that enlarges the offshore renminbi pool (trade settlement, outflows) deepens CNH, shrinks the illiquidity discount, and dampens volatility; the deeper onshore market then anchors both rates.

## -> Gravity application
This is a **supporting L1/L2 input for the China node and an A3 spillover / A5 risk-switch flag**, plus a clean illustration of a *detect-the-segmentation-spread* trade.
1. **A3 / L1 — the CNH-CNY gap as a flow/stress sensor for CHN.** The differential is a real-time, market-priced readout of cross-border renminbi supply-demand pressure that Gravity can detect *without* forecasting. A widening CNH discount = offshore renminbi scarcity / outflow pressure; trade the consequence in China-proxy assets (HKG-listed China names, RMB-sensitive FX crosses), don't predict the gap itself.
2. **A5 risk-switch gating.** lnVIX drives the *volatility* of the gap, not its level — so the CNH-CNY spread is a regime-conditional signal: in global risk-off, the gap becomes a noisy, fast-moving variable. Use VIX state to scale conviction on any China-FX flow signal.
3. **L2 regime detector — persistence is high.** 45.9-day volatility half-life means CNH-CNY shocks decay slowly; a detected dislocation is not mean-reverting on a day-or-two horizon, informing holding period.
4. **A4 / event template — mechanical policy/quota shocks.** The QUOTA1 ~30% one-day level move is a template: discrete administrative ceilings (conversion quotas, daily net-buy caps) produce sharp, datable price dislocations to trade as scheduled mechanical-flow events.
5. **L1 data-quality rule.** The market-liquidity (bid-ask spread ratio) result is a caution: in segmented/managed China markets, *liquidity conditions* — not fundamentals — set relative pricing, so Gravity's China flow→price map must include a liquidity-state regressor.

## Limitations & caveats
- Sample ends Sep-2013 — **excludes** the Mar-2014 band-widening to ±2%, the Aug-2015 RMB devaluation, the 2015–16 capital-flight episode, and all of the offshore-market maturation since; the policy findings are early-stage-of-development conclusions and may not generalise to a deeper CNH market.
- It models spot CNH only — **not** deliverable/non-deliverable forwards (NDF), where much offshore renminbi price discovery actually happens.
- Policy dummies are coarse 0/1/2… step variables whose timing can coincide with un-modelled measures (the authors flag IF/TB/OL fragility when entered jointly), so individual policy coefficients are not cleanly identified.
- GARCH-with-dummies has known multimodal-likelihood / convergence risks; results depend on starting-value search. No out-of-sample / trading test — purely an in-sample explanatory decomposition.
- It explains a *spread between two prices of one currency under capital controls* — only loosely a model of the cross-border equity/bond portfolio flows Gravity primarily targets.

## Verdict
**Peripheral-to-supporting** — not a flow-to-return alpha model, but a useful China-specific microstructure reference. Its real value to Gravity is the CNH-CNY gap as a *detectable, market-priced stress/segmentation sensor* for the China node (A3/A5/L1), the high-persistence regime fact (45.9-day half-life), and the quota-ceiling event template (A4). The clean econometric lesson — liquidity sets the level, global risk sets the volatility, fundamentals barely register — is a transferable prior for any managed/segmented EM node.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
