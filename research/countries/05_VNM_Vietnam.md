# Vietnam (VNM) — Gravity Country Dossier

> Scope: Vietnam-only capital-flow microstructure + best country-specific empirical literature.
> For an algo that detects cross-border portfolio flows and trades the price consequence (FX, equity, bonds).
> Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF-arb, order-flow) is deliberately excluded — see global clusters.

---

## 1. Market structure (foreigner view)

### FX — VND / "managed float" with a wide band, partial convertibility, offshore NDF
- **Regime:** Managed float ("stabilized arrangement" per IMF). The **State Bank of Vietnam (SBV)** publishes a **daily central reference rate** (set against a basket dominated by USD) and allows the spot USD/VND to trade within a band around it.
- **Band:** Widened from **±3% to ±5%** of the central rate, effective **17 Oct 2022** (Central Banking). This is one of the wider EM bands but the SBV actively manages within it — in practice the dong is a near-crawling soft peg with episodic step depreciations.
- **Intervention:** SBV intervenes heavily; e.g. it sold ~**$1.5bn** in spot reserves to defend the dong (MBS broker estimate, 2024). The US Treasury has historically flagged Vietnam for FX management (USTR Section 301 currency report, 2021).
- **Convertibility:** The VND is **NOT fully convertible**; current-account transactions are largely open but **capital-account flows are controlled**. Portfolio inflows/outflows must route through a **registered Indirect Investment Capital Account (IICA)** at a licensed Vietnamese bank — all foreign-investor securities money in/out flows through this account (capital-control choke point + a measurable flow gate).
- **Offshore market:** A **VND non-deliverable forward (NDF)** market exists offshore but is **thin** relative to CNY/IDR/INR (IMF WP/20/179 lists VND among Asia's smaller NDF currencies). Onshore deliverable forwards are available to registered investors but tenor/size constrained. There is no deep, freely accessible offshore VND hedging venue — a material friction for foreign bond/equity hedging.

### Equity — VN-Index, foreign ownership limits (FOLs), ~US$208bn HOSE cap
- **Main board / index:** **Ho Chi Minh Stock Exchange (HOSE)**, benchmark **VN-Index** (plus large-cap **VN30**). Second board: **Hanoi Stock Exchange (HNX)**; **UPCoM** for unlisted public companies.
- **Market cap:** Combined listed market cap ≈ **US$288bn at end-2024 (~63% of GDP)**, of which **HOSE ≈ US$208bn** (IMF 2024 country report).
- **Foreign Ownership Limits (FOLs):** Default cap historically **49%** for most listed firms; **30%** for banks; sector-restricted firms lower (sometimes "conditional" sectors). Firms could previously self-set a lower FOL. **Decree 245/2025/ND-CP (11 Sep 2025)** removed the right to set sub-legal FOLs and mandated public disclosure of the maximum allowable ratio. When a stock's "foreign room" is full, foreigners must buy at a premium offshore or via swaps — **the foreign-room gauge is itself a real-time flow-pressure signal**.
- **Pre-funding removed:** **Circular 68/2024/TT-BTC** (effective **Nov 2024**) introduced a **non-prefunding (NPF)** model letting foreign institutions place orders without 100% upfront cash — a key access reform for the FTSE upgrade.
- **Index reclassification:** Currently **FTSE Frontier**; FTSE Russell announced (Oct 2025) **reclassification to Secondary Emerging**, effective **~21 Sep 2026** (interim review Mar 2026), phased in tranches. **MSCI still classifies Vietnam as Frontier** (largest weight in MSCI Frontier Markets). The FTSE upgrade is a discrete, datable passive-inflow catalyst (~US$1–1.5bn estimated mechanical inflow) — directly tradeable for the algo.

### Government bonds — domestic-only, essentially zero foreign holding, not index-eligible
- **Foreign holding share:** **Virtually negligible** — "almost no participation by foreign investors or mutual funds" in the VGB market (IMF 2024). The market is dominated by **Vietnam Social Security (VSS, ~40% of outstanding)** and **domestic banks (~40%)**; all other holders <1% combined.
- **Index membership:** **NOT in JPM GBI-EM, NOT in FTSE WGBI, NOT in Bloomberg Global Agg-EM.** No local-currency sovereign index membership. Foreign access is legally permitted (via IICA) but practically deterred by illiquid secondary market, no offshore hedging, and capital controls.
- **Publisher of bond data:** Issuance/auctions via **HNX**; secondary-market & ownership stats via **VBMA (Vietnam Bond Market Association)** monthly reports and **AsianBondsOnline (ADB)**.
- **Implication for algo:** The **bond leg is essentially dead for cross-border flow detection in VNM** — foreign sovereign flow ≈ 0. Flow signal lives almost entirely in **equity foreign net-buy and the FX/NDF basis**.

---

## 2. Foreign-flow data sources

| Series | Publisher | Granularity | Notes / URL |
|---|---|---|---|
| **Foreign net buy/sell, equities (HOSE/HNX)** | **HOSE / HNX** official statistics | **Daily** (per-stock + market total) | The canonical foreign-flow series. HOSE publishes daily foreign buy/sell value & volume. Mirrored by data vendors. |
| Foreign net-buy (aggregated, clean) | **Vietstock**, **CafeF**, **FireAnt**, **cophieu68**, **SSI/VNDirect** | Daily | Local terminals/portals republish HOSE foreign-room & net-buy; FireAnt/Vietstock have per-stock "foreign room" gauges. |
| **Foreign "room" remaining (FOL headroom)** | HOSE / broker terminals (SSI, VNDirect, HSC) | Real-time/daily | Tells you when a stock is "full" — premium/discount on foreign demand. |
| Registered portfolio-flow / IICA stats | **State Bank of Vietnam (SBV)** balance-of-payments | Quarterly | Official BoP portfolio-investment line; lagged, low-frequency. |
| Government-bond holdings | **HNX** (issuance), **VBMA** (vbma.org.vn monthly reports), **AsianBondsOnline (ADB)** | Monthly | Foreign share ≈ negligible; mostly useful to confirm "no foreign bond flow." |
| FX central rate & band | **State Bank of Vietnam (sbv.gov.vn)** | Daily | Daily central reference rate + ±5% band. |
| **US-listed proxy ETF** | **VanEck Vietnam ETF — ticker `VNM` (NYSE Arca)** | Daily (US hours) | **The key offshore real-time proxy.** Launched Aug 2009, ≈US$0.6bn AUM, tracks MarketVector Vietnam Local Index (MVVNMLTR). Creation/redemption + premium/discount to NAV is a leading offshore signal for foreign appetite into VNM equities. Secondary US-listed: **`VNAM` (Global X MSCI Vietnam ETF)**. |

**Best single flow source for the algo:** **HOSE daily foreign net-buy value** (deepest, highest-frequency, directly maps to price impact), cross-validated against **VanEck `VNM` ETF flow/premium** as the offshore-hours leading indicator.

---

## 3. Country-specific drivers

What empirically moves Vietnam foreign flows / FX / yields / equities (Vietnam-specific evidence):

1. **Positive-feedback / momentum foreign trading.** Vietnamese foreign investors are documented **positive-feedback traders** (Vo 2017, IRFA): they chase recent returns. Foreign net-buy is therefore *autocorrelated and trend-following* — exploitable persistence for a flow-momentum algo.
2. **Foreign-led herding.** Foreigners herd aggressively into stocks they net-buy (across all liquidity/regimes); domestic investors **herd toward foreign investors** (mimicry). Foreign buying is amplified, not dampened, by local follow-through → larger, more persistent price impact per dollar of flow.
3. **FOL "foreign room" mechanics.** When desirable blue-chips hit the foreign-ownership cap, marginal foreign demand spills into off-market premia/swap deals; room-reopening events (insider sells, FOL hikes) trigger inflow bursts. Foreign-room headroom is a structural throttle on observed flow.
4. **Index-reclassification catalysts.** The **FTSE Frontier→Secondary EM upgrade (effective ~Sep 2026)** is a discrete passive-inflow event; MSCI Frontier status means VNM is the dominant MSCI Frontier weight, so **MSCI Frontier rebalances** move VNM mechanically. These are datable, front-runnable flow shocks.
5. **Fed / USD / rate-differential pressure.** Widening US–VN rate differentials drive **capital-outflow + dong-depreciation pressure**; SBV often shadows Fed hikes and sells reserves to defend the band. 2025–26 saw record foreign equity **net selling (~US$4.6bn in 2025)** coinciding with dong weakness — a strong FX↔equity-flow co-movement the algo can exploit.
6. **Exchange-rate & inflation deterrence of FPI.** Firm-level FPI studies find **VND volatility and inflation deter** foreign portfolio investment, while **dividend payout, size, profitability, existing foreign ownership** attract it (lagged FPI = momentum).
7. **Information-asymmetry tilt.** Foreigners favor large, liquid, well-governed firms and **avoid information-opaque firms** (domestic informational advantage). Flow concentrates in VN30 names — so the tradeable price-consequence is concentrated in large caps.
8. **Capital-control gate (IICA).** All foreign portfolio money funnels through registered indirect-investment accounts; this both *delays* and *batches* flows and makes the BoP portfolio line a (lagged) confirmation series.

---

## 4. Key papers

> Relevance is for *our flow-detection/trading algo* specifically.

**1. Trading of foreign investors and stock returns in an emerging market — Evidence from Vietnam**
- Authors: Xuan Vinh Vo · Year: 2017 · Venue: *International Review of Financial Analysis* 52, 88–93
- Link: https://www.sciencedirect.com/science/article/abs/pii/S1057521917300698 · OA-PDF: PAYWALLED (ScienceDirect)
- Relevance: **5/5**
- Key findings: (a) Foreign investors are **positive-feedback (momentum) traders** on HOSE (2006–2015 daily series); (b) evidence of **timing ability** in their trades; (c) foreign trading volume relates dynamically to market returns.
- Why it matters: This is the *core* result — foreign flow is trend-following and predictive, which validates a flow-momentum signal as the algo's spine.

**2. Foreign Investor Trading and Herding Behavior in Vietnam Stock Market**
- Authors: (FTU authors) · Year: ~2017 · Venue: *Journal of International Economics and Management* (FTU)
- Link: https://jiem.ftu.edu.vn/index.php/jiem/article/view/162 · OA-PDF: likely OA (FTU journal) — mark UNCERTAIN
- Relevance: **5/5**
- Key findings: Stocks foreigners **net-buy are herded aggressively across all liquidity levels and regimes**; net-sell stocks herded mainly on up-days in liquid names; foreign buying in rising markets reflects momentum and **worsens herding**.
- Why it matters: Quantifies that foreign net-buy → amplified, persistent price impact — the very "price consequence" the algo trades.

**3. Herding Behavior: Do Domestic Investors Herd Toward Foreign Investors in Vietnam?**
- Authors: (Vietnamese authors) · Year: 2022 · Venue: *Journal of Asian Finance, Economics and Business* (JAFEB)
- Link: https://koreascience.kr/article/JAKO202230641623925.do · OA-PDF: OA (KoreaScience/JAFEB)
- Relevance: **4/5**
- Key findings: Domestic investors **mimic / herd toward foreign investors**; the follow-through amplifies foreign-driven moves.
- Why it matters: Explains why foreign flow has *outsized* multiplier impact in VNM — local mimicry extends the move, lengthening the algo's holding window.

**4. Foreign ownership and stock return volatility — Evidence from Vietnam**
- Authors: Xuan Vinh Vo · Year: 2015 · Venue: *Journal of Multinational Financial Management* 30, 101–109
- Link: https://ideas.repec.org/a/eee/mulfin/v30y2015icp101-109.html · OA-PDF: PAYWALLED (ScienceDirect S1042444X15000225)
- Relevance: **4/5**
- Key findings: Higher **foreign ownership reduces firm-level return volatility** (2006–2012 HOSE panel) — a stabilizing role.
- Why it matters: Tells the algo that the *stock* of foreign ownership dampens vol, while *flow* drives directional moves — separates regime (level) from signal (change).

**5. Foreign ownership in emerging stock markets**
- Authors: Jonathan A. Batten · Xuan Vinh Vo · Year: 2015 · Venue: *Journal of Multinational Financial Management* 32–33, 15–24
- Link: https://ideas.repec.org/a/eee/mulfin/ (Batten-Vo 2015) · OA-PDF: PAYWALLED (ScienceDirect)
- Relevance: **4/5**
- Key findings: Identifies firm characteristics that attract foreign ownership in Vietnam — **size, liquidity, profitability, dividend payout**; foreigners tilt to large/liquid names.
- Why it matters: Defines *where* foreign flow concentrates (VN30 large caps) — narrows the algo's tradeable universe.

**6. Foreign Investors and Stock Price Crash Risk: Evidence from Vietnam**
- Authors: Xuan Vinh Vo · Year: 2020 · Venue: *International Review of Finance* 20(4), 993–1004
- Link: https://onlinelibrary.wiley.com/doi/abs/10.1111/irfi.12248 · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3222096 · OA-PDF: SSRN may host preprint — mark UNCERTAIN
- Relevance: **3/5**
- Key findings: Foreign ownership is **positively associated with future crash risk** (HOSE 2007–2015) — information-asymmetry channel.
- Why it matters: Tail-risk flag — heavy foreign positioning raises downside-gap probability; useful for the algo's risk/stop layer.

**7. Do foreign investors improve stock price informativeness in emerging equity markets? Evidence from Vietnam**
- Authors: Xuan Vinh Vo · Year: 2017 · Venue: *Research in International Business and Finance* (ScienceDirect S0275531917303021)
- Link: https://www.sciencedirect.com/science/article/abs/pii/S0275531917303021 · OA-PDF: PAYWALLED
- Relevance: **3/5**
- Key findings: Foreign investors **increase price informativeness** (more firm-specific information impounded).
- Why it matters: Implies foreign flow carries information → its price impact is partly permanent, not pure pressure; informs mean-reversion vs drift modeling.

**8. Trading of foreign investors and stock returns (Finance Research Letters / FINANA replication set)**
- Authors: Xuan Vinh Vo · Year: 2017 · Venue: *Finance Research Letters* / RePEc finana v52
- Link: https://ideas.repec.org/a/eee/finana/v52y2017icp88-93.html · OA-PDF: PAYWALLED
- Relevance: **4/5** (same dataset as #1; RePEc handle)
- Key findings: Confirms positive-feedback trading and timing ability (companion record to #1).
- Why it matters: Cross-citation anchor for #1; use for replication of the momentum result.

**9. The Impact of Foreign Investor Trading Activity on Vietnamese Stock Market**
- Authors: (Vietnamese authors) · Year: ~2016 · Venue: working paper / ResearchGate
- Link: https://www.researchgate.net/publication/312482556 · OA-PDF: likely OA (ResearchGate) — mark UNCERTAIN
- Relevance: **3/5**
- Key findings: Foreign trading activity has measurable contemporaneous and lagged impact on VN-Index returns.
- Why it matters: Adds index-level (not just firm-level) flow→return evidence — supports a market-level flow signal.

**10. The Impact of Foreign Investors' Abnormal Trading on Abnormal Returns of Banking Sector Stocks: Vietnam**
- Authors: (Vietnamese authors) · Year: ~2022 · Venue: *International Journal of Business and Society* (UNIMAS)
- Link: https://publisher.unimas.my/ojs/index.php/IJBS/article/view/9543 · OA-PDF: OA (UNIMAS OJS)
- Relevance: **3/5**
- Key findings: Foreign **abnormal trading drives abnormal returns** specifically in bank stocks (the FOL-capped 30% sector).
- Why it matters: Sector-specific flow→return mapping for banks, where the 30% FOL makes foreign room especially binding.

**11. Foreign ownership and stock market liquidity — evidence from Vietnam**
- Authors: (Vietnamese authors) · Year: 2016 · Venue: *Afro-Asian J. of Finance and Accounting* 6(1), 1–11
- Link: https://ideas.repec.org/a/ids/afasfa/v6y2016i1p1-11.html · OA-PDF: PAYWALLED (Inderscience)
- Relevance: **3/5**
- Key findings: Foreign ownership relates to **stock liquidity** (depth/spreads) on HOSE.
- Why it matters: Liquidity is the transmission channel for flow→price; tells the algo where foreign flow can actually be executed without slippage.

**12. International financial integration: Stock return linkages and volatility transmission between Vietnam and advanced countries**
- Authors: (Vietnamese authors) · Year: 2018 · Venue: *Emerging Markets Review* 36, 19–27
- Link: https://ideas.repec.org/a/eee/ememar/v36y2018icp19-27.html · OA-PDF: PAYWALLED (ScienceDirect S1566014117302935)
- Relevance: **3/5**
- Key findings: Documents **return linkage and volatility transmission** from advanced markets into Vietnam — i.e. external (push) shocks propagate to VN-Index.
- Why it matters: Confirms the external-shock channel (Fed/global risk) that co-moves with foreign flow — the algo's global-conditioning input.

**13. Spillover effects of US monetary policy on emerging markets amidst uncertainty (Vietnam-inclusive EM panel)**
- Authors: (IMF-affiliated) · Year: 2024 · Venue: *Journal of International Money and Finance* (ScienceDirect S1042443124000222)
- Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443124000222 · OA-PDF: PAYWALLED
- Relevance: **2/5** (panel, not Vietnam-only)
- Key findings: US monetary-policy shocks transmit to EM via financial flows; effects amplified under uncertainty.
- Why it matters: Macro conditioner for the Fed→VND→equity-flow channel; supports gating the algo on US rate/USD regime.

**14. Vietnam's Government Bond Market — State of the Market and Options for Development**
- Authors: IMF staff · Year: 2024 · Venue: *IMF Staff Country Report* 2024/307 (Selected Issues)
- Link: https://www.elibrary.imf.org/view/journals/002/2024/307/article-A003-en.xml · OA-PDF: PAYWALLED (IMF eLibrary 403)
- Relevance: **4/5** (market-structure ground truth, not a flow study)
- Key findings: VGB market **small/illiquid; near-zero foreign participation**; VSS ~40% + banks ~40% of outstanding; not index-eligible.
- Why it matters: Confirms the **bond leg is inert for cross-border flow** in VNM — algo should weight equity+FX, not sovereigns.

**15. Integrated Policy Framework applied to Vietnam (FX/capital-flow policy)**
- Authors: IMF staff · Year: 2024 · Venue: *IMF Staff Country Report* 2024/307 (Selected Issues, art. A002)
- Link: https://www.elibrary.imf.org/view/journals/002/2024/307/article-A002-en.xml · OA-PDF: PAYWALLED
- Relevance: **3/5**
- Key findings: Characterizes SBV's managed-float + FXI + capital-flow-management toolkit; rationale for shadowing the Fed and intervening to hold the band.
- Why it matters: Explains the policy reaction function that *caps* dong moves — the algo should expect SBV intervention to truncate FX trends near band edges.

---

## 5. ScienceDirect / paywalled queue

Papers to pull full-text via institutional/ScienceDirect/publisher access (PDF not openly available):

1. Vo (2017) — *Trading of foreign investors and stock returns…* — IRFA 52, 88–93 — ScienceDirect **S1057521917300698**
2. Vo (2015) — *Foreign ownership and stock return volatility…* — JMFM 30, 101–109 — ScienceDirect **S1042444X15000225**
3. Batten & Vo (2015) — *Foreign ownership in emerging stock markets* — JMFM 32–33, 15–24 — ScienceDirect (JMFM)
4. Vo (2020) — *Foreign Investors and Stock Price Crash Risk* — Int. Rev. of Finance 20(4) — Wiley **10.1111/irfi.12248** (try SSRN 3222096 for preprint)
5. Vo (2017) — *Do foreign investors improve stock price informativeness?* — Res. in Int. Business & Finance — ScienceDirect **S0275531917303021**
6. (2018) — *International financial integration… Vietnam & advanced countries* — Emerging Markets Review 36 — ScienceDirect **S1566014117302935**
7. (2016) — *Foreign ownership and stock market liquidity… Vietnam* — Afro-Asian J. Fin & Acc 6(1) — Inderscience
8. (2024) — *Spillover effects of US monetary policy on EM amidst uncertainty* — JIMF — ScienceDirect **S1042443124000222**
9. IMF (2024) — *Vietnam Government Bond Market* — IMF Staff Country Report 2024/307 art. A003 — IMF eLibrary (403, use IMF PDF mirror)
10. IMF (2024) — *Integrated Policy Framework applied to Vietnam* — IMF SCR 2024/307 art. A002 — IMF eLibrary

**Likely-OA (try first, no paywall):**
- JIEM/FTU "Foreign Investor Trading and Herding…" (jiem.ftu.edu.vn/article/view/162)
- JAFEB "Do Domestic Investors Herd Toward Foreign Investors…" (koreascience.kr JAKO202230641623925)
- IJBS/UNIMAS "Foreign Investors' Abnormal Trading… Banking Sector" (publisher.unimas.my … /9543)
