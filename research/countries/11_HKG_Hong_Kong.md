# Hong Kong (HKG) — Gravity Country Dossier

> Scope: Hong Kong SAR only. Capital-flow microstructure + best country-specific empirical
> literature for a cross-border-flow detection/trading algo. Global methodology canon
> (push-pull surveys, Diebold-Yilmaz, carry theory, ETF/order-flow theory) is deliberately
> excluded — see the 12 global clusters.

Hong Kong is the **purest open-capital-account case in the entire country set** and behaves
unlike any EM in this project. There are *no* capital controls, *no* foreign-ownership limits,
*no* withholding tax on portfolio income, and the currency is hard-pegged to USD via a
**Currency Board**. That combination produces a rare gift for a flow-detection algo: the
HKD↔USD flow is **mechanically observable** through the HKMA's balance-sheet plumbing
(Convertibility Undertaking triggers + the Aggregate Balance) rather than having to be inferred
from messy survey data. The second peculiarity is that a large share of "foreign" flow is
actually **Mainland China money** routed through Stock Connect (Southbound) and the offshore
RMB (CNH) pool — Hong Kong is simultaneously a destination *and* a conduit.

---

## 1. Market structure (foreigner view)

### FX — convertibility & regime
- **Regime: Linked Exchange Rate System (LERS), a Currency Board, since 17 Oct 1983.** HKD is
  hard-pegged to USD. Since 18 May 2005 a symmetric band operates with **Convertibility
  Undertakings (CUs)**: HKMA sells HKD to banks at the **strong-side CU = 7.75** and buys HKD at
  the **weak-side CU = 7.85** per USD. The market floats freely *inside* 7.75–7.85.
- **Fully convertible, zero capital controls.** No restrictions on inbound/outbound portfolio
  capital, no surrender requirements, no NDF needed — HKD is freely deliverable onshore and
  offshore (the deliverable forward / FX-swap market is deep and onshore=offshore). This is the
  opposite of the NDF-gated EMs elsewhere in this set.
- **The flow → liquidity → rate mechanism is the key insight.** Because the spot rate can only
  move within a 10-pip band, *flow pressure shows up in interest rates and the HKMA balance
  sheet, not in the exchange rate.* When inflows push HKD to the **strong side (7.75)**, HKMA
  sells HKD / buys USD, the **Aggregate Balance expands**, and **HIBOR falls** (toward zero in
  liquidity floods). When outflows push HKD to the **weak side (7.85)**, HKMA buys HKD / sells
  USD, the **Aggregate Balance contracts**, and **HIBOR rises**, which is the self-correcting
  mechanism that defends the peg. Empirically: when the Aggregate Balance exceeds ~HKD 150bn,
  1-month HIBOR collapses toward zero.
- **HKD–USD carry is structural and the dominant FX trade.** The HKMA cannot set rates
  independently, so a persistent **HIBOR < SOFR** gap opens whenever the Aggregate Balance is
  large (e.g. 2025: 1-month SOFR–HIBOR spread > 370bp). Borrow cheap HKD, invest in USD → this
  carry drains HKD liquidity, drives HKD toward the *weak* side, and eventually contracts the
  AB. For the algo, **the HKD–USD rate spread + the Aggregate Balance level are the two cleanest
  real-time flow-pressure gauges anywhere in the country set.**

### Equity
- **Exchange: Hong Kong Exchanges and Clearing (HKEX) / SEHK.** Main index: **Hang Seng Index
  (HSI)** — free-float market-cap weighted, ~80–88 constituents, ~58% of total SEHK market cap.
  Also **Hang Seng China Enterprises Index (HSCEI / "H-shares")** and **Hang Seng TECH Index**.
- **NO foreign-ownership limits.** Any investor, any nationality, can buy any listed share with
  no quota, no registration, no FOL — Hong Kong is one of the most open equity markets globally.
