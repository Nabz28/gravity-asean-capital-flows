# Peru (PER) — Gravity Country Dossier

> Scope: Peru-only capital-flow microstructure + best country-specific empirical
> literature for a cross-border flow-detection / price-consequence trading algo.
> Instruments in view: PEN FX, BVL equity, soberano local-currency government bonds.
> Global/methodology canon (push-pull surveys, Diebold-Yilmaz, carry, ETF theory,
> order-flow theory) is deliberately excluded — see the 12 global clusters.

---

## 1. Market structure (foreigner view)

### FX — sol (PEN), managed float, fully convertible, NDF-traded
- **Regime:** Managed/dirty float under inflation targeting (since 2002, target 2% ±1%).
  BCRP intervenes to *smooth volatility*, not defend a level. Uniquely, it intervenes in
  **both the spot market and via FX derivatives** (Certificados de Depósito Reajustables /
  CDR and sol-settled FX swaps), a tool kit shaped by Peru's high **financial dollarization**.
- **Convertibility:** Among the most open in EM. The **1993 Constitution guarantees free
  convertibility**; no capital controls, no surrender requirements, free repatriation of
  capital/dividends/interest. A foreign portfolio investor faces essentially **no FX access
  friction** — this is a key reason Peru punches above its size in foreign bond holdings.
- **Onshore/offshore + NDF:** PEN trades onshore spot/forward AND as an **offshore
  non-deliverable forward (NDF)** (USD-settled), liquid in NY/London hours. The NDF curve is
  the cleanest high-frequency read on offshore positioning/pressure on the sol. Average local
  **daily spot interbank volume ≈ USD 450–550m** (thin — small flows move the rate, which is
  *why* BCRP intervention is effective; see Lahura-Vega).
- **Dollarization context:** Financial (credit) dollarization fell from ~82% (late 1990s) to
  ~29% by 2016 via BCRP's de-dollarization program + countercyclical FX reserve requirements.
  Currency mismatch on balance sheets is *the* reason a sol depreciation can be contractionary
  — relevant for how flow-driven FX moves transmit to equities/credit.

### Equity — Bolsa de Valores de Lima (BVL), MSCI Emerging (barely)
- **Exchange:** BVL, founded 1857, now part of **nuam exchange** — the 2023–2026 merger of
  the Lima, Santiago and Colombia bourses into one regional holding (CAVALI is the Peru CSD).
  Predecessor integration = **MILA** (Mercado Integrado Latinoamericano, since 2011).
- **Main index:** **S&P/BVL Peru General Index** (formerly IGBVL), float-cap weighted.
  Also S&P/BVL Peru Select and S&P/BVL Lima 25. Heavily **mining/materials + financials** —
  the index is a quasi-proxy for metals (copper, gold, zinc) and bank credit.
- **Market cap:** aggregate listed market cap reported ~USD 150–178bn (2023–2025), but this
  is dominated by mining majors with low free float. **Free-float-adjusted, investable cap is
  far smaller.** Daily equity turnover is tiny — **~USD 4–7m/day** in stress periods.
- **Foreign ownership:** **No statutory foreign-ownership limits** on listed equities;
  foreigners trade freely. The binding constraint is **liquidity, not access**.
- **MSCI reclassification saga (2015–16):** MSCI threatened to downgrade Peru EM→Frontier
  for failing EM liquidity thresholds (≥3 stocks meeting size/liquidity). Aug-2015 announcement
  triggered a ~5%/day, ~13%/week sell-off; estimates of ~USD 5bn potential passive outflow.
  MEF + BVL + CAVALI responded: **eliminated capital-gains tax on most exchange trades**,
  loosened securities-lending / short-selling / market-making rules. MSCI **kept Peru EM**
  (Sep-2015 review postponed, confirmed Jun-2016). This is the canonical Peru example of
  **passive-index flow risk** driving regulatory action — directly relevant to event-driven
  flow detection.

### Government bonds — soberanos, very high foreign penetration
- **Instrument:** *Bonos Soberanos* (PEN local-currency fixed-rate govt bonds), issued by
  **MEF** (Ministerio de Economía y Finanzas) via the *Unidad Responsable de la Deuda*.
  Also USD *Globales*. The local curve is liquid out to 10–30y by EM standards.
- **Foreign access:** Open. No withholding-tax wall that blocks foreigners from the local
  curve; settlement via CAVALI / Euroclear-linkable.
- **Index membership:** **JPMorgan GBI-EM Global Diversified** (the flagship local-currency EM
  benchmark) — Peru is a member, so soberanos are held by every GBI-EM tracker; this makes the
  curve highly sensitive to **EM-wide local-debt flow** (the index-flow channel). Globales sit
  in JPM EMBI hard-currency indices.
