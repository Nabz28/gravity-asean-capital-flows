# Gravity — ASEAN Capital-Flow Masterplan (FX · Equity · Bonds)

> **Status:** planning / design. Not yet implemented. This is the blueprint to test & build.
> **Author context:** extends the Gravity v1 engine (global 29-country pooled capflow proxy).
> **Date:** 2026-06-27. **Owner perspective:** foreign portfolio investor domiciled in Indonesia (LBC).
> **Quantitative figures marked _(verify)_ are domain estimates to confirm in Phase 0 — orders of magnitude, not citations.**
>
> **🎯 OBJECTIVE (LOCKED): make money by DETECTING flow — not academic R².** This masterplan is the data/analysis
> spine; the money mechanism lives in **[ALPHA_ENGINE.md](ALPHA_ENGINE.md)** and the feasibility boundary in
> **[FEASIBILITY_VERDICT.md](FEASIBILITY_VERDICT.md)**. Core rule: **detect flow (nowcast) and trade its PRICE
> CONSEQUENCE — never forecast future flow** (proven impossible: OOS R²≈0). Read all three docs as one system.

---

## 0. The one-sentence reframe

Gravity v1 asked *"where does capital sit"* across 29 countries with one blended price-proxy and got R²≈1–2%.
**Gravity-ASEAN asks *"when and how much money is flowing into FX / equities / bonds in each ASEAN country, why, and how those flows connect"* — using DIRECT, published foreign-flow data, modelled per country × per instrument, with a regional spillover network.**

That reframe is driven by one fact v1 didn't exploit: **ASEAN markets publish real foreign-flow data** (exchange foreign net-buy, bond foreign-ownership, registered portfolio flows). We stop inferring flow from prices and start measuring it.

---

## 1. Scope lock

| Dimension | Lock |
|---|---|
| **Countries** | ASEAN-6: **IDN** (home), **MYS**, **THA**, **PHL**, **VNM** (the 5 investable EM/FM) + **SGP** (DM hub / anchor / transit node). Excluded: BRN, KHM, LAO, MMR (illiquid/frontier/sanctioned). |
| **Instruments** | **FX** (currency), **Equity** (listed shares), **Bonds** (govt LCY primary; corp + sukuk secondary). Modelled **separately** — "see the flow on each." |
| **DV (dependent)** | PRIMARY = direct measured foreign flow. SECONDARY = price-proxy (Gravity v1 legs) for validation + FX. |
| **Frequency** | Two-speed: **monthly spine** + **daily HF layer** (equity flow, FX). |
| **Horizon** | Nowcast (t) + short forecast (t+1..t+3 months). |
| **Output** | Per country×instrument flow signal → regional allocation tilt → contagion early-warning. |

---

## 2. The six questions → workstreams

| Your Q | Workstream | Deliverable |
|---|---|---|
| Q1 entry / multi-country access | **WS-A Access Map** | How a foreign investor gets in, per country×instrument |
| Q2 instrument structure for foreigners | **WS-B Structure Map** | Microstructure: onshore/offshore, NDF, NVDR, foreign room, tax, settlement |
| Q3 market cap & risk | **WS-C Size & Risk Map** | Market cap, bond outstanding, FX turnover, liquidity, risk scores |
| Q4 detailed per-country instrument | **WS-D Instrument Dossier** | The filled-in country×instrument deep-dive (A+B+C combined) |
| Q5 country-specific drivers | **WS-E Driver Design** | Tailored X feature set per country×instrument (+ push/pull split) |
| Q6 ASEAN interconnection | **WS-F Connection Layer** | Common factor + lead-lag network + Diebold-Yilmaz spillover |
| (spine) flow measurement | **WS-G Flow Spine** | The DV: sourcing + construction of direct foreign-flow series |
| (engine) the algorithm | **WS-H Model Engine** | Per-instrument flow models + regime conditioning + OOS validation |

---

## 3. The flow spine (WS-G) — the dependent variable, done right

The thing that makes ASEAN special: **flows are observable.** Source map (to confirm Phase 0):