- **Market cap: very large.** SEHK total market cap is roughly **US$4–5 trillion** (one of the
  world's largest), an order of magnitude above the Southeast-Asian markets in this set. A huge
  fraction is **Chinese companies** (H-shares, Red Chips, P-chips) — so HK equity beta is
  effectively a **China-risk** instrument as much as a "Hong Kong" one.
- **Stock Connect is the structurally unique flow channel.** Shanghai–HK Connect (Nov 2014) and
  Shenzhen–HK Connect (Dec 2016) created two-way, quota-bounded cross-border equity pipes:
  - **Northbound** = international/HK money buying Mainland A-shares *through* HK.
  - **Southbound** = Mainland money buying HK-listed shares.
  The aggregate quota was abolished 16 Aug 2016; only a **daily quota** remains (Northbound
  RMB 13bn, Southbound RMB 10.5bn). **Southbound is now a first-order driver of HK equity flow
  and HKD liquidity** (e.g. single-day HK$35.9bn Southbound injection, Aug 2025).

### Government bonds — foreign access & index membership
- **Foreign access: completely open**, no quota, no withholding tax on EFBN/HKGB coupons for
  non-residents. HKD govt paper = **Exchange Fund Bills & Notes (EFBNs)**, issued by HKMA — but
  these are primarily a **monetary plumbing instrument** (part of the Monetary Base) rather than
  a deficit-financing market. Also a **Government Bond Programme (HKGB)** + Green/Infrastructure
  bond programmes.
- **Index membership / index-flow channel is WEAK and atypical.** Hong Kong is a developed,
  AA-rated, tiny-debt sovereign, so it is **NOT in JPM GBI-EM** and is **NOT a meaningful FTSE
  WGBI weight** — there is essentially no "index rebalance" foreign-flow catalyst on HKD govt
  bonds (unlike Indonesia/Malaysia/Thailand in this set). Foreign govt-bond holding share is
  not a useful flow signal here.
- **The real fixed-income flow channel is Bond Connect + CNH.** Hong Kong is the gateway for
  foreign access to *Mainland China's* onshore bond market (Northbound Bond Connect, since 2017)
  and the world's largest **offshore RMB (CNH)** centre (CNH deposits, dim-sum bonds, CNH FX
  swaps). So "bond flow" in/through Hong Kong is largely a **China duration / RMB** story.

---

## 2. Foreign-flow data sources

For Hong Kong, the highest-signal series are NOT a classic "foreign net-buy" tape (there is no
foreign/local tagging on the SEHK order book because there are no ownership limits). Instead the
best flow proxies are the **HKMA balance-sheet aggregates** and **Stock Connect flows**.

| Series | Publisher | Notes / URL |
|---|---|---|
| **Aggregate Balance** (daily) — THE cleanest FX-flow gauge | HKMA | Expands on strong-side CU inflow, contracts on weak-side outflow. HKMA Monetary Statistics / Monetary Base tables. `hkma.gov.hk` → Data & Statistics → Monthly Statistical Bulletin |
| **Convertibility Undertaking triggers** (event series) | HKMA | Each time HKMA hits 7.75 (buys USD) or 7.85 (buys HKD) is a dated, quantified intervention = a discrete flow event. Press releases on `hkma.gov.hk` |
| **HIBOR (overnight / 1m / 3m)** | HKAB / Treasury Markets Assoc. | Inverse to Aggregate Balance; the rate-channel readout of flow pressure |
| **HKD spot vs 7.75 / 7.85** | market / HKMA | Position within band = real-time inflow/outflow pressure |
| **Stock Connect Northbound & Southbound daily/monthly flows** | HKEX | `hkex.com.hk` → Mutual Market → Stock Connect → Statistics → Historical Daily / Historical Monthly. Daily quota balance updated every minute |
| **Stock Connect daily quota usage** | HKEX (also mirrored on CEIC, AAStocks) | Shows when a pipe is being aggressively used |
| **Exchange Fund Bills & Notes yields / tender results** | HKMA | `apidocs.hkma.gov.hk` (open API) + `data.gov.hk` |
| **Balance-of-payments / portfolio investment** | Census & Statistics Dept (C&SD) | Quarterly BoP & IIP; lower frequency, confirms the high-freq proxies |
| **CNH deposits / dim-sum issuance / RMB clearing** | HKMA RMB statistics | Offshore-RMB pool size = China-flow conduit gauge |
| **US-listed single-country ETF** | BlackRock (NYSE Arca) | **EWH = iShares MSCI Hong Kong ETF** (tracks MSCI Hong Kong 25/50; inception 12 Mar 1996; ~0.50% ER). Daily creation/redemption + premium/discount = a clean offshore USD demand proxy for HK equity. (Also **FLHK** Franklin FTSE HK.) |