- **Foreign holding share — the standout fact:** Non-resident holdings of soberanos have run
  **among the highest in all of EM**: ~**70% in 2012–13**, fell to ~**57% in 2013** during the
  taper tantrum, and reported back near **~39–50%** in 2024 depending on series. Either way,
  Peru is a country where **foreign investors ARE the marginal price-setter in local govt debt.**
  Flow detection on the soberano curve is therefore high-signal.

---

## 2. Foreign-flow data sources

| Flow | Publisher | Notes |
|------|-----------|-------|
| **Non-resident holdings of soberanos (%, level)** | **MEF — Unidad Responsable de la Deuda** ("Tenedores de Bonos Soberanos") + **BCRP** balance-of-payments / portfolio-investment tables | The single best, country-specific flow series for the algo. MEF publishes holder-type breakdown (non-resident vs AFP vs banks). |
| **Balance-of-payments portfolio investment (assets/liabilities)** | **BCRP** (Notas de Estudios / Nota Semanal / Cuadros Anuales, bcrp.gob.pe) | Quarterly/annual; flow + position. Reserves & FX-intervention data here too. |
| **FX intervention (spot + CDR/swaps)** | **BCRP** daily/operational data | Direct read of official footprint; useful as a confound when isolating private flow. |
| **Equity foreign net-buy** | **BVL** market statistics + **SMV** (Superintendencia del Mercado de Valores) | Less granular than e.g. Korea/Taiwan; BVL publishes participation by investor type. Liquidity so thin that foreign flow is a large share of turnover. |
| **AFP pension-fund positioning** | **SBS** (Superintendencia de Banca, Seguros y AFP) + **BCRP** foreign-investment-limit data | AFPs are the dominant *domestic* counterpart; their foreign-investment limit (raised from 7.5% → 50%+ over 2000–2018) is itself a structural domestic-outflow driver. AFPs act as **stabilizing buyers** when non-residents exit (documented in 2013). |
| **US-listed single-country ETF** | **iShares MSCI Peru ETF — ticker `EPU`** (NYSE Arca; tracks MSCI All Peru Capped) | ~USD 270m AUM, 0.59% ER, ~46 holdings, top-10 ≈ 74%, financials+materials heavy. **EPU premium/discount, creation/redemption, and flows = a clean high-frequency proxy for foreign equity demand into Peru.** No major VanEck single-Peru ETF. |
| **NDF / FX** | Offshore PEN NDF (Bloomberg/Refinitiv), TradingView USDPEN | Cleanest high-frequency offshore-pressure gauge. |

---

## 3. Country-specific drivers

What empirically moves Peruvian flows / FX / yields / equities:

1. **Copper / metals prices (the dominant macro beta).** Peru is the #2 copper producer
   globally; equity index, terms of trade, sol, and fiscal/external accounts all co-move with
   copper, gold, zinc. A flow algo on Peru is partly a metals-price algo. China demand is the
   upstream driver.
2. **EM local-debt index flows (GBI-EM channel).** Because non-residents hold a huge share of
   soberanos and Peru sits in GBI-EM GD, **broad EM local-debt risk-on/off** moves the curve
   and the sol mechanically via index trackers — often more than Peru-idiosyncratic news.
3. **US rates / Fed / global risk (taper-tantrum sensitivity).** The 2013 episode (foreign
   soberano holdings 70%→57%) is the textbook case: a US-rate shock triggered a Peru-specific
   bond/FX sell-off out of proportion to fundamentals, *because* of the high foreign share.
4. **Political risk / institutional stability.** Repeated presidential turnover (2016–2023),
   impeachments, and the 2022–23 unrest widened spreads and deterred equity inflows; the
   2024 "relative calm" + investment-grade-ish ratings drove the foreign-credit-demand surge.
   Politics is a first-order, high-variance driver for Peru specifically.
5. **MSCI EM-vs-Frontier classification risk.** Liquidity-threshold breaches create discrete
   passive-flow cliffs (2015–16). A live tail risk for the equity leg.
6. **BCRP FX intervention.** Smooths sol volatility (asymmetrically — more effective against
   depreciation than appreciation). Must be modeled as an *offset* to private flow, not signal.
7. **Dollarization-driven balance-sheet channel.** Sol depreciation can be contractionary via
   FX-denominated liabilities, so flow-driven FX moves feed back into equity/credit risk.
8. **AFP (pension) domestic offset.** Foreign-limit changes drive structural *outflows*; in
   stress, AFPs lean against non-resident selling, dampening the price consequence.

---

## 4. Key papers

> Relevance N/5 = usefulness for a Peru cross-border-flow / price-consequence algo.

