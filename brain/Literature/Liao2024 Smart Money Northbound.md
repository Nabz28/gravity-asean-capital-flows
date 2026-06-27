---
title: "Smart Money or Chasing Stars: Evidence from Northbound Trading in China"
authors: "Cunfei Liao, Guohao Tang, Xiaoying Xu"
year: 2024
venue: "Working Paper (first version Apr 2021; current Oct 2022)"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [portfolio-sort, Fama-MacBeth, double-sort, factor-models]
alpha: [A1, A2, A3, L1, L3]
markets: [CHN, HKG]
relevance: 5
pdf: "research/papers/liao2024_smart_money_northbound.pdf"
tags: [gravity/lit]
---

# Liao Tang Xu 2024 — Smart Money or Chasing Stars (Northbound Trading)

> **One-line:** Abnormal northbound foreign holdings predict the *cross-section* of Chinese stock returns — a long-high/short-low decile spread earns **1.94%/month (t=2.97), ~23.3% p.a., Sharpe 1.57**, with CAPM/CH-3/FF5 alphas of **2.00%/1.15%/0.78%** — and it is *information*, not price pressure: foreign flows track firm profitability and **lead** retail flows (northbound→retail +17.6%*** same-Q, +3.76%** next-Q; retail→northbound dies out), so this is a directly tradable A2 cross-sectional foreign-flow signal.

## Citation
Liao, C., Tang, G. & Xu, X. (2024, working paper; first version Apr 2021, current version Oct 2022). "Smart Money or Chasing Stars: Evidence from Northbound Trading in China." JEL G12, G14.

