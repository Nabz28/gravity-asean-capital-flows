# Mexico (MEX) — Gravity Country Dossier

> Scope: Mexico-only capital-flow microstructure + best country-specific empirical studies.
> Mexico is the single most "open" and liquid large EM for foreign portfolio capital: a fully
> deliverable, freely convertible currency, no foreign-ownership limits on equities or bonds,
> and the largest country weight in the JPM GBI-EM family. For Gravity, MEX is close to a
> "frictionless lab" — the price consequence of flows is transmitted cleanly into FX, the local
> curve, and the US-listed EWW ETF, with very high-quality measured flow data from Banxico.

---

## 1. Market structure (foreigner view)

**FX — regime & convertibility.** Free-floating since the Dec-1994 "Tequila" crisis; the peso (MXN)
is **fully convertible and freely deliverable** — there are no capital controls, no onshore/offshore
split, and **no NDF dependence** (unlike CNY/INR/BRL where offshore NDFs dominate). BIS Triennial
surveys explicitly group MXN with advanced-economy currencies (AUD/CAD/JPY) in terms of trading
location, instruments and counterparties; FX swaps are the largest derivative segment. MXN is the
**most-traded Latin American currency and ~3rd-most-traded EM currency** (after CNY and INR), and a
top-15 global currency. The USD/MXN market trades nearly 24h, is deepest in the US session, and the
peso is the canonical **global-risk / "EM-beta" proxy** — it is the first EM currency global desks
sell to hedge broad EM risk, so MXN often moves on global risk sentiment even when Mexican
fundamentals are unchanged. Banxico runs a rules-based FX framework (dollar auctions, NDF program
launched 2017 settled in pesos, and a standing FX commission with the Finance Ministry) rather than
a peg.

**Equity.** Main exchange: **Bolsa Mexicana de Valores (BMV / Grupo BMV)**, with a second venue
**BIVA** (since 2018). Headline index: **S&P/BMV IPC** (ticker .MXX / MEXBOL), ~35 constituents,
modified-cap-weighted with diversification caps; float ≥10%, min ~MX$10bn float-cap to enter. Total
BMV market cap ≈ **US$0.45–0.53 trillion** (2024–25). **No foreign-ownership limits** on listed
equities for the vast majority of names (legacy "neutral"/CPO share classes historically gave
foreigners economic exposure where voting was restricted, e.g. in telecoms/banks, but practical
foreign access is essentially unrestricted). Mexico is a core constituent of **MSCI Emerging
Markets** and **FTSE Emerging**. Foreign investors are a large share of free-float equity trading.
US-listed access is dominated by the single-country ETF **EWW** and ADRs (e.g. AMX/America Movil,
historically TV).

**Government bonds — foreign access & index membership.** This is Mexico's defining feature for
Gravity. The peso government-bond market is **fully open to foreigners** with no quota, no lock-up,
and free repatriation. Instruments: **cetes** (zero-coupon bills), **bonos** (fixed-rate nominal
M-bonds), **udibonos** (inflation-linked), **bondes** (floaters). Mexico is a **flagship / largest-weight
member of the JPM GBI-EM Global Diversified** index (since 2010), and is in **FTSE WGBI** (added
Oct-2010 — the first Latin American sovereign in WGBI) and Bloomberg indices. Foreign holdings of
**bonos** rose from ~8% (2005) to a peak of **~62% of outstanding bonos / ~35% of total domestic govt
securities** around 2013–2014 (a >1,000% peso-value increase 2005→2013), then trended down after the
2013 taper tantrum and again post-2016/post-pandemic as local pension funds (Afores) absorbed
issuance. Foreign holders are concentrated in long-dated bonos (less in cetes). This makes the MXN
curve one of the most foreign-flow-sensitive in EM.

---

## 2. Foreign-flow data sources

The single best feature of trading Mexico is **clean, high-frequency, official measured flow data**:

