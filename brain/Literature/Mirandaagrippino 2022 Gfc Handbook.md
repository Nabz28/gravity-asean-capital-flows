---
title: "The Global Financial Cycle (Handbook of International Economics, Vol. V chapter)"
authors: "Silvia Miranda-Agrippino, Hélène Rey"
year: 2022
venue: "Handbook of International Economics, Vol. V, ch. (Gopinath, Helpman & Rogoff eds.) — typeset Sept 2021"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [dynamic-factor-model, proxy-VAR, high-frequency-identification, intermediary-asset-pricing]
alpha: [A3, A5, L2]
markets: [USA, EUR, CHN, global]
relevance: 4
pdf: "research/papers/mirandaagrippino_2022_gfc_handbook.pdf"
tags: [gravity/lit]
---

# Miranda-Agrippino & Rey 2022 (Handbook) — The Global Financial Cycle

> **One-line:** The published Handbook twin of NBER WP 29327 — same eight stylized facts and identical numbers (asset-price factor 24.1% of variance, flow F1 0.815-correlated with it), but its value-add for Gravity is the **modelling section**: heterogeneous-intermediary / VaR-leverage models that micro-found *why* flow is detectable from prices.

## Citation
Miranda-Agrippino, S. & Rey, H. (2021/2022). *The Global Financial Cycle.* Chapter prepared for the *Handbook of International Economics*, Vol. V (Gopinath, Helpman, Rogoff eds.). **NOTE: this is the formally typeset Handbook version of the same paper as the NBER WP 29327 note — `mirandaagrippino_2021_globalfinancialcycle.md`. The empirical content is identical.**

## The question
Same as the WP: is there a Global Financial Cycle (GFC) — a common driver of risky asset prices, capital flows, leverage and liquidity — what share of variance it explains, which flows co-move, and is it caused by Fed/ECB/PBoC policy? The chapter additionally pushes harder on **how to model it structurally** and the policy implications (capital controls, macroprudential, the trilemma→dilemma debate).

## Method & data
Identical to the WP version:
- **DFM** `x_t = Λ f_t + ξ_t` (VAR(1) factors, AR(1) idiosyncratics, ML/PCA), Bai-Ng + Onatski factor-count tests.
- Asset prices: **838 risky-asset series**, 1980–2019; capital flows: IMF quarterly, 81 countries, 1990–2018, GDP-scaled.
- Causal: **proxy-VAR**, US monetary shock via high-frequency Fed Funds Futures FOMC surprises (Stock-Watson instrument), normalized to 100 bps on the 1-yr rate; BVAR(12).
- **Added emphasis (Section 5 modelling):** intermediary-based asset pricing — Coimbra & Rey (2017) "Financial Cycles with Heterogeneous Intermediaries"; Coimbra, Kim & Rey (2021); Gabaix & Maggiori (2015); Bruno-Shin risk-taking channel; Caballero & Simsek (2020) fickle-flows-and-retrenchment; Farhi-Werning optimal capital controls.

## Key findings (with numbers) — verified identical to the WP
1. **One asset-price factor = 24.1% of variance**, correlated with VIX/VSTOXX; homogeneous positive loadings (Europe highest, Asia/LatAm lowest, commodities lowest).
2. **Two flow factors ≈ 35% of variance**; **F1 (20.7%) correlates 0.815** with the asset-price factor (different data).
3. Gross inflow & outflow factors correlate **0.952**; bond/equity/banking flows co-move; FDI smoother/lagging.
4. Flow F2 (14.5%) ~ commodities/oil/trade/output → Global Trade & Commodity Cycle; private-liquidity factor 30.9%.
5. **Fed shock** (100 bps): global conditions tighten, USD appreciates, VIX spikes, commodities fall, EME flows retrench; **AE rate differentials −50 bps vs EME +230 bps** asymmetry; ECB < Fed for finance; PBoC drives trade/commodity; post-Lehman Fed/ECB spillover asymmetry shrinks.

## Mechanism
The chapter's structural contribution: GFC arises from **time-varying risk-bearing capacity of leveraged global intermediaries**. When the Fed eases / VIX falls, intermediaries' Value-at-Risk constraints relax → they lever up and push capital into risky/EM assets (gross inflows AND outflows rise together). A shock that tightens VaR triggers synchronized **retrenchment** (Caballero-Simsek fickle flows). With **heterogeneous intermediaries** (Coimbra-Rey), the *distribution* of leverage across institutions — not just the average — determines systemic risk and the amplitude of the cycle. This is the supply-side "why" behind the price↔quantity co-movement Gravity exploits.

## -> Gravity application
- **L2 regime-detector:** Use this chapter as the *theoretical* backstop for the regime layer (cite WP version for the empirics). The intermediary-VaR mechanism tells Gravity **what to watch as a leading state variable**: dealer/global-bank leverage and the VIX jointly proxy risk-bearing capacity. A VaR-constraint binding (VIX spike) → predict synchronized retrenchment → trade the price consequence.
- **A5 risk-switch / A3 spillover:** The "fickle flows + retrenchment" model says risk-off is **fast and synchronized across countries** — so Gravity's cross-sectional book should expect correlated unwinds, not idiosyncratic ones, in risk-off; size risk (don't assume diversification holds when the GFC turns).
- **Heterogeneous-intermediary insight → flow-sensor design:** because the marginal leveraged investor drives the cycle, Gravity's L1 should weight *intermediary/leveraged* flows (banking flows, ETF/fund flows) over slow FDI when nowcasting the regime — consistent with the finding that FDI lags and de-couples.

## Limitations & caveats
- **Near-duplicate of the 2021 WP** — to avoid double-counting in the lit base, treat the WP as the empirical source and this as the modelling/policy companion. Relevance dropped to 4 for that reason.
- Survey/handbook format: synthesizes others' models; no single new structural estimation delivered here.
- Modelling section is qualitative — the intermediary-leverage state variables it recommends (dealer VaR, leverage distribution) are **hard to observe in real time** for many of Gravity's EM targets; VIX is the practical proxy.
- Macro frequency; regime-layer use, not execution.

## Verdict
**Supporting** (would be peripheral if the WP weren't separately catalogued). Keep for the structural/intermediary-leverage modelling and the policy framing; defer to the WP note for the headline empirics. Together they anchor Gravity's L2 regime philosophy.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