## The question
When foreign investors get a channel into a gradually-opening market (China's Stock Connect), is their money **smart** (learns firm fundamentals, improves price efficiency, earns excess returns) or just **chasing stars** (buying attention-grabbing names, generating transient price pressure that reverses)? Operationally: does abnormal northbound holding predict the cross-section of A-share returns, does that predictability come from fundamentals (esp. profitability), and do domestic retail investors lead or follow foreign flows?

## Method & data
- **Predictor — AHVR (Abnormal Holding Value Ratio):** for stock *i*, month *t*, AHVR = (market value held by northbound capital at end of *t*) / (12-month trailing average of that held-value). >1 = a surge in foreign buying relative to its own recent norm. Robust to rolling-window length (4/8/16m). An alternative **AHR** uses *share count* (strips out price effect).
- **Data:** Daily northbound A-share holdings from **WIND, Jun 2016–Dec 2020** (public daily since Jun 2016; AHVR sample effectively **Jun 2017–Dec 2020** after the 12m window — ~43 months). Returns, accounting data, CAPM/FF5, risk-free from CSMAR; CH-3 factors from Liu-Stambaugh-Yuan (2019); quarterly domestic retail holdings from WIND; analyst coverage from CSMAR; Guba (East Money forum) post-reading counts from CNRDS. ST/PT (distressed) stocks excluded. **~2,025 firms** avg; >2,000 Connect-eligible by Dec-2020; daily net-buy quota raised to ¥52bn (May 2018).
- **Tests:** (1) univariate decile portfolio sorts on lagged AHVR, value-weighted, monthly rebalanced, with CAPM / CH-3 / FF5 alphas and Newey-West t-stats (lag 12); (2) independent double-sorts of AHVR × firm characteristics (Size, B/M, ROA, AG, RCA) and AHVR × attention (analyst coverage ANC, individual-attention INA); (3) **Fama-MacBeth** cross-sectional regressions of next-month return on AHVR + controls; (4) FM regressions linking AHVR ↔ ROA_RATE (profitability growth) and northbound ↔ retail AHVR; (5) Jegadeesh-Titman overlapping-horizon test for reversal; (6) COVID-2020 sub-sample.

## Key findings (with numbers)
- **Headline cross-sectional premium.** Monthly raw returns rise monotonically across AHVR deciles from **−0.22%** (low) to **+1.72%** (high). Long-short spread = **1.94%/month (t=2.97) = 23.28% p.a., Sharpe 1.57**. Alphas: **CAPM 2.00% (t=4.21), CH-3 1.15% (t=2.41), FF5 0.78% (t=2.17)** — not explained by standard factors. Cumulative 2017–2020: AHVR long-short **+83.3%** vs CSI 300 **+45.7%**, and AHVR stayed positive through the 2018 crash (hedges systematic risk). Premium comes mainly from the **long leg**.
- **AHR (share-count) robustness:** spread **1.67%/month (t=3.99)**; CAPM/CH-3/FF5 alphas **1.75%/1.15%/1.04%** — so it isn't a price-mechanical artefact.
- **Where the premium concentrates (double sorts):** stronger among **larger** firms (large-cap FF5 α 1.18% t=2.79 vs microcap 0.16% t=0.50 — *opposite* to most mispricing anomalies that crowd into small caps → suggests risk-/information-driven, not microcap junk), **growth** firms (FF5 α 1.22% vs 0.09% value), **lower-ROA**, **high-investment**, and **low-R&D-capital** firms.
- **Fama-MacBeth (next-month return):** AHVR coefficient **0.74%/month (t=3.08)** controlling only for return; survives controls — 0.53% (ROA), 0.68% (AG), 0.63% (RCA), 0.70% (Size), 0.60% (B/M); with all controls jointly **0.33% (t=2.75)**. Contemporaneous coefficient only **0.02% (t=7.40)** ≪ 0.74% next-month → information gets impounded mostly the *following* month, not same-month.
- **It's information, not star-chasing (no reversal):** Jegadeesh-Titman cumulative spread *decays* 1.17%→0.76% over t+2..t+6 and goes insignificant from t+3 — but **stays positive**, no negative reversal → not transient price pressure. Premium remains significant through COVID-2020.
- **AHVR tracks profitability (the mechanism):** value-weighted ROA rises from **0.12 (low decile) to 1.69 (high)**; ROA growth-rate from **−0.97 to +0.20**. FM: ROA_RATE predicts AHVR contemporaneously and +1/+3m (coeffs 0.32%/0.32%/0.28%, t=2.24/2.17/2.52, dead by +6m); and **AHVR predicts future ROA_RATE** at +1/+3/+6m (30.74% t=1.87, 92.14% t=2.49, 7.82% t=2.46) but **not** contemporaneously (9.09%, t=0.67) — i.e. no inside info, genuine learning ahead of earnings.
- **Foreign flows LEAD retail flows (key for Gravity).** Northbound AHVR → domestic-retail AHVR = **+17.61% (t=2.09) same quarter, +3.76% (t=2.38) next quarter**. Reverse (retail→northbound) = 0.67% (t=2.34) same-Q, **0.11% (t=1.56) insignificant** next-Q. Retail follows foreign; foreign doesn't follow retail. And retail AHVR is **unrelated to any firm fundamental** (ROA/AG/RCA/Size/B/M all insignificant) while northbound AHVR loads on ROA 1.19%**, AG 13.38%***, RCA 34.28%*.
- **Information-efficiency channel:** AHVR premium is **larger where analyst coverage is high** (raw 1.39% t=2.52 high-ANC vs 0.82% t=1.89 low) and **larger where individual-investor attention is low** (1.10% low-INA vs 0.87% high-INA). AHVR also *predicts* analyst attention (std coeff 0.26–0.27) more than retail attention (0.15→0.11).

## Mechanism
Northbound investors are predominantly Hong Kong-routed institutions; the mainland A-share float is dominated by behaviorally-biased retail. Foreign institutions learn quality-relevant fundamentals (especially gross profitability, à la Novy-Marx) *before* trading, so a surge in abnormal foreign holding (high AHVR) is a signal that informed money has identified an undervalued quality firm. Because daily northbound holdings are public, that signal then propagates: retail investors observe and chase it (following, not leading), analysts cover it, and the information is impounded into price over the *next* month and into realized ROA over the next 1–6 months. The premium is therefore an information-diffusion effect (smart foreign money → slow domestic incorporation), not a price-pressure pop that reverses.

## -> Gravity application
This is a **core A2 cross-sectional alpha blueprint and an A1/A3 confirmation**, and one of the cleanest "foreign flow LEADS price and LEADS domestic flow" results in the book — exactly Gravity's thesis (detect flow, trade the price consequence).
1. **A2 cross-sectional market-neutral long/short (the headline use).** AHVR is a ready-made, transferable signal: per market, build (current foreign holding value) / (12m trailing average), decile-rank cross-sectionally, **long top / short bottom, value-weighted, monthly rebalance**. Delivered 1.94%/month, Sharpe 1.57, FF5-orthogonal in China. For Indonesia/EM nodes, replicate with KSEI/exchange foreign-ownership data.
2. **L1 flow-sensor design rule.** The *abnormal* (vs own 12m norm) transform beats raw holding level — it captures the innovation, not the stock. Use AHVR-style normalization across all Gravity foreign-ownership feeds. AHR (share-count) variant guards against price-mechanical contamination.
3. **L3 timing / holding period.** Information impounds *next month*, not same-month (0.74% vs 0.02%), and decays by t+3 with **no reversal** → optimal hold ≈ 1 month; do not expect a reversal trade. This is "trade the consequence of detected flow" with an explicit ~1-month consequence window.
4. **A1 flow-momentum + A3 lead-lag confirmation.** Foreign flow leads retail flow by a quarter (17.6%→3.76%, one-directional). Gravity can treat detected foreign inflow as a *leading indicator of the domestic retail wave* — an A3 spillover/lead-lag edge: position ahead of the follower flow.
5. **L2/cross-sectional conditioning.** The premium is strongest in **large, growth, high-analyst-coverage, low-retail-attention** names — a screen to concentrate the A2 book where foreign-flow information is most price-relevant, and to *avoid* microcaps where it's noise.

## Limitations & caveats
- **Short, single-regime sample:** Jun-2017–Dec-2020, ~43 months, one market (China A-shares), spanning the 2018 crash and COVID — high Sharpe (1.57) over <4 years is fragile and likely overstates out-of-sample performance; no live trading costs / market-impact / Connect-quota constraints modelled.
- **Value-weighted long-short premium concentrates in large-caps** — capacity is real but the result is sensitive to a handful of big names; equal-weighted / net-of-cost numbers not the headline.
- **Daily holdings are public**, so the edge is information-*diffusion speed*, not private information; as Connect matures and more players run the same signal, the next-month impounding window (and the premium) should compress.
- China-specific institutional setting (retail-dominated float, Stock-Connect plumbing, ST/PT exclusions) — direct portability of the *magnitude* to other EM nodes is unproven; the *structure* (abnormal-foreign-holding → cross-sectional return, foreign-leads-retail) is the transferable part.
- Working paper, not yet peer-reviewed; some controls (RCA intangible measure, Guba attention) are noisy proxies.

## Verdict
**Core** — this is a directly implementable A2 cross-sectional signal with strong, well-controlled numbers (1.94%/month, Sharpe 1.57, factor-orthogonal) *and* it validates Gravity's central thesis empirically: detected foreign flow leads both price (next month) and domestic retail flow (next quarter), with no reversal. The honest caveats — 43-month single-regime sample, public-signal decay, China-specific plumbing — mean treat the *magnitude* as optimistic but the *mechanism and construction* (AHVR normalization, monthly hold, large/growth/high-coverage screen) as a template to port to Indonesia and other opening EM nodes.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
