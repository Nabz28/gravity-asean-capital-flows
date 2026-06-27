# Brazil (BRA) — Gravity Country Dossier

> Scope: Brazil-only capital-flow microstructure + the best country-specific empirical
> studies. Global/methodology canon (push-pull surveys, carry, ETF/order-flow theory,
> Diebold-Yilmaz) lives in the global clusters and is deliberately NOT repeated here.

---

## 1. Market structure (foreigner view)

**FX — the Brazilian real (BRL), an unusual "derivatives-led, partially closed" market.**
- Free-floating since Jan 1999. The spot/cash BRL market is **onshore and access-restricted**:
  non-residents cannot freely hold BRL cash offshore, so there is a large, liquid **offshore
  NDF (non-deliverable forward)** market for foreigners who want BRL exposure without onshore
  registration. Onshore forward/futures (USD futures on B3) often trade at a premium/discount
  to the offshore NDF; this onshore-offshore basis is itself a flow/positioning signal.
- **Defining feature: price discovery happens in the FUTURES/derivatives market, not spot.**
  The USD/BRL futures contract (DOL) on B3 is the deepest, most liquid USD/BRL instrument in
  the world for the pair; spot follows futures. This is rare among EM and matters for any
  flow-detection algo — onshore positioning shows up in B3 derivatives open interest and the
  cupom cambial (onshore USD interest rate), not just in spot.