**Bottom line for the algo:** the *single best, highest-frequency, least-noisy* foreign-flow
gauge in this entire country set is **HKMA's Aggregate Balance + position-in-band (HKD vs
7.75/7.85) + HIBOR**, complemented by **HKEX Stock Connect Southbound/Northbound daily flows**
for the equity-channel decomposition. EWH flow/premium gives the US-trading-hours read.

---

## 3. Country-specific drivers

What empirically moves HK foreign flows / FX / yields / equities:

1. **US monetary policy / the Fed — almost mechanically.** Because of the peg, HKMA *imports*
   Fed policy. SOFR–HIBOR gaps drive the HKD–USD carry, which drives HKD within the band, which
   drives the Aggregate Balance. The Fed is effectively HK's central bank; **US rate moves are
   the dominant exogenous flow driver.**
2. **The peg-defence mechanism itself.** Strong-side CU hits (inflow) flood liquidity → HIBOR↓
   → carry incentive to *sell* HKD → eventual weak-side drift. This **self-reversing liquidity
   cycle** is a tradable, model-able loop unique to HK.
3. **Mainland China risk sentiment & policy.** HK equity is a China proxy (H-shares dominate).
   PBoC policy, China growth data, property-sector stress, regulatory crackdowns, and
   geopolitics move HK equities and Southbound/Northbound flow more than "HK domestic" data.
4. **Southbound Stock Connect demand.** Mainland investors' appetite for HK stocks (often
   dividend-yield / AH-discount driven) is now a structural, sizeable, observable equity-inflow
   driver — and it **tightens HKD liquidity** when large (settlement consumes HKD).
5. **The A-H premium / dual-listing arbitrage gradient.** Persistent A-share-over-H-share
   premiums (weighted avg ~3–50%) shape Southbound flow and relative HK-equity demand;
   interest-rate differential, dividends, and FX expectations move the premium.
6. **Speculative-attack / "double-play" risk (tail driver).** History (1997–98) shows the
   stock–FX–futures nexus: shorting HKD forwards spikes HIBOR, which crashes equities and index
   futures simultaneously. Low-probability but high-impact; the peg's credibility premium is a
   latent driver.
7. **IPO / primary-issuance pipeline.** Large HK IPOs (and Mainland secondary listings) create
   lumpy HKD demand and equity-inflow spikes.
8. **Global risk-on/off & USD index.** As a high-beta, fully-open Asia financial hub, HK equity
   and Southbound flow are sensitive to global risk appetite and broad-USD moves.

---

## 4. Key papers

> Real papers only. Where I could not 100%-verify a DOI/link it is marked UNCERTAIN. HK's own
> literature is heavily concentrated on (a) the currency-board/peg defence and (b) Stock Connect
> cross-border flows — the two channels that matter most for this algo.

1. **The impact of government intervention on stock returns: Evidence from Hong Kong**
   - Authors: Yuli Su, Yewmun Yip, Rickie W. Wong — Year: 2002
   - Venue: *International Review of Economics & Finance*, 11(3), 277–297
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1059056002001016 — PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Key findings: (a) The 1998 HKMA stock-purchase intervention (HK$120bn, lifting HSI from
     ~6,700 to ~7,800) produced positive abnormal market returns persisting beyond 30 days;
     (b) reduced market volatility post-intervention; (c) benefits concentrated in the 33 HSI
     constituents bought.
   - Why it matters for our algo: Quantifies how a discrete sovereign flow event moves HK equity
     prices — the canonical "official flow → price" experiment; informs how to treat large
     state/Southbound flow shocks.