### 3.1 Equity flow (DAILY foreign net buy/sell — the cleanest signal)
| Country | Source | Notes |
|---|---|---|
| IDN | IDX daily foreign net buy; **Stockbit exodus API** (we have the method) | strong, daily, long history |
| THA | SET daily "foreign" investor-type net buy | published by investor class (foreign/local inst/retail/prop) |
| MYS | Bursa daily foreign net flow | foreign participation has structurally declined |
| PHL | PSE daily foreign buying/selling | small market, foreign share large in blue chips |
| VNM | HOSE/HNX daily foreign net buy | **foreign room** is the binding constraint |
| SGP | SGX (less of a foreign/local split; treat as hub) | use fund-flow proxies |

### 3.2 Bond flow (foreign holdings / ownership)
| Country | Source | Frequency |
|---|---|---|
| IDN | **DJPPR/Kemenkeu daily foreign ownership of SBN** | DAILY — gold standard |
| THA | ThaiBMA / BoT foreign holdings of govt bonds | daily/weekly |
| MYS | **BNM monthly foreign holdings of MGS** | monthly |
| PHL | BTr / BSP (foreign holding small) | monthly |
| VNM | foreign bond participation minimal | n/a-low |
| Regional | **ADB AsianBondsOnline** — LCY size + govt foreign-holding %, free | quarterly |

### 3.3 FX flow (currency demand — proxied, not directly held)
Construct from: BoP financial account (quarterly), reserves change (monthly), NDF-implied positioning + forward points/basis (daily where available), central-bank intervention proxies. Plus the **registered portfolio-flow ("hot money")** series where published (e.g. BSP weekly FPI registration).

### 3.4 Cross-validation
EPFR fund flows (paywalled — note), IIF EM flow tracker (partial free), and the **price-proxy capflow legs from v1** all serve to validate the direct series. If measured flow and price-proxy diverge persistently, that *divergence* is itself a signal (positioning vs valuation).

> **Design rule:** every DV series carries a `flow_kind` tag — `measured_direct` | `registered` | `price_proxy` | `holdings_delta` — so the model never silently mixes a real flow with an inferred one.

---

## 4. WS-D — The instrument dossier (country × instrument, v0 draft)

This is the qualitative heart of Q1–Q4. v0 below = my domain knowledge; Phase-1 fills exact numbers/tax/limits.
Each cell answers: **(A) how we get in · (B) how it's structured for a foreigner · (C) size & key risk.**

### 4.1 INDONESIA (IDR) — home market, EM, G20
- **FX:** Managed float, BI active. Onshore deliverable spot/forward; offshore **NDF** historically dominant → BI built **DNDF (Domestic NDF)** to onshore the hedging. Underlying-document rules on forwards. Repatriation open but watched. *Risk:* taper-tantrum archetype (2013), twin-deficit history, commodity-linked.
- **Equity:** IDX. Broadly open; sector caps via OJK/negative-investment-list (banking etc.). Daily foreign net-buy. Mkt cap ~$600–700bn _(verify)_. *Risk:* concentration in banks/commodities, retail-driven volatility.
- **Bonds:** SBN govt bonds. **Daily foreign-ownership data (DJPPR)** — the best flow series in ASEAN. Foreign share fell from ~38% (2019) to ~14–15% _(verify)_ as domestic banks absorbed. In **GBI-EM**. WHT on coupons cut to 10% (2021) _(verify)_. *Risk:* currency, fiscal, foreign-share crowding/exodus.

### 4.2 MALAYSIA (MYR) — EM
- **FX:** **MYR is NON-INTERNATIONALISED** — BNM restricts offshore ringgit settlement/trading; NDF offshore exists but BNM clamps. *This is the defining structural feature* → repatriation/hedging friction for foreigners. *Risk:* convertibility friction, oil-linked (net exporter), political (1MDB legacy).
- **Equity:** Bursa. Open; but EPF/PNB/GLCs dominate → structurally falling foreign share. Daily foreign flow. Mkt cap ~$380bn _(verify)_. *Risk:* low foreign float velocity, governance.
- **Bonds:** **MGS** — high foreign holding (~25–35% _(verify)_), **monthly BNM foreign-holding data**. In **GBI-EM and FTSE WGBI** (one of few EM in WGBI). Large **sukuk** market. *Risk:* foreign-holding crowding, WGBI-flow sensitivity.