- **Banco de México SIE (Sistema de Información Económica)** — the gold standard. Publishes
  **holdings of government securities by holder sector**, including a dedicated **"non-residents"
  (sector extranjero)** breakdown, by instrument (cetes / bonos / udibonos / bondes), at
  weekly/near-daily frequency. Entry points:
  - Govt securities by sector: https://www.banxico.org.mx/markets/government-securities--sector.html
  - SIE cube examples (holdings tables): https://www.banxico.org.mx/SieInternet/ (cuadros e.g. CF107)
  This is THE series to drive a foreign-bond-flow signal for the MXN curve and peso.
- **Banxico "Posición de valores gubernamentales" / tenencia de extranjeros** — the foreign-holdings
  level and weekly change series; widely used by sell-side (e.g. Banorte/Banamex strategy notes
  republish it). Use the change in non-resident bonos holdings as a measured flow.
- **SHCP / Finance Ministry debt office (Unidad de Crédito Público, finanzaspublicas.hacienda.gob.mx)** —
  issuance calendar, outstanding by instrument, technical descriptions; useful to normalize foreign
  share = foreign holdings / outstanding.
- **CNBV / BMV foreign equity activity** — equity foreign participation is less cleanly published as a
  daily net-buy tape than in Asia (no single official "foreign net buy of the day" wire like Korea/
  Taiwan/Thailand), so for equities the practical foreign-flow proxies are **EWW creations/redemptions
  + shares-outstanding**, MSCI-Mexico fund flows, and BMV/CNBV ownership statistics.
- **US-listed single-country ETF: `EWW` (iShares MSCI Mexico ETF, NYSE Arca)** — ~US$2–3bn AUM, 0.50%
  ER, ~99.7% Mexican equities, launched 1996; trades near NAV (12-mo premium/discount band roughly
  ±0.9%). EWW **daily net flows + shares-outstanding (creation/redemption)** are a high-frequency,
  real-time proxy for US-investor demand for Mexican equity, and the **EWW premium/discount to iNAV**
  is a usable price-pressure / sentiment signal. (VanEck does not run a comparable liquid single-country
  Mexico fund; EWW is the dominant vehicle.)
- **Balance-of-payments portfolio flows** — Banxico BoP statistics (quarterly) for slow-moving
  validation of the high-frequency holdings series.

**Bottom line for the algo:** drive the bond/FX leg off **Banxico SIE non-resident bonos holdings
(weekly Δ)**; drive the equity leg off **EWW shares-outstanding + flows and premium/discount**.

---

## 3. Country-specific drivers

What empirically moves Mexican foreign flows / MXN / yields / equities:

- **US factors dominate (push > pull).** Banxico work and the broader literature find that after ~2002,
  **global risk and US interest rates / Fed policy** explain more of Mexican portfolio flows than
  domestic pull factors. FOMC days, US 10y Treasury moves, and the US-MX rate differential are
  first-order. Mexico's curve is "strongly correlated to US yields around FOMC announcements."
- **Carry & rate differential.** Mexico has run one of the highest real policy rates in EM; the
  MXN carry trade (long MXN funded in USD) is a core global strategy. High Banxico rates pull
  foreign bond flows; carry unwinds (risk-off) hit MXN hardest and fastest.
- **Global risk sentiment / VIX / EMBI.** Empirically, the MXN risk premium is driven by **VIX, a
  carry index, EMBI (country credit risk) and the forward premium / TED spread**. Because MXN is the
  EM hedging instrument of choice, **VIX spikes cause outsized peso depreciation** independent of
  domestic news — exactly the "sell the liquid proxy first" mechanism.
- **Index events.** JPM GBI-EM and FTSE WGBI inclusion/weight changes mechanically pull/push benchmarked
  flows; the 2010 WGBI inclusion was a step-change in foreign bonos demand.
- **Taper-tantrum / outflow sensitivity.** High foreign ownership of long bonos makes the curve
  vulnerable to coordinated foreign sell-offs (2013 taper tantrum: yield spike + ~7% peso depreciation).
- **Domestic political/policy risk premia.** Idiosyncratic repricings around NAFTA/USMCA renegotiation,
  Banxico independence, energy/judicial reform, and elections add a Mexico-specific premium on top of
  the global beta.
