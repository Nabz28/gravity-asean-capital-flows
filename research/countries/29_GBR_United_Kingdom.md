# United Kingdom (GBR) — Gravity Country Dossier

> Role in Gravity: **developed-market ANCHOR / PUSH source**. Sterling is a major
> funding/safe-haven currency, London is a global FX and asset-management hub, and
> gilts are a core developed benchmark (FTSE WGBI). For our cross-border flow algo
> the UK matters mainly (a) as a *source* of portfolio capital into EM, (b) as a
> benchmark "core" leg whose yield/term-premium moves transmit to peripheral markets,
> and (c) as a rare case where a developed-market gilt selloff (2022 LDI crisis) was
> itself a foreign-flow / liquidity event. Treated lightly per anchor mandate.

---

## 1. Market structure (foreigner view)

**FX — GBP.** Fully convertible, free-floating, no capital controls. Sterling is the
**4th most-traded currency** globally (~12-13% of one side of all FX turnover, BIS
Triennial) and London is the single largest FX trading centre (~38% of global turnover).
No NDF market needed — GBP is fully deliverable onshore/offshore; the deep, 24h-liquid
GBP/USD ("cable") and EUR/GBP markets clear offshore in London, NY, Singapore. GBP is
classically a **funding / partial safe-haven currency**: it tends to weaken in global
risk-off episodes (high beta to risk vs JPY/CHF/USD) but appreciates on UK-specific
carry/rate differentials. This dual character matters for our funding-currency push leg.

**Equities — main index FTSE 100 (LSE).** Total UK-listed market cap roughly
**£2.0–2.4 trillion** (FTSE 100 ≈ £1.9tn of that; FTSE All-Share is the broad index).
**No foreign-ownership limits** — the UK is one of the most open equity markets on earth.
Foreign ownership of UK-quoted shares rose from 3.6% (1981) to **~57% by 2022** (ONS
Ownership of UK Quoted Shares); US + European institutions together hold ~94-95% of
institutional FTSE 100 stock. The FTSE 100 is highly *international* in revenue (>80% of
constituent sales are non-UK), so it trades more as a global/USD-commodity-and-FX proxy
than as a pure "UK growth" bet — a key subtlety: **foreign flows into FTSE 100 ≠ a bet on
UK domestic activity**; the FTSE 250 is the better domestic-UK / sterling proxy. Settlement
via CREST; no FX restriction on repatriation. Note the multi-year structural *outflow* from
UK equity funds (2021-2025) and record 2024 delistings to NYSE — a persistent negative
flow backdrop.

**Govt bonds — gilts (DMO issues, BoE agent).** Total gilt stock ~£2.5tn+. Fully open to
foreign investors, no withholding tax on gilt coupons for non-residents, deep repo market.
**Index membership: FTSE World Government Bond Index (WGBI)** — gilts are a core
developed-market constituent (UK is one of the larger WGBI weights); also in Bloomberg
Global Aggregate. **Overseas holders own ~28-31% of the gilt stock** (closer to ~40% once
BoE QE holdings are stripped out). Foreign demand has become *more* marginal-price-setting
since QT began in 2023: foreign uptake of syndications (≤20y) rose from ~10% pre-2023 to
>25%, and foreigners are noted as **more price-sensitive** than captive domestic holders
(pension/insurance/LDI), making gilt yields increasingly a function of global flow appetite.

---

## 2. Foreign-flow data sources

- **ONS — Ownership of UK Quoted Shares** (biennial): the authoritative foreign-vs-domestic
  equity ownership share series (the "57% foreign" stat). Publisher: Office for National
  Statistics. https://www.ons.gov.uk/economy/investmentspensionsandtrusts
- **ONS — Balance of Payments / Pink Book + Financial Account**: quarterly portfolio
  investment inflows/outflows (equity & debt, inward & outward) — the BoP-level "registered
  portfolio flow" stat. https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments
- **DMO — gilt holdings & "Government Holdings of Gilts" report**: official distribution of
  gilt ownership by sector. https://www.dmo.gov.uk/data/gilt-market/ (report code D4L:
  https://www.dmo.gov.uk/data/ExportReport?reportCode=D4L). DMO Annual Review gives
  yearly overseas net purchases (e.g. foreigners bought £102.3bn gilts in 2024, record Q4).
- **Bank of England — "Holdings of British Government securities by sector"**: the gilt
  foreign-holding share series (excludes BoE/local-authority/public-corp holdings).
  https://www.bankofengland.co.uk/statistics/details/further-details-about-holdings-of-british-government-securities-by-sector-data
- **Bank of England statistical database (Bankstats / IADB)**: cross-border flows, sterling
  effective exchange rate, gilt repo. https://www.bankofengland.co.uk/statistics