### 4.3 THAILAND (THB) — EM
- **FX:** Managed by BoT. Onshore/offshore THB segregated — **non-resident baht account (NRBA/NRBS) limits** curb speculation. THB relatively strong (high reserves, historic CA surplus). *Risk:* political (coups), tourism-cycle (COVID shock), aging demographics.
- **Equity:** SET. **Foreign-ownership limits per stock** → **NVDR (Non-Voting Depositary Receipt)** lets foreigners hold economic exposure beyond the limit (voting forgone). Daily foreign net-buy by investor class. Mkt cap ~$500bn _(verify)_. *Risk:* NVDR mechanics, political.
- **Bonds:** ThaiBMA govt bonds; moderate foreign holding. *Risk:* baht-driven, lower yield.

### 4.4 PHILIPPINES (PHP) — EM
- **FX:** BSP-managed, relatively open with documentation. **BSP publishes registered foreign portfolio investment ("hot money") weekly/monthly** — a direct flow series. *Risk:* remittance-dependent, fiscal, peso.
- **Equity:** PSE. **Constitutional 40% foreign-ownership cap** in many sectors (utilities, media, land). Daily foreign buying. Small/illiquid; mkt cap ~$180–250bn _(verify)_. *Risk:* liquidity, concentration.
- **Bonds:** RTBs/FXTNs; **foreign holding tiny (~2–3% _(verify)_)** — mostly domestic banks → bond channel weak here. *Risk:* shallow foreign participation.

### 4.5 VIETNAM (VND) — Frontier (FM), upgrade candidate
- **FX:** **VND tightly managed crawling band (SBV); not freely convertible**; offshore NDF; repatriation controlled. *Risk:* convertibility/repatriation is the #1 risk; banking fragility.
- **Equity:** HOSE/HNX. **FOREIGN-OWNERSHIP CAPS (49% general, 30% banks)** → **"foreign room"** is THE watched variable; capped stocks trade at a foreign premium. **FTSE Frontier → candidate for FTSE Secondary EM upgrade** = a large mechanical flow catalyst. Daily foreign net-buy. Mkt cap ~$200bn _(verify)_. *Risk:* room exhaustion, frontier liquidity, upgrade timing.
- **Bonds:** foreign participation minimal; not in GBI-EM → bond channel ~n/a. *Risk:* closed.

### 4.6 SINGAPORE (SGD) — DM hub / anchor node
- **FX:** **MAS manages the S$NEER band — uses the exchange rate, not interest rate, as the policy instrument** (unique). Fully convertible, top-5 global FX hub. *Risk:* low (safe-haven within ASEAN).
- **Equity:** SGX. Fully open; REIT hub; lower domestic growth. *Risk:* growth, not access.
- **Bonds:** **SGS — AAA safe haven**; Asian-dollar bond hub. *Risk:* low yield.
- **Role in the model:** the **transit/anchor node** — regional flow often routes through SGP; likely a *lead* node in the connection network and the risk-on/off thermometer for ASEAN.

### 4.7 Cross-country structural summary (drives Q5 heterogeneity)
| | IDN | MYS | THA | PHL | VNM | SGP |
|---|---|---|---|---|---|---|
| FX convertibility | open-ish | **MYR non-intl** | NRB limits | open | **controlled** | full |
| Equity foreign gate | sector caps | open | **NVDR** | **40% cap** | **room caps** | open |
| Bond foreign channel | **strong (daily)** | strong (monthly) | moderate | weak | ~none | safe-haven |
| Index membership | GBI-EM, MSCI EM | GBI-EM, **WGBI**, MSCI EM | GBI-EM, MSCI EM | MSCI EM | **FTSE FM→EM?** | DM |
| Best flow series | SBN daily + IDX | MGS monthly + Bursa | SET + ThaiBMA | BSP hot-money + PSE | HOSE room | hub proxies |

---

## 5. WS-E — Country-specific driver design (Q5)

**Principle:** one shared feature *library*, three instrument-specific target groups, country-specific *selection + structural overlays*. Different market structures literally inject different features.

### 5.1 Shared library (the candidate X, per country, monthly + daily where possible)
- **Rates/carry:** policy rate, real rate (A1−CPI), 10Y yield, carry vs US, yield-curve slope, NDF/forward points (hedging cost).
- **External:** current account, reserves & import-cover, REER, exports/imports YoY, terms-of-trade (commodity basket per country).
- **Activity/leading:** OECD CLI, PMI (where licensed), IP, retail, GDP nowcast, credit growth.
- **Valuation/positioning:** equity P/E & earnings revisions, bond term premium, FX deviation from REER-fair-value, foreign-holding level (crowding).
- **Risk/sentiment:** local vol, CDS/sovereign spread, equity-vol.

