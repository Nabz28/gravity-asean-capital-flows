# Gravity-ASEAN — THE ALPHA ENGINE (God-Tier Money Plan)

> **Date:** 2026-06-27. **Objective:** make money by DETECTING capital flow. Not academic R² — P&L.
> Sits on top of [ASEAN_FLOW_MASTERPLAN.md](ASEAN_FLOW_MASTERPLAN.md) (the data/analysis spine) and
> [FEASIBILITY_VERDICT.md](FEASIBILITY_VERDICT.md) (what's possible). This doc is **how detection becomes money.**

---

## 0. The pivot that makes money possible

The feasibility DD proved: **forecasting future flow from macro = impossible** (OOS R² ≈ 0). So we stop trying.
**We trade the PRICE CONSEQUENCE of flow we DETECT.** The dependent variable changes:

> ❌ old target: *next month's flow* (unforecastable)
> ✅ new target: ***next period's RETURN, conditional on detected flow*** (tradable)

**Why this works (the mechanism):** flows have **persistent, gradual price impact** + **herding**. A foreigner buying IDX or SBN today is not done today — the order works over days/weeks, and other foreigners follow. FX order flow is the single strongest predictor of currency moves at daily/weekly horizons (Evans-Lyons microstructure); EM foreign equity net-buy predicts short-horizon returns (Richards 2005, "Big fish in small ponds: Asian markets"). **We don't out-predict macro. We detect real flow faster and ride its price impact.**

**The seed is already in our worst-case data** (price-proxy, monthly, 6 assets, no costs):
- flow-momentum IC(capflow_t → eq_ret_t+1) = **+0.089**; real-rate IC = **+0.107**; CA IC = **+0.095** — all correct sign.
- CA cross-section predicts next-month flow, **t = +2.37** (significant).
- regime gate flips it: flow-momentum **+4.7%/mo risk-on vs −10%/mo risk-off**.
- A book runs on IC 0.03–0.05. We already have ~0.09 in the worst setup. **The build is amplification, not invention.**

---

## 1. The five alpha sources (how detection → P&L)

| # | Mechanism | The money | Horizon | Edge source |
|---|---|---|---|---|
| **A1** | **Flow momentum / continuation** | detect inflow → ride the gradual price impact; exit on exhaustion | daily–weekly | speed + measured-flow data others don't watch |
| **A2** | **Cross-sectional relative value (market-neutral)** | long strongest-inflow ASEAN, short weakest → strips un-forecastable global beta, isolates the cross-section *where local macro actually pays* | weekly–monthly | the one place pull factors have proven edge |
| **A3** | **Lead-lag / spillover arbitrage** | SGP (proven net-transmitter, 0.61 push-R²) & global push lead the periphery → trade the receiver before it catches up | days–weeks | Diebold-Yilmaz directed network → tradable lag |
| **A4** | **Mechanical / scheduled-flow front-running** | index reweights have KNOWN dates + sizes → pre-position the passive flow | event-dated | calendar certainty, not prediction |
| **A5** | **Carry harvest + detection risk-switch** | earn ASEAN carry; the engine times the DE-RISKING (cut/hedge when regime flips) | continuous | carry's hard part is the stop — detection solves it |

**A4 is the highest-certainty money and there is a LIVE near-term catalyst:**
> 🎯 **Vietnam FTSE Frontier → Secondary Emerging upgrade — effective ~21 Sep 2026** (confirmed; CNBC Apr-2026). Street-estimated **~US$5–6bn passive inflow**, concentrated in the foreign-room-available large caps. Env date is Jun-2026 → **~3-month pre-positioning window is OPEN NOW.** This is the first trade the engine should be built to capture. Also queued: **GBI-EM weight-cap cut 10%→9%** (mechanical outflow from IDN/MYS govt bonds — datable), quarterly MSCI/FTSE rebals.

---

## 2. The data edge — how we make "impossible" possible

The academic R² studies died because they used slow, monthly, aggregate data. Our edge is **faster, measured, daily flow that isn't in those models:**

| Tier | Source | What it gives | Cost |
|---|---|---|---|
| **★ KILLER UNLOCK** | **US-listed single-country ETF create/redeem** — EIDO (IDN), EWM (MYS), THD (THA), EPHE (PHL), VNM (VNM), EWS (SGP) | **daily** shares-outstanding Δ = real-time foreign flow into each country | **FREE** (iShares/VanEck publish daily) |
| Measured direct | IDN **SBN daily foreign ownership** (DJPPR); IDX/SET/PSE/HOSE **daily foreign net-buy** | the actual flow, daily | free / Stockbit |
| Broker-level | **Stockbit exodus API** (IDX broker flows — method in hand) | who is buying (foreign desks) | have it |
| FX positioning | NDF basis, **risk-reversal skew**, forward points, DNDF (IDN) | currency positioning extremes | TradingView/brokers |
| Bond primary | auction bid-to-cover, foreign allotment | demand pulse | central-bank sites |
| Regime / push | VIX, MOVE, DXY, US2Y/10Y, Fed path, China credit-impulse, EM CDS | the master gate | TradingView/FRED |

**The ETF-flow trick is the centerpiece of Phase 0:** six free daily series that *are* foreign flow into each ASEAN market, available before the local exchanges even publish, usable today. No paywall, no scrape blocker.

---

## 3. Architecture — the money machine (5 layers)

```
┌─ L1  FLOW SENSOR ──────────────────────────────────────────────┐
│  per country × instrument, real-time flow state                │
│  inputs: ETF create/redeem · SBN ownership · exchange net-buy  │
│          · NDF basis · broker flow · auction demand            │
│  output: flow_z[country, instrument, t]  (+ momentum, extreme) │
└───────────────────────────────────────────────────────────────┘
┌─ L2  REGIME DETECTOR (the master switch) ──────────────────────┐
│  global push state: risk-on/off, USD trend, Fed cycle, China   │
│  output: regime ∈ {risk-on, neutral, risk-off}  → gates L4     │
└───────────────────────────────────────────────────────────────┘
┌─ L3  SIGNAL ENGINE ────────────────────────────────────────────┐
│  flow→return models (momentum + extreme-reversal),             │
│  cross-sectional rank (A2), lead-lag net (A3), event calendar  │
│  output: signal[country, instrument, horizon] + conviction     │
└───────────────────────────────────────────────────────────────┘
┌─ L4  PORTFOLIO & EXECUTION ────────────────────────────────────┐
│  cross-sectional L/S basket + carry-with-switch (A5)           │
│   + event trades (A4) + FX-hedge optimizer                     │
│  sized by conviction × inverse-vol; gated by L2;               │
│  connectedness map (Diebold-Yilmaz) = contagion risk limit     │
└───────────────────────────────────────────────────────────────┘
┌─ L5  VALIDATION & RISK (the honesty firewall) ─────────────────┐
│  walk-forward OOS · realistic costs/slippage/borrow ·          │
│  capacity · regime-split · paper-trade-before-capital          │
└───────────────────────────────────────────────────────────────┘
```

---

## 4. The signals, concretely (per instrument)

**EQUITY (daily–weekly):** ETF create/redeem momentum + exchange foreign net-buy; cross-sectional long top-2 / short bottom-2 ASEAN by 1–4wk flow z; fade when foreign-flow z hits +2.5σ extreme (exhaustion). Overlay: only run net-long in risk-on; market-neutral in neutral; flat/short in risk-off.
**BONDS (weekly–monthly):** SBN/MGS foreign-ownership trend + auction demand; carry-harvest (long high real-rate ASEAN duration) with the L2 switch cutting in risk-off; GBI-EM reweight event trades.
**FX (daily–weekly):** NDF basis + risk-reversal positioning + the equity/bond flow that *demands* the currency; carry with the same regime switch; DNDF/forward-point hedge-cost optimization on the book's existing exposure.
**EVENTS (dated):** Vietnam FTSE upgrade pre-position (room-available large caps); GBI-EM cap-cut; MSCI/FTSE quarterly rebals — sized by estimated passive AUM × weight Δ.

---

## 5. Risk management (don't blow up — the −0.72 carry lesson)

1. **Regime gate** — cut gross exposure hard in detected risk-off (this is where carry and flow-momentum both reverse).
2. **Carry circuit-breaker** — auto-hedge/exit carry when flow-reversal + USD-spike + vol-spike co-fire.
3. **Connectedness limit** — when the Diebold-Yilmaz total-spillover index spikes (contagion on), drop cross-sectional bets (correlations → 1, diversification fails).
4. **Liquidity/capacity caps** per market (PHL/VNM are thin; size accordingly).
5. **FX hedge** — never run an unhedged local-bond carry into a detected USD squeeze.

---

## 6. Validation gauntlet (the firewall against fooling ourselves)

- **Walk-forward OOS only.** Never report in-sample. (We already saw in-sample 0.05 → OOS −0.03 — the trap is real.)
- **Realistic costs:** spread + slippage + borrow + FX conversion (esp. MYR onshore-only, VND repatriation).
- **Capacity test:** does the signal survive at LBC size in a thin market?
- **Regime-split & era-split:** taper-2013, COVID-2020, hiking-2022 must each be shown.
- **>50% OOS R² red-flag rule:** if any single model shows it, assume look-ahead leakage and hunt the bug.
- **Paper-trade before capital.** Detection edge must survive live latency.

---

## 7. Build roadmap (ship the money machine in phases)

| Phase | Build | First money |
|---|---|---|
| **P0** | ETF create/redeem flow sensor (6 free daily series) + regime detector | a working daily ASEAN flow + risk-state dashboard |
| **P1** | flow→return models per instrument (momentum + extreme-reversal), OOS | first backtested signal |
| **P2** | cross-sectional L/S engine (A2) + costs | market-neutral ASEAN flow book |
| **P3** | **event/mechanical module (A4)** — wire the **Vietnam FTSE-upgrade trade NOW** | high-certainty event P&L (live catalyst) |
| **P4** | lead-lag/spillover (A3) + carry-with-switch (A5) + risk overlay | full multi-source book |
| **P5** | paper-trade → sized capital | live deployment |

> **Sequencing note:** P0 + P3 are the fastest paths to first money — P0 because the ETF data is free/daily/today, P3 because the Vietnam upgrade is a dated, near-certain catalyst with a 3-month window open right now. Build those first; A1/A2/A5 are the durable engine behind them.

---

## 8. Honest expectation — what "god-tier" realistically is

Not a crystal ball — those don't exist (we proved it). God-tier here = a **diversified, regime-gated, multi-instrument flow-detection book** that stacks **many small correct bets** (IC 0.05–0.10 each, already seen) across 6 countries × 3 instruments × several horizons, **anchored by high-certainty mechanical-flow events.** Many weak-but-real, low-correlation signals + ruthless risk gating + cost discipline → a portfolio Sharpe target of **~1.0–1.5**, with the event trades (A4) as the high-hit-rate core and the cross-sectional book (A2) as the scalable engine. The seed is proven; the edge is **data speed + trading the consequence + diversification + not blowing up in risk-off.** That is how detecting flow makes money.