- **US-listed single-country ETF: `EWU` — iShares MSCI United Kingdom ETF** (NYSE Arca,
  tracks MSCI United Kingdom, AUM ~$3.4bn, ER 0.50%). Also **`EWUS`** (iShares MSCI UK
  Small-Cap) and **`FLGB`** (Franklin FTSE UK), and currency-hedged **`HEWU`**. EWU
  creation/redemption + flows are a clean high-frequency proxy for US-investor appetite for
  UK equity. Gilt exposure for US investors via **`GBPB`/UK gilt UCITS** (no liquid US-listed
  single-country gilt ETF; use WGBI-UK or GBP-hedged gilt UCITS).
- **TradingView (our Y side)**: GBPUSD, EURGBP, GB10Y (10y gilt), GB02Y, FTSE 100 (UKX),
  FTSE 250 (MCX), EWU — all live.

---

## 3. Country-specific drivers

What empirically moves UK foreign flows / GBP / gilts / equities (UK-specific, beyond global canon):

1. **BoE policy & UK-vs-US/EZ rate differential** — the dominant GBP driver; gilt-Bund and
   gilt-UST spreads set the carry leg. MPC surprises move GBP and the front gilt curve sharply.
2. **Fiscal credibility / supply risk** — the UK's signature idiosyncrasy. The Sep-2022
   "mini-budget" showed gilt yields and GBP can gap together on a *fiscal* shock; the term
   premium carries a UK-specific fiscal/political risk component. Debt-supply (DMO remit) and
   OBR forecasts are watched as flow catalysts.
3. **LDI / pension structural flow** — UK DB pensions + LDI are the largest holders of
   long/index-linked gilts and are *leveraged and price-insensitive until margin-called*. This
   makes the long end uniquely prone to flow-feedback spirals (the 2022 crisis). A foreign-flow
   model on gilts must treat the long end as having a non-linear, collateral-driven domestic base.
4. **Safe-haven / funding-currency beta** — GBP behaves as a moderate funding currency: weakens
   in global risk-off (carry unwind), distinct from JPY/CHF/USD true safe havens. Flows into/out
   of GBP are tied to global risk appetite and the carry cycle, not just UK fundamentals.
5. **Brexit / EU-relationship uncertainty (UK EPU)** — post-2016 a persistent driver: heightened
   policy uncertainty produced a persistent decline in *short-term debt* flows while equity flows
   were more stable; sterling carried a Brexit risk discount (~15-20% vs EUR/USD pre-vote level).
6. **FTSE 100 ≠ UK economy** — because FTSE 100 earnings are >80% foreign and commodity/USD-heavy,
   GBP weakness is often *positive* for FTSE 100 (translation) but negative for FTSE 250 — a
   sign-flip that matters when mapping equity flows to the currency.
7. **London-as-hub / cross-border intermediation** — much "UK" flow is really global money
   passing through London asset managers; UK BoP gross flows are huge relative to the domestic
   economy, so registered flows can be noisy intermediation rather than directional UK bets.

---

## 4. Key papers

> UK-specific empirical work on capital flows, foreign-investor behaviour, and gilt/sterling
> microstructure. (Global order-flow / carry / push-pull canon deliberately excluded.)

1. **An anatomy of the 2022 gilt market crisis**
   - Authors: (BoE staff — Pinter, G. et al.) · Year: 2023 · Venue: BoE Staff Working Paper No. 1019
   - Link: https://www.bankofengland.co.uk/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis
   - OA PDF: https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis.pdf
   - Relevance: **5/5**
   - Findings: (a) LDI-driven forced selling accounted for ~half the gilt-price decline; fiscal
     news the other half. (b) Leverage + margin calls created a fire-sale feedback loop at the
     long end. (c) Quantifies who sold and why, transaction-level.
   - Why it matters for our algo: the canonical case of a *developed-market* flow-driven yield
     spiral — shows the long gilt end has a non-linear collateral-driven base that can dominate
     foreign flow; a template for detecting flow-feedback regimes anywhere.

2. **What caused the LDI crisis? (Bank Underground / underlying staff work)**
   - Authors: BoE staff · Year: 2024 · Venue: Bank Underground (BoE blog, links staff analysis)
   - Link: https://bankunderground.co.uk/2024/07/26/what-caused-the-ldi-crisis/
   - OA PDF: PAYWALLED/blog (HTML only) — see WP No.1019 for the formal paper
   - Relevance: **4/5**
   - Findings: decomposes fiscal vs LDI contributions; stresses leverage and collateral mechanics
     over fundamental repricing; ~60% of UK DB schemes ran LDI.
   - Why it matters: clean mechanism narrative for distinguishing forced (flow/collateral) selling
     from information-driven repricing — directly relevant to our flow-vs-fundamental classifier.

3. **Financial Stability and Monetary Policy: Lessons from the UK's LDI Crisis**
   - Authors: Carolyn A. Wilkins · Year: 2024 · Venue: Princeton GCEPS Working Paper No. 336
   - Link: https://gceps.princeton.edu/working-papers/
   - OA PDF: https://gceps.princeton.edu/wp-content/uploads/2024/08/wp336_Carolyn-Wilkins_UK-LDI-Crisis.pdf
   - Relevance: **4/5**
   - Findings: (a) market concentration — pension funds ≈28% of gilts, LDIs dominate long/linker
     end. (b) NBFI leverage is the systemic transmission channel. (c) policy-design lessons for
     central-bank market-maker-of-last-resort.
   - Why it matters: maps the structural holder base of gilts (who is captive, who is price-
     sensitive) — the prior our gilt-flow model needs for the UK long end.