- **Liquidity-premium feedback.** Rising foreign share itself raises bond liquidity premiums
  (Christensen-Fischer-Shultz), i.e. flows move term/liquidity premia, not just the level.

---

## 4. Key papers

1. **Bond flows and liquidity: Do foreigners matter?** — Christensen, Jens H.E.; Fischer, Eric;
   Shultz, Patrick J. (2021). *Journal of International Money and Finance*, Vol. 117, art. 102461.
   Link: https://ideas.repec.org/a/eee/jimfin/v117y2021ics0261560621000462.html ·
   OA WP (FRBSF 2019-08): https://www.frbsf.org/wp-content/uploads/wp2019-08.pdf · Relevance **5/5**.
   Findings: (a) a 1pp rise in the foreign-held share of Mexican govt bonds raises their liquidity
   premium ~0.75bp; (b) the decade-long foreign-holdings buildup materially drove up Mexican bond
   liquidity premiums; (c) compensation appears commensurate with sell-off risk, so not necessarily a
   stability threat. Why it matters: directly links **foreign flow share → bond price/term premium** —
   the core transmission Gravity trades.

2. **Exchange Rate Risk Premium: An Analysis of its Determinants for the Mexican Peso–USD** —
   (Banxico working paper; also pub. *Revista Mexicana de Economía y Finanzas / REMEF*, 2016, 11(1)).
   Link: https://www.banxico.org.mx/publications-and-press/banco-de-mexico-working-papers/%7BF8CA5480-7ECD-5F73-E9BD-8868A6907E74%7D.pdf ·
   SciELO: https://www.scielo.org.mx/pdf/rmef/v11n1/2448-6795-rmef-11-01-00055.pdf · Relevance **5/5**.
   Findings: MXN risk premium (2007–2015) driven by **VIX, carry-trade index, EMBI, forward premium**;
   EMBI (credit) + TED/VIX (systematic risk) are the dominant factors. Why it matters: defines the exact
   global-risk inputs that should sit in a MXN price-pressure model.

3. **On central bank interventions in the Mexican peso/dollar market** — García-Verdú, Santiago;
   Zerecero, Miguel (et al.), BIS/CEMLA (c.2012). Link:
   https://www.bis.org/events/ccaclosingconfrnp2012/garciaverduetal.pdf · Relevance **4/5**.
   Findings: microstructure of USD/MXN, intraday bid-ask dynamics; evaluates liquidity-providing vs
   orderly-market interventions using the spread as a liquidity/orderliness metric. Why it matters:
   tells us how Banxico intervention contaminates the flow→price map (when to expect dampened responses).

4. **Intraday dynamics of the USD/MXN volatility process (high-frequency)** — Banxico Working Paper
   (5-min returns, 2008–2017). Link:
   https://www.banxico.org.mx/publications-and-press/banco-de-mexico-working-papers/%7B1A22D656-CAD6-B11A-6471-53160723B254%7D.pdf ·
   Relevance **4/5**. Findings: identifies which macro announcements (US + MX) drive intraday peso
   vol and their relative magnitudes. Why it matters: timing/event windows for the FX leg.

5. **Uncertainty and Exchange Rate Volatility: the Case of Mexico** — Banxico Working Paper. Link:
   https://www.banxico.org.mx/publications-and-press/banco-de-mexico-working-papers/%7BE83F7823-FDBC-2BD8-09C0-97CC528AF2A1%7D.pdf ·
   Relevance **4/5**. Findings: domestic + international economic/political/financial uncertainty
   measures explain USD/MXN volatility. Why it matters: lets us separate Mexico-specific premium from
   global beta in the peso.

6. **Foreign participation in the local currency bond market — Mexico** (BIS Papers No. 113, country
   chapter). Link: https://www.bis.org/publ/bppdf/bispap113_h.pdf · Relevance **4/5**.
   Findings: documents the foreign-holdings buildup, GBI-EM/WGBI inclusion effects, and stability
   concerns from high non-resident ownership of bonos. Why it matters: authoritative description of the
   foreign-flow structure of the exact market Gravity trades.