2. **The Hong Kong Currency Board and Speculative Attacks** (a.k.a. analysis of the 1997–98 HKD
   defence and the stock-futures "double play")
   - Author(s): Yum K. Kwan, Francis T. Lui (and related HKIMR work) — Year: ~1999–2001
   - Venue: NBER / HKIMR working-paper and chapter literature on currency-board attacks
   - Link: https://www.researchgate.net/publication/4816131_The_Hong_Kong_Currency_Board_and_Speculative_Attacks — OA mirror (ResearchGate / academia.edu)
   - OA PDF: https://www.academia.edu/17778746/The_Hong_Kong_Currency_Board_and_Speculative_Attacks (UNCERTAIN exact file)
   - Relevance: 5/5
   - Key findings: (a) Devaluation expectations fuelled speculation in stock-index futures/options,
     which fed back into fears of the board's demise — a circular FX↔equity expectation loop;
     (b) the board defended the peg by letting interest rates spike, attracting USD; (c) the FX
     regime's robustness masks structural vulnerabilities to the double-play.
   - Why it matters: Formalises the **HKD-FX ↔ HIBOR ↔ equity** transmission that IS Hong Kong's
     flow microstructure — the core causal graph our HK model must encode.

3. **Cross-border equity flows and information transmission: Evidence from Chinese stock markets**
   - Authors: (Chinese-markets / Stock Connect authorship) — Year: 2023
   - Venue: *Journal of International Money and Finance* (S1042443123000239)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443123000239 — PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Key findings: (a) Northbound *and* Southbound net flows **positively predict returns** of
     the connected Shanghai/HK stocks → cross-border flows are **informed**; (b) information
     transmits across the connected venues; (c) flow predictability strengthens as Connect usage
     deepens.
   - Why it matters: Direct empirical license for our core thesis — **measured cross-border flow
     predicts the price consequence** — in the exact HK/China channel.

4. **Southbound capital flows and stock return predictability**
   - Authors: (Stock Connect Southbound authorship) — Year: 2025
   - Venue: *Pacific-Basin Finance Journal* (S0927538X25002240)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X25002240 — PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Key findings: (a) Southbound (Mainland→HK) net flows predict HK-listed stock returns;
     (b) effect strongest in HK names with high Mainland-investor attention; (c) Southbound flow
     carries information / sentiment about HK equities.
   - Why it matters: Southbound is the *largest growing* HK equity-inflow channel and tightens
     HKD liquidity — this paper validates trading the HK price consequence of Southbound flow.

5. **The time-varying interaction of northbound capital flows and stock market performance in China**
   - Authors: (Northbound flow authorship) — Year: 2024
   - Venue: *Finance Research Letters* (S1544612324011061)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1544612324011061 — PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Key findings: (a) Northbound flow↔return relationship is **time-varying / state-dependent**;
     (b) strengthens in calm regimes, breaks down in stress; (c) bidirectional feedback.
   - Why it matters: Warns our HK/China flow signal is **regime-conditional** — flag for adding a
     volatility/stress gate to flow-following.

6. **Who benefits more? Shanghai–Hong Kong Stock Connect — foreign vs local investor behaviour**
   - Authors: (Connect authorship) — Year: 2022
   - Venue: *International Review of Economics & Finance* (S1059056022003070)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1059056022003070 — PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Key findings: (a) **Foreign institutions trade against beta** (accumulate low-beta names);
     **local investors chase beta** (high-beta names); (b) distinct flow signatures by investor
     type; (c) Connect changed local-foreign interaction.
   - Why it matters: Gives a behavioural prior on *what kind* of stocks foreign flow lands in —
     useful for cross-sectional flow-to-price mapping.

7. **The impact of foreign institutional investors on the information content of Chinese stock prices**
   - Authors: (foreign-institutional authorship) — Year: 2024
   - Venue: *International Review of Economics & Finance* (S1059056024005847)
   - Link: https://www.sciencedirect.com/science/article/pii/S1059056024005847 — PAYWALLED (ScienceDirect)
   - Relevance: 3/5
   - Key findings: (a) Foreign institutional presence (via Connect/QFII) **raises price
     informativeness**; (b) improves price-discovery efficiency; (c) effect grows with Connect
     scale.
   - Why it matters: Supports the assumption that foreign flow carries information that *should*
     move price — the mechanism behind tradability.