- **Central bank as "hedger of last resort":** the Banco Central do Brasil (BCB) intervenes
  primarily via **USD-settled NDFs ("swap cambial" / FX swaps)** auctioned to dealer banks,
  not via spot reserve sales. The Aug-2013 program (USD 500m/day of swaps) is the canonical
  example. Net swap position (BCB's published "posição de swap") is a high-frequency,
  observable proxy for official FX supply — directly relevant for our FX leg.
- IOF (Imposto sobre Operações Financeiras) is the historical capital-control lever: a tax on
  FX/inflows that has been switched on (2009-2011, up to 6% on fixed-income inflows) and off.
  Watch IOF rate changes as regime breaks in any flow model.

**Equity — B3 (Brasil, Bolsa, Balcão), São Paulo.**
- Single consolidated exchange (B3, formed from BM&FBOVESPA + CETIP). Benchmark index =
  **Ibovespa (IBOV)**, ~86 names, free-float + liquidity weighted; most turnover concentrated
  in Vale, Petrobras (PETR3/PETR4), Itaú, the big banks, and commodity names.
- **Market cap ≈ USD 0.9–1.1 trillion** (BRL ~4.8tn end-2025; USD figure swings hard with the
  BRL). Relatively low cap-to-GDP for the size of the economy.
- **No hard foreign-ownership ceiling** for listed equities in general (sector caps exist in a
  few regulated industries, e.g. media, aviation historically). Foreigners access via
  Resolution CMN 4.373 (formerly Res. 2.689) registration + a local custodian. This open-access
  + commodity-heavy index is why Brazil equity is a **high-beta global-risk / commodity / EM
  proxy** — foreigners are the marginal price-setters.
- **Foreigners are the dominant trader:** ~**62% of B3 cash-equity volume in 2025** was foreign
  (locals — especially domestic institutions — net sellers). This makes Brazil one of the
  cleanest places to read the foreign-flow → price relationship, because the foreign tape is
  not a side stream, it IS the market.

**Government bonds — federal domestic debt (DPMFi) + global bonds.**
- Foreign access is open via CMN 4.373; non-residents enjoy a **tax exemption** on most onshore
  public bond income (the 0% IOF/IR carve-out introduced 2011 to attract real-money), making
  Brazilian local rates (NTN-F, LTN, NTN-B inflation-linkers) attractive vs the 15% standard
  rate.
- **Foreign holding of domestic federal debt is LOW: ~10–11%** (≈10.8% in early 2026), well
  below pre-2015 peaks (~20%+). The local investor base (banks, pension funds, local funds) is
  deep and dominant — so Brazil's *bond* flows are less foreign-driven than its *equity* flows,
  an important asymmetry for the Gravity bond leg.
- **Index membership:** Brazil is a long-standing, large-weight member of **JPM GBI-EM Global
  Diversified** (historically near the 10% cap; JPM is phasing the cap down 10%→9% in 1H2026,
  which mechanically pushes flows). Brazil is a core EMBI/CEMBI hard-currency name. **Not** in
  FTSE WGBI. Equities: core MSCI Emerging Markets / MSCI Brazil.

---

## 2. Foreign-flow data sources

**Equity foreign net-buy (the best high-frequency flow series):**
- **B3 "Investor Type / Participação dos Investidores" daily & monthly tape** — B3 publishes
  cash-equity flow broken out by **Estrangeiros (foreign), Institucional local, Pessoa Física
  (retail), Instituições Financeiras, Empresas**. This is THE foreign net-buy series (BRL),
  daily lag ~2 business days, monthly cumulative. Publisher: B3.
  - Statistics hub: https://www.b3.com.br/en_us/products-and-services/trading/equities/cash-equities/statistics.htm
  - This is the single most actionable Gravity input for Brazil equity.

**FX flow ("Fluxo Cambial"):**
- **BCB weekly/monthly Fluxo Cambial** — the central bank publishes net FX flow split into
  **financial account flow** (portfolio/financial) vs **commercial (trade) flow**. Captures the
  contracted-FX side of foreign money entering/leaving. Publisher: Banco Central do Brasil.
- **BCB FX swap position ("posição líquida de swap cambial")** — official intervention stock;
  daily. Publisher: BCB.

**Bond foreign-ownership:**
- **Tesouro Nacional / Tesouro Transparente — "Detentores da DPMFi" (debt holders by type)** —
  monthly non-resident share of domestic federal debt (the ~10.8% figure). Also the monthly
  **Relatório Mensal da Dívida (RMD)**. Publisher: Secretaria do Tesouro Nacional (STN).
  - https://www.tesourotransparente.gov.br / https://www.gov.br/tesouronacional/en
- **BCB Balance of Payments / Portfolio Investment (BPM6)** — registered portfolio inflow stats,
  monthly, equity vs debt split. Publisher: BCB.

**US-listed single-country proxy (offshore-readable flow):**
- **EWZ — iShares MSCI Brazil ETF** (NYSE Arca, tracks MSCI Brazil 25/50; launched 2000; the
  large, liquid go-to single-country Brazil vehicle). EWZ **creation/redemption + share-count +
  premium/discount** is a clean offshore foreign-flow proxy, available intraday, no 2-day lag.
- **EWZS — VanEck Brazil Small-Cap ETF** (small-cap tilt). Secondary.
- Leveraged: BRZU. ADRs (VALE, PBR/PBR.A, ITUB, BBD) carry US-session flow.

---

## 3. Country-specific drivers

What actually moves Brazilian foreign flows / FX / yields / equities (empirically):

1. **Commodities (the master driver).** Iron ore, oil, soy, sugar dominate Ibovespa weights
   (Vale, Petrobras) and the BRL terms-of-trade. Commodity-price shocks move equity flows, the
   real, and the trade-flow side of FX nearly simultaneously. Brazil trades as a commodity/EM
   beta.
2. **Global risk appetite (VIX, US rates, DXY, EM carry).** As a high-beta, high-yield carry
   currency with a derivatives-led FX market, BRL and B3 are extremely sensitive to global
   risk-on/off. The carry-unwind channel hits BRL hard.
3. **The Selic policy rate & the local-rate carry.** Brazil runs one of the highest real
   policy rates in EM. Selic level/expectations drive the bond-leg attractiveness and the carry
   trade into BRL. COPOM decisions are major flow events.
4. **Fiscal risk / sovereign credit (CDS, EMBI+Br).** Domestic fiscal credibility shocks
   (spending-cap debates, fiscal framework) move 5y CDS and the long end of the DI/NTN-B curve
   *more* than global factors at high frequency; fiscal scares trigger foreign de-risking
   across all three legs at once.
5. **Politics / election cycles.** Brazilian asset prices carry a large idiosyncratic political
   risk premium (Lula/Bolsonaro cycles, Petrobras governance, central-bank autonomy).
6. **IOF / capital-control regime switches.** Tax-on-inflows changes are discrete structural
   breaks in the flow series — must be dummied.
7. **Index events.** GBI-EM weight-cap changes (10%→9% in 2026) and MSCI rebalances cause
   mechanical, predictable real-money flows.

Empirical regularity to exploit: studies repeatedly find **past returns Granger-cause foreign
inflows** (foreigners as positive-feedback / trend-chasers) and a strong **positive
contemporaneous** flow-return correlation — but weaker evidence that flows lead returns. So in
Brazil the flow signal is partly *reactive*; the edge is in the contemporaneous price-impact and
in the FX/derivatives positioning lead.

---

## 4. Key papers

1. **The Random Walk Hypothesis and the Behavior of Foreign Capital Portfolio Flows: the
   Brazilian Stock Market Case** — B. M. Tabak (2003), *Applied Financial Economics* 13(5)
   369-378 (orig. BCB Working Paper 58, 2002).
   - Link: https://ideas.repec.org/p/bcb/wpaper/58.html
   - OA PDF: https://www.bcb.gov.br/pec/wps/ingl/wps58.pdf (BCB WP version)
   - Relevance: 5/5.
   - Findings: (a) foreign portfolio flows and Brazilian stock prices are linked; (b) evidence
     of feedback/trend-chasing by foreigners; (c) flows help explain return dynamics beyond a
     pure random walk. The foundational Brazil flow-return paper.
   - Why it matters: establishes the foreign-flow → IBOV price channel we trade and the
     feedback-trading caveat (signal is partly reactive).

2. **Capital controls in Brazil – stemming a tide with a signal?** — Y. Jinjarak, I. Noy, H. Zheng
   (2013), *Journal of Banking & Finance* 37(8) 2938-2952.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0378426613001908
   - PAYWALLED (ScienceDirect); working-paper OA: https://ideas.repec.org/p/vuw/vuwecf/18704.html
   - Relevance: 5/5.
   - Findings: the 2008-2011 IOF capital controls had mainly a *signalling* effect; little
     durable impact on the *volume* of inflows or the exchange rate; markets quickly arbitraged.
   - Why it matters: tells us IOF regime switches are signals/regime-breaks, not flow-stoppers —
     dummy them but don't expect them to kill the flow.

3. **Capital controls in Brazil: effective?** — M. Chamon, M. Garcia (2016), *Journal of
   International Money and Finance* 61, 163-187 (IMF/PUC-Rio WP 606).
   - Link: https://ideas.repec.org/p/rio/texdis/606.html
   - OA PDF: https://www.imf.org/external/np/res/seminars/2014/arc/pdf/chamon_garcia.pdf
   - Relevance: 5/5.
   - Findings: 2009-2011 controls had limited effect on the BRL level; some effect on the
     *composition* (tilted away from taxed fixed-income); large rule-changes mattered more than
     marginal ones; revenue rose but appreciation continued.
   - Why it matters: cleanest Brazil-specific causal read on how taxes redirect the bond vs
     equity flow mix.

4. **Bubble thy neighbor: Portfolio effects and externalities from capital controls** —
   K. Forbes, M. Fratzscher, T. Kostka, R. Straub (2016), *Journal of International Economics*
   99, 85-104.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0022199615001543
   - PAYWALLED (ScienceDirect); OA NBER: https://www.nber.org/papers/w18052
   - Relevance: 4/5.
   - Findings: a rise in Brazil's IOF on bonds caused investors to cut allocations to Brazil in
     BOTH bonds and equities, AND to cut allocations to *other* countries seen as likely to
     impose controls (spillover/externality).
   - Why it matters: cross-asset + cross-country contagion of a Brazil-specific policy — useful
     for our spillover/correlation layer.

5. **Foreign portfolio capital flows and stock returns: a study of Brazilian listed firms** —
   (SciELO, *Estudos Econômicos*).
   - Link: https://www.scielo.br/j/ee/a/JspNdkP89LZdzHMvnd49L8H/
   - OA (SciELO, full text free).
   - Relevance: 5/5.
   - Findings: positive association between foreign portfolio flows and firm-level stock returns;
     flow-return link strongest in liquid, large, foreign-held names; confirms the aggregate
     result at the cross-section.
   - Why it matters: tells us WHERE the flow signal bites (large, liquid, foreign-owned names) —
     guides instrument selection within IBOV.

6. **Foreign portfolio investment flows, expectations, and the Brazilian stock market** —
   (*Revista Brasileira de Finanças* / FGV).
   - Link / OA PDF: https://periodicos.fgv.br/rbfin/article/download/85468/82738/200073
   - Relevance: 4/5.
   - Findings: foreign flows respond to expectations/sentiment; interaction between flows,
     expectations and IBOV returns; sentiment matters at high frequency.
   - Why it matters: supports adding a sentiment/expectations conditioner to the Brazil flow
     model.

7. **News sentiment and foreign portfolio investment in Brazil** — (ANPEC working paper, 2019).
   - OA PDF: https://www.anpec.org.br/sul/2019/submissao/files_I/i5-6fa58037b1d4878946ea23f042558497.pdf
   - Relevance: 3/5.
   - Findings: textual news-sentiment indices have incremental power for foreign portfolio flows
     into Brazil beyond macro fundamentals.
   - Why it matters: candidate alt-data overlay for the flow nowcast.

8. **Fluxo de Capital Estrangeiro e Desempenho do Ibovespa (Foreign Capital Flow and the
   Ibovespa Performance)** — Reis, Meurer & Da Silva (2010).
   - Link: https://www.researchgate.net/publication/42607395
   - PAYWALLED / RG-gated (Portuguese; journal version).
   - Relevance: 4/5.
   - Findings: foreign capital flow and Ibovespa co-move; flows associated with index
     performance; part of the Meurer/Brazil empirical lineage (Meurer 2006, Franzen et al. 2009).
   - Why it matters: corroborates the headline flow→IBOV co-movement on Brazilian data.

9. **Hedger of Last Resort: Evidence from Brazilian FX Interventions, Local Credit, and Global
   Financial Cycles** — R. Barbone Gonzalez, D. Khametshin, J.-L. Peydró, A. Polo (BCB Working
   Paper 509, 2019; later *Journal of Financial Economics*-track).
   - OA PDF: https://www.bcb.gov.br/pec/wps/ingl/wps509.pdf
   - Relevance: 4/5.
   - Findings: BCB FX-swap (NDF) interventions act as a hedge-supply that dampens the
     transmission of global financial-cycle shocks to local credit and the BRL; intervention is
     effective precisely *because* it works through the derivatives market.
   - Why it matters: tells us the BCB swap position is a first-order driver of the FX leg — must
     be a feature, not noise.

10. **Capital Account Regulation in Brazil: an assessment of the 2009-2013 period** — (SciELO,
    *Revista de Economia Política*).
    - Link / OA: https://www.scielo.br/j/rep/a/XJgmk73y3PrfsqLYytWYtQJ/?lang=en
    - Relevance: 3/5.
    - Findings: maps the full IOF + derivatives-margin toolkit Brazil used 2009-2013; controls
      shifted flow composition and timing more than aggregate magnitude.
    - Why it matters: a precise timeline of Brazil's control regime changes for our dummy/
      regime-break calendar.

11. **The dynamic relationship between stock prices and exchange rates: evidence for Brazil** —
    B. M. Tabak (BCB Working Paper 124).
    - OA PDF: https://www.bcb.gov.br/pec/wps/ingl/wps124.pdf
    - Relevance: 4/5.
    - Findings: linear and nonlinear Granger-causality between BRL and IBOV; evidence consistent
      with the portfolio-balance channel (stocks → FX).
    - Why it matters: directly informs the equity-leg ↔ FX-leg coupling in Gravity for Brazil.

12. **Portfolio investment flows to Asia and Latin America: pull, push or market sentiment?** —
    (covers Brazil within a LatAm panel), *Journal of Economics and Business*.
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S1049007806000467
    - PAYWALLED (ScienceDirect).
    - Relevance: 3/5 (Brazil is a key panel member; not Brazil-only).
    - Findings: market sentiment + push factors dominate for LatAm flows; Brazil among the most
      push/sentiment-sensitive.
    - Why it matters: confirms Brazil sits on the high-global-beta end of the EM flow spectrum.

13. **What explains foreign portfolio investment inflows to BRICS countries?** — (2024),
    *Economic Analysis and Policy*.
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S0313592624000493
    - PAYWALLED (ScienceDirect).
    - Relevance: 3/5 (Brazil within BRICS).
    - Findings: domestic equity returns, country creditworthiness and openness (pull) interact
      with global push factors; heterogeneity across BRICS with Brazil notably push-sensitive.
    - Why it matters: recent confirmation of the pull/push mix for Brazil specifically.

14. **Long-term stock returns in Brazil** — (BCB Working Paper 525).
    - OA PDF: https://www.bcb.gov.br/pec/wps/ingl/wps525.pdf
    - Relevance: 2/5 (context, not flow-specific).
    - Findings: documents the volatility and return profile of Brazilian equity — high vol, large
      drawdowns, strong FX dependence.
    - Why it matters: sizing/vol-targeting context for the Brazil equity leg.

---

## 5. ScienceDirect / paywalled queue

(retrieve full text via institutional/ScienceDirect access; OA fallbacks noted in §4)

- Jinjarak, Noy & Zheng (2013), *JBF* — https://www.sciencedirect.com/science/article/abs/pii/S0378426613001908
  (OA WP: https://ideas.repec.org/p/vuw/vuwecf/18704.html)
- Forbes, Fratzscher, Kostka & Straub (2016), *JIE* — https://www.sciencedirect.com/science/article/abs/pii/S0022199615001543
  (OA NBER w18052: https://www.nber.org/papers/w18052)
- "Portfolio investment flows to Asia and Latin America: pull, push or market sentiment?" —
  https://www.sciencedirect.com/science/article/abs/pii/S1049007806000467
- "What drives international portfolio flows?" (Brazil in panel) —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560615000601
- "What explains foreign portfolio investment inflows to BRICS countries?" (2024) —
  https://www.sciencedirect.com/science/article/abs/pii/S0313592624000493
- Reis, Meurer & Da Silva (2010), Portuguese journal version — RG-gated:
  https://www.researchgate.net/publication/42607395
- Chamon & Garcia (2016), *JIMF* 61 (journal version paywalled; OA IMF/PUC-Rio versions in §4).