7. **US Monetary Policy and International Bond Markets** — Albagli, Ceballos, Claro, Romero (NBER WP
   26012, 2019). Link: https://www.nber.org/system/files/working_papers/w26012/w26012.pdf ·
   Relevance **4/5**. Findings: EM (incl. Mexico) long yields strongly co-move with US yields around
   FOMC; term-premium channel; foreign-participation amplifies. Why it matters: quantifies the US→MX
   yield spillover Gravity's bond leg must condition on.

8. **Spillovers from US Monetary Policy Normalization on Brazil and Mexico** — IMF WP 17/50 (2017).
   Link: https://www.imf.org/-/media/Files/Publications/WP/2017/wp1750.ashx · Relevance **4/5**.
   Findings: Mexican policy rate and bond yields respond to US long-rate shocks; transmission differs
   from Brazil. Why it matters: Mexico-specific spillover elasticities for the rate/FX legs.

9. **Mexican peso strength noteworthy among EM during Fed tightening** — Dallas Fed (2023). Link:
   https://www.dallasfed.org/research/economics/2023/0926 · Relevance **3/5**.
   Findings: documents MXN outperformance during 2022–23 Fed hikes via carry + nearshoring narrative.
   Why it matters: regime context — high carry can flip the usual risk-off peso weakness.

10. **U.S. Monetary Policy Spillovers to Emerging Markets** — Akinci, Kalemli-Özcan, Queralto (IMF/
    Camdessus 2021). Link: https://www.imf.org/-/media/files/news/seminars/2021/camdessus/ame/ozge-akinci-paper.pdf ·
    Relevance **3/5**. Findings: foreign-investor exposure amplifies EM yield responses to US shocks
    (Mexico among high-exposure cases). Why it matters: cross-checks the foreign-share amplification.

11. **Mexico: Determinants of the real exchange rate, 2001.01–2022.12** — (peer-reviewed, PMC).
    Link: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10699617/ · Relevance **3/5**.
    Findings: long-run RER determinants (terms of trade, rate differentials, productivity) for MXN.
    Why it matters: anchors the slow-moving fair-value the flow signal trades around.

12. **Mexico's monetary policy communication and money markets** — Banxico/researchers (2018). Link:
    https://www.researchgate.net/publication/329773828_Mexico's_monetary_policy_communication_and_money_markets ·
    Relevance **3/5**. Findings: Banxico communication moves short-rate expectations and money-market
    pricing. Why it matters: domestic policy-surprise input for the front-end/FX.

13. **Bond flows and liquidity: Do foreigners matter?** (FRBSF Working Paper 2019-08 — OA precursor to
    paper #1). Link: https://www.frbsf.org/wp-content/uploads/wp2019-08.pdf · Fed in Print:
    https://fedinprint.org/item/fedfwp/8586/original · Relevance **5/5**. (Same study, freely
    downloadable full text with the Mexican data and regressions.) Why it matters: the OA version is the
    practical source for replicating the foreign-share → liquidity-premium estimate.

---

## 5. ScienceDirect / paywalled queue

- **Christensen, Fischer, Shultz (2021), "Bond flows and liquidity: Do foreigners matter?"**,
  *J. International Money & Finance* 117:102461 — PAYWALLED (ScienceDirect:
  https://www.sciencedirect.com/science/article/abs/pii/S0261560621000462). **OA workaround available**
  via FRBSF WP 2019-08 (full text). Priority: HIGH (core transmission paper).
- **"Investment, devaluation, and foreign currency exposure: The case of Mexico"** — *Journal of
  Development Economics* (S0304387805000398) — PAYWALLED (ScienceDirect). Relevance moderate
  (firm-level FX-exposure channel after devaluations). Priority: LOW–MED.
- **"Country-of-origin determinants of FDI in an emerging market: the case of Mexico"** —
  *International Business Review* (S1075425300000405) — PAYWALLED (ScienceDirect). FDI not portfolio;
  Priority: LOW (out of core scope).
- General note: most Banxico working papers, BIS papers, NBER, IMF, SciELO/REMEF and Dallas Fed items
  above are **open access** — no paywall queue needed for the highest-relevance MXN papers except the
  JIMF article, which is covered by its FRBSF OA twin.