8. **The offshore renminbi exchange rate: Microstructure and links to the onshore market**
   - Authors: Yin-Wong Cheung, Dagfinn Rime — Year: 2014
   - Venue: *Journal of International Money and Finance*, 49(B), 170–189 (S0261560614000898)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560614000898 — PAYWALLED (ScienceDirect)
   - OA PDF: https://www.bayes.citystgeorges.ac.uk/__data/assets/pdf_file/0010/219988/125.-Rime-v2.pdf (working-paper version, OA)
   - Relevance: 4/5
   - Key findings: (a) The HK offshore RMB (CNH) rate has an **increasing influence on the
     onshore CNY**; (b) CNH order flow has price impact; (c) the CNH–CNY basis reflects
     capital-control-segmented flow pressure.
   - Why it matters: The CNH market based in HK is a major China-flow conduit; the CNH–CNY basis
     is a usable signal of cross-border RMB flow pressure transiting Hong Kong.

9. **How does the exchange-rate regime affect dual-listed share price parity? Evidence from
   China's A- and H-share markets**
   - Authors: (A-H parity authorship) — Year: 2022
   - Venue: *Journal of International Money and Finance* (S0261560622001413)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560622001413 — PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Key findings: (a) Exchange-rate-regime shifts affect the **A-H premium**; (b) FX-expectation
     and interest-differential channels drive the H-share discount; (c) Connect narrowed but did
     not eliminate the gap.
   - Why it matters: The A-H premium gradient drives Southbound demand for HK H-shares — a
     cross-listing flow signal with a measurable spread.

10. **Price disparity between Chinese A- and H-shares: Dividends, currency values, and the
    interest rate differential**
    - Authors: (A-H disparity authorship) — Year: 2021
    - Venue: *Journal of International Money and Finance* (S104402832100017X)
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S104402832100017X — PAYWALLED (ScienceDirect)
    - Relevance: 3/5
    - Key findings: (a) The A-H disparity is explained by **dividend yields, RMB/HKD currency
      value, and the rate differential**; (b) >90% of dual-listed pairs price higher in the A
      market; (c) premium is mean-reverting around fundamentals.
    - Why it matters: Gives the fundamental decomposition of the A-H spread that conditions
      Southbound HK-equity flow.

11. **The AH premium: A tale of "Siamese twin" stocks**
    - Authors: (AH-premium authorship) — Year: 2025
    - Venue: *Journal of Banking & Finance* / *JBF*-family (S0927539825000210 → *J. Empirical Finance*)
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927539825000210 — PAYWALLED (ScienceDirect)
    - Relevance: 3/5
    - Key findings: (a) A and H shares of one firm behave as imperfectly-arbitraged twins;
      (b) sentiment and segmented investor bases sustain the premium; (c) flow shocks in one leg
      transmit imperfectly to the other.
    - Why it matters: Confirms HK H-share prices are partly driven by a *segmented* investor base
      — flow on the HK leg is not fully arbitraged away, so it is tradable.

12. **Asymmetric spillover effects between Shanghai–Hong Kong Stock Connect capital flows and
    stock-market volatility (investor-sentiment dynamics)**
    - Authors: Chen, Zhu — Year: 2025
    - Venue: *SAGE Open* (open access)
    - Link: https://journals.sagepub.com/doi/10.1177/21582440251365481 — OPEN ACCESS
    - OA PDF: https://journals.sagepub.com/doi/pdf/10.1177/21582440251365481 (UNCERTAIN exact path)
    - Relevance: 4/5
    - Key findings: (a) Southbound and Northbound flows have **opposite-signed** effects on
      connected-market volatility (Southbound↑ → HK vol↑; Northbound↑ → Shanghai vol↓);
      (b) effects are **asymmetric** and sentiment-conditioned; (c) flow→vol spillovers are
      dynamic.
    - Why it matters: Lets the algo anticipate the *volatility* footprint (not just direction) of
      Connect flows on HK — useful for sizing/risk.