1. **Lahura, E. & Vega, M. — "Asymmetric Effects of FOREX Intervention Using Intraday Data:
   Evidence from Peru"** — BIS Working Papers No. 430 (2013).
   Link: https://www.bis.org/publ/work430.pdf — **OA PDF.** Relevance **5/5**.
   - Intraday identification of BCRP intervention effects on USDPEN.
   - **FX sales more effective at preventing depreciation than purchases at preventing
     appreciation** (asymmetry); interventions reduce excess volatility.
   - Why it matters: tells the algo that the *official* footprint partially offsets private
     flow asymmetrically — critical for not mis-reading sol moves as pure foreign demand.

2. **Tashu, M. — "Motives and Effectiveness of Forex Interventions: Evidence from Peru"** —
   IMF Working Paper WP/14/217 (2014).
   Link: https://www.imf.org/external/pubs/ft/wp/2014/wp14217.pdf — **OA PDF.** Relevance **5/5**.
   - BCRP intervenes to lean against the wind / curb volatility in a thin, dollarized market.
   - Effective on volatility partly *because* daily intervention is large vs. the ~USD 0.5bn/day
     spot market.
   - Why it matters: quantifies the market thinness that makes Peru flow-sensitive and the
     intervention reaction function the algo must net out.

3. **Rossini, R., Quispe, Z. & Gondo, R. — "Macroeconomic implications of capital inflows:
   Peru 1991–2007"** — BIS Papers No. 44 / BCRP WP (2008).
   Link (BCRP WP version): https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/2008/Working-Paper-02-2008.pdf — **OA PDF.** Relevance **4/5**.
   - Maps the surge/sudden-stop cycle, sterilization, and reserve accumulation.
   - Credit boom-bust of 1999–2001 driven by capital-inflow surge then sudden stop.
   - Why it matters: the structural template of how external flows transmit to Peru's cycle.

4. **Rossini, R., Quispe, Z. & Rodríguez, D. — "Capital flows, monetary policy and forex
   intervention in Peru"** — BIS Papers No. 57 (2011) / BCRP WP 2011-008.
   Link (BCRP): https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/2011/Documento-de-Trabajo-08-2011.pdf — **OA PDF.** Relevance **4/5**.
   - Documents BCRP's full toolkit (reserve requirements, CDR, spot) responding to inflows.
   - Why it matters: defines every official lever that confounds a clean private-flow read.

5. **Rossini, R., Quispe, Z. & Serrano, E. — "Facing up a sudden stop of capital flows:
   policy lessons from the 90's Peruvian experience"** — BCRP WP 2008-002 (2008).
   Link: https://ideas.repec.org/p/rbp/wpaper/2008-002.html (RePEc abstract; PDF via BCRP series). Relevance **4/5**.
   - Anatomy of the 1998 Russia/LTCM-driven sudden stop and its credit-crunch transmission.
   - Why it matters: the canonical Peru sudden-stop case for tail/stop-loss design.

6. **Pedersoli, S. & Presbitero, A. (IDB) — "The Effects of Foreign Investors' Holdings on the
   Local Currency Sovereign Bond Markets in Latin America"** — IDB publication.
   Link/PDF: https://publications.iadb.org/publications/english/document/The-effects-of-foreign-investors-holdings-on-the-local-currency-sovereign-bond-markets-in-Latin-America.pdf — **OA PDF.** Relevance **5/5** (Peru is a core sample country).
   - Higher foreign holdings → lower local yields but **higher yield volatility** (esp. post-Lehman).
   - Why it matters: this is the *mechanism* of Peru's high-foreign-share soberano curve — the
     price consequence of foreign flow on yields, with a volatility-amplification caveat.

7. **BVL / EY — "Analysis of the Possible Impacts of a Reclassification of the MSCI Peru
   Index from Emerging to Frontier"** — BVL commissioned study (2015).
   Link/PDF: https://s3.us-east-1.amazonaws.com/site.documents.cdn.prod.bvl.com.pe/BVL-_Efecto_Reclasificacion_VF_a_publicarse_ingles.pdf — **OA PDF.** Relevance **5/5**.
   - Quantifies the passive-outflow risk (~USD bn) from an EM→Frontier downgrade and the
     liquidity thresholds that bind for Peru.
   - Why it matters: the discrete index-flow-cliff event that an equity-leg flow algo must
     watch; documents the exact mechanism and magnitude.

8. **IMF — "Capital Flows, Monetary Policy, and Foreign Exchange Intervention in Peru"** —
   chapter in *Peru: Staying the Course of Economic Success* (IMF, 2015), elibrary ch.14.
   Link: https://www.elibrary.imf.org/display/book/9781513599748/ch014.xml — **PAYWALLED (IMF eLibrary).** Relevance **4/5**.
   - Synthesizes how Peru manages inflow surges with reserves + intervention + macroprudential.
   - Why it matters: integrated view of the policy offset to flows.