4. **UK Foreign Direct Investment in uncertain economic times**
   - Authors: (see JIMF article) · Year: 2024 · Venue: Journal of International Money & Finance
   - Link: https://www.sciencedirect.com/science/article/pii/S0261560624001190
   - OA PDF: PAYWALLED (ScienceDirect)
   - Relevance: **3/5**
   - Findings: UK inward investment falls with UK economic-policy uncertainty, with a higher 10y
     rate, and with real exchange-rate appreciation; EPU post-referendum cut inflows ~0.5% of GDP.
   - Why it matters: gives empirical signs on UK EPU → inflow sensitivity (a usable driver weight),
     though FDI not portfolio — read for the EPU/rate/FX elasticities.

5. **A tale of two financial centres: Brexit uncertainty and the fragility of cross-border capital flows**
   - Authors: (CEPR VoxEU column on underlying paper) · Year: ~2019-21 · Venue: CEPR / VoxEU
   - Link: https://cepr.org/voxeu/columns/tale-two-financial-centres-brexit-uncertainty-and-fragility-cross-border-capital
   - OA PDF: HTML (VoxEU); underlying paper via CEPR DP — link uncertain, verify on CEPR
   - Relevance: **3/5**
   - Findings: Brexit uncertainty caused a *persistent* fall in short-term debt flows to the UK
     while equity flows stayed broadly stable — flow composition shifts under regime uncertainty.
   - Why it matters: empirical evidence that uncertainty shocks hit *debt/short-tenor* flows first
     — useful for tenor-segmented flow detection.

6. **Safe haven currencies: a portfolio perspective**
   - Authors: Gino Cenedese (Bank of England) et al. · Year: 2015 · Venue: BoE Working Paper / Bayes
   - Link: https://www.bankofengland.co.uk/working-paper/2015/safe-haven-currencies-a-portfolio-perspective
   - OA PDF: https://www.bayes.citystgeorges.ac.uk/__data/assets/pdf_file/0018/171072/5.-Cenedese.pdf
   - Relevance: **3/5**
   - Findings: classifies currencies by risk-state hedging value from a portfolio view; positions
     GBP relative to true safe havens (JPY/CHF/USD) — GBP is partial/funding, not pure haven.
   - Why it matters: calibrates GBP's risk-off beta sign — essential when GBP is the funding leg
     versus an EM target in our flow model.

7. **Carry funding and safe haven currencies: a threshold regression approach**
   - Authors: (see JIMF) · Year: 2015 · Venue: Journal of International Money & Finance
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560615001205
   - OA PDF: PAYWALLED (ScienceDirect)
   - Relevance: **3/5**
   - Findings: separates safe-haven appreciation from carry-unwind appreciation via thresholds;
     low-rate currencies (incl. GBP in some regimes) appreciate in crises as funding unwinds.
   - Why it matters: gives a regime-threshold method to tell *funding-unwind* GBP moves from
     *fundamental* moves — directly portable to our risk-regime detection.

---

## 5. ScienceDirect / paywalled queue

To retrieve (institutional / ScienceDirect access needed):

- **UK Foreign Direct Investment in uncertain economic times**, JIMF 2024 —
  https://www.sciencedirect.com/science/article/pii/S0261560624001190 (PAYWALLED)
- **Carry funding and safe haven currencies: a threshold regression approach**, JIMF 2015 —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560615001205 (PAYWALLED)
- **Voting with their money: Brexit and outward investment by UK firms**, J. Int. Economics —
  https://www.sciencedirect.com/science/article/pii/S0014292120300325 (PAYWALLED)
- **Navigating uncertainty: the effects of Brexit on FDI in the UK**, J. Applied Economics 2025 —
  https://www.tandfonline.com/doi/full/10.1080/15140326.2025.2484960 (OA — Taylor & Francis open)
- **Brexit and Foreign Investment in the UK**, JRSS Series A 2019 —
  https://academic.oup.com/jrsssa/article/182/2/559/7070176 (check OA status)
- CEPR Discussion Paper underlying the "tale of two financial centres" VoxEU column — locate the
  formal DP number on cepr.org (link not confidently identified).

### Verification notes
- EWU is confirmed (iShares MSCI United Kingdom ETF, NYSE Arca). EWUS / FLGB / HEWU exist but
  AUM not re-verified here.
- Foreign-equity-ownership "~57% (2022)" is from ONS via FactSet/LSEG secondary sources — confirm
  against the primary ONS "Ownership of UK Quoted Shares" release before quoting precisely.
- Gilt foreign-holding share (~28-31%, ~40% ex-BoE) from DMO/BoE/OMFIF secondary; confirm exact
  vintage in the BoE "holdings by sector" series.
- BoE WP No.1019 author list cited from memory as Pinter et al. — confirm authors on the PDF cover.