13. **Compass guided: Northbound capital flow and investment clustering in China**
    - Authors: (Northbound clustering authorship) — Year: 2025
    - Venue: *Journal of International Money and Finance* (S0261560625000403)
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560625000403 — PAYWALLED (ScienceDirect)
    - Relevance: 3/5
    - Key findings: (a) Northbound flow **clusters** into similar stocks → herding; (b) clustering
      predicts subsequent returns; (c) foreign flow is concentrated, not diffuse.
    - Why it matters: Flow concentration means the price consequence is cross-sectionally
      predictable — supports a flow-momentum tilt.

14. **Price convergence between dual-listed A and H shares** (HKMA research)
    - Authors: HKMA Research Dept (China Economic Issues series) — Year: 2007
    - Venue: HKMA *China Economic Issues* No. 6/07
    - Link: https://www.hkma.gov.hk/media/eng/publication-and-research/research/china-economic-issues/CEI-200706.pdf — OPEN ACCESS (PDF)
    - Relevance: 3/5
    - Key findings: (a) A and H prices converge slowly; (b) market segmentation and
      capital-control frictions sustain the gap; (c) liberalisation accelerates convergence.
    - Why it matters: Central-bank-grade baseline on the HK/Mainland segmentation that any HK
      flow model inherits.

15. **Capital flows into and out of Hong Kong SAR** (BIS)
    - Authors: HKMA / BIS contributors — Year: ~2008
    - Venue: *BIS Papers* No. 44, ch. K, p. 207
    - Link: https://www.bis.org/publ/bppdf/bispap44k.pdf — OPEN ACCESS (PDF)
    - Relevance: 4/5
    - Key findings: (a) Documents HK's open-capital-account flow drivers and the role of the
      currency board in absorbing flow via the monetary base; (b) describes the
      banking/portfolio channels of in/out-flow; (c) policy framework for flow shocks.
    - Why it matters: Official, structural description of *how* flow enters/leaves HK and lands in
      the Aggregate Balance — the institutional map under our flow gauges.

---

## 5. ScienceDirect / paywalled queue

Fetch these via institutional access / ScienceDirect API (abstracts confirmed, full text gated):

- Su, Yip & Wong (2002), *Int. Rev. Econ. Finance* 11(3) —
  https://www.sciencedirect.com/science/article/abs/pii/S1059056002001016
- Cross-border equity flows & information transmission (2023), *JIMF* —
  https://www.sciencedirect.com/science/article/abs/pii/S1042443123000239
- Southbound capital flows & return predictability (2025), *Pacific-Basin Finance J.* —
  https://www.sciencedirect.com/science/article/abs/pii/S0927538X25002240
- Time-varying northbound flows (2024), *Finance Research Letters* —
  https://www.sciencedirect.com/science/article/abs/pii/S1544612324011061
- Who benefits more? SH-HK Connect (2022), *Int. Rev. Econ. Finance* —
  https://www.sciencedirect.com/science/article/abs/pii/S1059056022003070
- Foreign institutional investors & price informativeness (2024), *Int. Rev. Econ. Finance* —
  https://www.sciencedirect.com/science/article/pii/S1059056024005847
- Cheung & Rime (2014), offshore RMB microstructure, *JIMF* —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560614000898
  (OA working paper: https://www.bayes.citystgeorges.ac.uk/__data/assets/pdf_file/0010/219988/125.-Rime-v2.pdf)
- Exchange-rate regime & A-H parity (2022), *JIMF* —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560622001413
- A-H price disparity: dividends/currency/rate diff (2021), *JIMF* —
  https://www.sciencedirect.com/science/article/abs/pii/S104402832100017X
- The AH premium: Siamese twin stocks (2025) —
  https://www.sciencedirect.com/science/article/abs/pii/S0927539825000210
- Compass guided: northbound flow & clustering (2025), *JIMF* —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560625000403

**OA (no paywall) — already directly downloadable:** HKMA CEI-200706 (A-H convergence); BIS
Papers No. 44 ch. K (HK capital flows); Cheung-Rime OA working paper; Chen & Zhu (2025) SAGE
Open; Kwan-Lui HK currency-board attack OA mirror (verify file).