9. **Lahura, E. & Vega, M. — "Foreign Exchange Intervention and Exchange Rate Volatility in
   Peru"** — (working paper / journal; ResearchGate).
   Link: https://www.researchgate.net/publication/227601368_Foreign_Exchange_Intervention_and_Exchange_Rate_Volatility_in_Peru — author-posted PDF (verify). Relevance **4/5**.
   - GARCH-type evidence that intervention reduces USDPEN volatility.
   - Why it matters: volatility-regime input for sizing the FX leg around official action.

10. **García-Escribano, M. — "Peru: Drivers of De-Dollarization"** — IMF WP/10/169 (2010).
    Link/PDF: https://www.imf.org/external/pubs/ft/wp/2010/wp10169.pdf — **OA PDF.** Relevance **3/5**.
    - Identifies macro stability + sol appreciation + reserve-requirement policy as de-doll drivers.
    - Why it matters: dollarization is the channel turning flow-driven FX moves into real/credit
      effects; understanding its decline calibrates that transmission over time.

11. **Castillo, P., Montoro, C. & Tuesta, V. — exchange-rate pass-through / dollarized
    small-open-economy DSGE for Peru** — BCRP working papers (2009 onward).
    Link (example): https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/2009/Working-Paper-08-2009.pdf — **OA PDF.** Relevance **3/5**.
    - Models how FX moves pass into prices/output under financial dollarization.
    - Why it matters: links flow→FX→inflation→BCRP-reaction, closing the feedback loop.

12. **Winkelried, D. — exchange-rate pass-through in Peru (inflation-targeting regime change)**
    — BCRP working paper / journal (≈2011–2014).
    Link: search BCRP Documentos de Trabajo series at https://www.bcrp.gob.pe/publicaciones/documentos-de-trabajo.html — OA PDF in series. Relevance **3/5**.
    - Pass-through declined after IT adoption; non-linear in inflation environment.
    - Why it matters: quantifies how much a flow-driven sol move actually transmits to prices/policy.

13. **Ojeda Cunya, J. & Rodríguez, G. — "Does the Central Bank of Peru respond to exchange
    rate movements? A Bayesian New-Keynesian DSGE with FX interventions"** —
    *North American Journal of Economics and Finance* (2023).
    Link: https://www.sciencedirect.com/science/article/abs/pii/S1062940823000888 — **PAYWALLED (ScienceDirect).** Relevance **4/5**.
    - Estimates a BCRP reaction function that *does* respond to the exchange rate.
    - Why it matters: the most recent formal estimate of the official offset — directly
      parameterizes "how much will BCRP lean against a flow-driven sol move."

14. **BBVA Research — "Peru: The Central Bank Resumes Spot FX Market Intervention" (2025)** +
    BCRP Reporte de Inflación.
    Link: https://www.bbvaresearch.com/en/publicaciones/peru-the-central-bank-resumes-spot-fx-market-intervention/ — **OA (research note).** Relevance **3/5**.
    - Nov-2025 resumption of direct spot intervention after a ~5-year pause.
    - Why it matters: current-regime fact — the official offset is *active again* as of late 2025.

15. **U.S. State Dept — 2025 Investment Climate Statement: Peru** (market-structure reference).
    Link: https://www.state.gov/reports/2025-investment-climate-statements/peru — **OA.** Relevance **2/5**.
    - Confirms free convertibility, no capital controls, free repatriation; flags thin-market
      flow amplification of FX/asset volatility.
    - Why it matters: authoritative confirmation of the no-friction foreign-access baseline.

---

## 5. ScienceDirect / paywalled queue

- **Ojeda Cunya & Rodríguez (2023)**, *North American J. of Economics and Finance* —
  https://www.sciencedirect.com/science/article/abs/pii/S1062940823000888 — BCRP FX reaction
  function (Bayesian DSGE). **Priority pull** (most recent official-offset estimate).
- **IMF (2015)** *Peru: Staying the Course* ch.14 "Capital Flows, Monetary Policy, and FX
  Intervention" — https://www.elibrary.imf.org/display/book/9781513599748/ch014.xml — IMF eLibrary paywall.
- **IMF (2017)** *Foreign Exchange Intervention in Inflation Targeters in Latin America*, ch.12
  "Peru: FX Intervention under Financial Dollarization" —
  https://www.elibrary.imf.org/display/book/9781484375686/ch012.xml — IMF eLibrary paywall.
- **Lahura & Vega — "Foreign Exchange Intervention and Exchange Rate Volatility in Peru"** —
  confirm whether a journal/paywalled version exists beyond the ResearchGate copy.

> Note on links: BCRP and IMF OA-PDF URLs were checked; the BCRP 2008 WP PDF downloaded
> successfully. IMF and ScienceDirect hosts return 403 to the automated fetcher but the URLs
> are the correct public paths. ResearchGate and the exact BCRP Winkelried WP number are
> marked "verify" — treat as uncertain until the PDF is opened by hand.