### 5.2 Country-specific STRUCTURAL overlays (the "different parameters" you flagged)
- **VNM:** foreign **room %** (remaining headroom), upgrade-probability proxy, capped-stock premium.
- **THA:** **NVDR premium/discount**, foreign-limit utilisation.
- **MYS:** **onshore-offshore MYR basis**, WGBI weight, oil price (net exporter), foreign-MGS share.
- **IDN:** **SBN foreign-share level** (crowding/exodus risk), DNDF basis, coal/CPO terms-of-trade, BI intervention proxy.
- **PHL:** BSP registered-flow momentum, remittance growth, foreign-limit headroom in blue chips.
- **SGP:** S$NEER slope/position vs band, global-risk beta (hub).

### 5.3 PUSH vs PULL decomposition (built-in)
- **PUSH (global/common):** US 10Y level+change, DXY, **VIX/MOVE**, Fed-path proxy, China growth/credit-impulse, EM risk appetite (EMBI/CEMBI spread), global commodity index.
- **PULL (local/idiosyncratic):** everything in 5.1–5.2.
- **Method:** estimate the common component (factor model on the flow panel) → push explains the *wave*; regress the *residual* dispersion on pull → pull explains *who wins the cross-section*. Report the push/pull variance share per country×instrument. (Calvo / Koepke push-pull literature.)

---

## 6. WS-F — The ASEAN connection layer (Q6)

Three nested methods, weakest→strongest:

1. **Co-movement / common factor.** Dynamic factor model (or rolling PCA) on the 6×3 flow panel → an **"ASEAN flow factor"** + per-country loadings. Tells us how synchronised the region is and who's most beta to it.
2. **Lead-lag network.** Pairwise cross-correlation + Granger over flows: *does foreign equity flow into SGP/THA lead the periphery? does SBN selling lead THB/MYR weakness?* Output = directed lead-lag matrix (with lags).
3. **Directional spillover — Diebold-Yilmaz connectedness.** Generalised-FEVD from a panel VAR → a **connectedness matrix** + **total spillover index** + **net transmitter/receiver** scores. This is the rigorous "who shocks whom," is time-varying (rolling window flags rising contagion), and is the standard tool in the cross-market-flow literature.

**Hub hypothesis to test:** Singapore (and global push) is the *net transmitter*; VNM/PHL are *net receivers*. Contagion early-warning = spillover index spiking + SGP/THB turning.

**Channels to encode as connection features:** shared index membership (GBI-EM / MSCI EM co-weighting → mechanical co-selling on outflows), commodity co-exposure (IDN/MYS both energy), regional risk beta, USD funding (DXY) as the common squeeze.

---

## 7. WS-H — The model engine (how it becomes an algorithm)

### 7.1 Architecture (per country × instrument = up to 18 flow models)
```
for country in ASEAN-6:
  for instrument in {FX, Equity, Bond}:
     DV = direct flow (or proxy)            # WS-G
     X  = shared library + structural overlay + push block   # WS-E
     1. Lead-lag IC screen  → keep features with stable signed IC at the right horizon
     2. Elastic-net / HAC-OLS → linear core (interpretable, HAC/Driscoll-Kraay SE)
     3. Gradient-boosted trees → capture nonlinearity/interactions (regime, thresholds)
     4. Partial-pool toward ASEAN regional prior (conviction shrinkage, small-N guard)
  → instrument signals feed the country flow view
→ all flows feed WS-F connection layer (factor + spillover)
→ regional allocation tilt + contagion warning
```
*(This is the Industry Driver Engine method — HAC-OLS + lead-lag IC + conviction shrinkage + blindfolded OOS — re-pointed at country×instrument flow.)*

### 7.2 Regime conditioning
Flows are regime-dependent (risk-on vs risk-off; Fed hiking vs cutting). Condition models on a global-risk state (VIX/DXY/EM-spread regime) — either regime dummies/interactions or separate risk-on/off fits. Expect pull-drivers to matter in risk-on, push-drivers to dominate (and correlations →1) in risk-off.

### 7.3 The FX special case
FX has no "holdings" DV → its model targets currency *demand/return* and is wired as the **bridge**: it both (a) takes equity+bond flow as inputs (flow → currency demand) and (b) feeds them back (FX expectation → hedged total return → flow decision). Hedging cost (forward/NDF points) is a first-class feature.

### 7.4 Validation (non-negotiable, learned from v1 + Industry Engine)
- **Blindfolded out-of-sample**: train ≤T, score T+1..; never peek.
- **Walk-forward** expanding window; report OOS IC and hit-rate per country×instrument.
- **Honest null:** beat (a) random walk / no-flow, (b) pure-push (global-only) model. Pull must add OOS value or we say so.
- **Stability:** leave-one-country jackknife, sub-era splits (taper 2013, COVID 2020, hiking 2022).
- **No silent caps / no faked numbers** (LBC house rule): every dropped series and every imputed value is logged.

---

## 8. Data sourcing plan (Phase 0 feasibility audit)

Build a matrix: `country × instrument × {price, flow, drivers} × source × frequency × access-status`.
Confirmed/likely-free: **ADB AsianBondsOnline** (bond size + govt foreign-holding), **exchange sites** (daily equity foreign net-buy), **central banks** (reserves, FX, foreign holdings), **TradingView/tvDatafeed** (prices), **Stockbit exodus** (IDN equity flow + fundamentals — method in hand), **CEIC** (Narin's login — much of the macro X already partly scraped in v1).
Paywalled/avoid: EPFR (fund flows), some PMIs. Note them; don't pretend coverage.

**Gate:** no instrument enters modelling until its DV flow series is sourced & validated. Order of attack by data richness: **IDN bonds (daily) → IDN/THA/PHL/VNM equity (daily) → MYS bonds (monthly) → FX layer → SGP hub.**

---

## 9. Execution roadmap (phased)

| Phase | Goal | Output |
|---|---|---|
| **P0 Feasibility** | Confirm every DV + driver source per country×instrument | sourcing matrix, go/no-go per cell |
| **P1 Dossier** | Fill WS-D with real numbers (caps, limits, tax, foreign-share) | the ASEAN instrument dossier (Q1–Q4 answered) |
| **P2 Flow spine** | Build the direct foreign-flow DV panel (daily+monthly) | `data/clean/asean/flow_panel.csv` |
| **P3 Drivers** | Build country-specific X + push/pull blocks | `features_asean.csv` |
| **P4 Per-cell models** | Lead-lag IC → elastic-net → trees → shrinkage, with OOS | per country×instrument flow signals + grades |
| **P5 Connection** | Factor + lead-lag + Diebold-Yilmaz | connectedness matrix, ASEAN flow factor, contagion index |
| **P6 Product** | Allocation tilt + early-warning dashboard | the deployable signal |

---

## 10. Open decisions (yours to confirm) & top risks

**Decisions for the principal:**
1. **Output tier** — nowcast / forecast / allocation-tilt / all three? (default: all three, layered)
2. **Singapore** — full model node, or treated only as hub/anchor/risk-thermometer? (default: hub + lighter node)
3. **Corporate bonds & sukuk** — in scope now or govt-only first? (default: govt-LCY first, corp/sukuk P2+)
4. **Hedged vs unhedged** — is LBC's real interest USD-total-return or local-currency? (default: model both, FX bridges)
5. **Frontier VNM bonds** — drop (no foreign channel) or keep as a future-upgrade option? (default: equity+FX only for VNM)

**Top risks to the plan:**
- **Flow data gaps** (PHL/VNM bonds thin; SGP no foreign/local split) → some cells will be price-proxy only; label honestly.
- **Small N per country** → overfitting; mitigated by partial pooling + OOS discipline.
- **Push dominates** → pull may add little OOS; if so, the honest product is a *push-state + cross-sectional-tilt* engine, not a local-fundamentals oracle.
- **Structural breaks** (VNM upgrade, MYR rule changes, GBI-EM/WGBI reweights) → mechanical flow shocks that swamp fundamentals; encode as event features.
- **Uncommitted codebase** — Gravity lives only as working-tree files in the `heuristic-maxwell` worktree; preserve before building.

---

## 11. Why this is better than v1
v1 = one pooled price-proxy, 29 countries, R²≈1–2%, "explains where not when."
ASEAN plan = **measured** flows, **per instrument**, **per country drivers**, **regime-aware**, with a **spillover network** — narrower universe, far richer structure, and a dependent variable that is the actual thing we want rather than a shadow of it. It directly answers all six of your questions and stays honest about where data (and predictability) run out.
