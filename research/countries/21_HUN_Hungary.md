# Hungary (HUN) — Gravity Country Dossier

> Scope: Hungary-specific capital-flow microstructure + best country-specific empirical
> studies. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF, order-flow
> theory) lives in the global clusters and is deliberately NOT repeated here.
> Hungary is the textbook "high-yield CEE carry/local-bond" target: a freely convertible
> EU currency (HUF) with a deep, foreign-heavy local government bond market, a thin but
> foreign-dominated equity float, and a forint whose moves are driven by global risk
> appetite + EU-funds/rule-of-law politics. For the algo this is one of the cleanest
> "foreign flow → local-bond yield + FX" laboratories in the dataset, with unusually
> good measured-flow data (AKK/MNB nonresident holdings, daily).

---

## 1. Market structure (foreigner view)

**FX — HUF (Hungarian forint).**
- **Regime:** Free-floating since Feb 2008 (the ±15% band vs EUR was abolished). Fully
  convertible, no capital controls; Hungary is an EU member (not euro area). HUF is
  onshore-deliverable and freely tradable offshore — **there is no meaningful NDF market**;
  EUR/HUF spot + FX swaps are the liquid instruments (the EUR/HUF FX-swap market is the
  funding backbone for foreign HUF-bond positions). Reference pair is **EUR/HUF** (USD/HUF
  is a cross). Forint has repeatedly traded in the 400–420/EUR, 350–390/USD zone in
  2024–25 — among the weakest historical levels — making it a high-beta risk-sentiment
  currency.
- **Rates:** MNB policy rate has been among the highest in the EU (base rate cut from a
  peak of 13% / 18% effective overnight in 2022–23 toward ~6.5% by 2025), keeping the
  forint a high-carry CEE currency.

**Equity — Budapest Stock Exchange (BSE / BÉT), main index BUX.**
- **BUX** = free-float-cap-weighted blue-chip index, ~12–16 constituents (max 25),
  ~58% of domestic equity market cap. Dominated by four names: **OTP Bank** (by far the
  largest weight), **Richter Gedeon** (pharma), **MOL** (oil & gas), **Magyar Telekom**;
  plus 4iG, OPUS.
- **Total BSE market cap ≈ HUF 21 trillion** (~USD 55–60bn equivalent), tiny and
  concentrated — 3rd largest in CEE but liquidity is shallow.
- **Foreign-ownership mechanism:** No general foreign-ownership ceiling on listed equities;
  full access via KELER (CSD/clearing). Free float is **heavily foreign-held** — OTP Bank
  foreign ownership has historically run very high (peaked ~78% in 2019, ~55–67% range
  since). So the BUX float is effectively a foreign-investor instrument. **Caveat:** a
  separate FDI-screening regime (Act LVIII/2020, extended through 2024–26) can require
  government approval for acquisitions in "strategic" sectors — relevant to control stakes,
  not to portfolio/BUX trading.

**Government bonds — HGBs (Magyar Államkötvény / MÁK), issuer ÁKK (AKK, Government Debt
Management Agency).**
- **Foreign access:** Open. HUF-denominated HGBs settle via KELER and are
  Euroclear-linked; foreign investors buy local-currency HGBs freely plus FX Eurobonds.
- **Index membership:** Hungary is a **JPM GBI-EM Global Diversified** constituent
  (local-currency EM benchmark) — this is the dominant passive channel for foreign HGB
  demand. Hungary is **NOT** in FTSE WGBI or in developed-market bond indices (WGBI
  requires accessibility level 2 + ~USD50bn eligible size + DM-grade; Hungary is the EM
  local-currency bucket). MSCI classifies Hungary equities as **Emerging Market**.
- **Foreign-holding share:** Nonresidents hold a **large slice of HUF central-government
  debt** — historically peaked near ~50% of marketable HUF debt around 2011–12, then was
  deliberately pushed down by the MNB **Self-Financing Programme (Apr-2014 → 2016)**, which
  reduced external vulnerability by getting domestic banks to absorb HGBs. The foreign
  share fell to roughly the ~20–35% range thereafter and rebuilt with high yields in
  2023–25. **AKK now caps the nonresident share** of forint-denominated debt at a maximum
  of **50%** for 2024 and 2025 — an explicit policy ceiling that matters for flow modeling.

---

## 2. Foreign-flow data sources

**Best measured-flow source for the algo → MNB / ÁKK nonresident HGB holdings (daily/weekly).**
The single most decision-useful Hungary series is the **nonresident holding of forint
government securities**, published by ÁKK and by the MNB securities statistics. This is a
true *measured* foreign-flow series (level + change), far cleaner than balance-of-payments
estimates, and it is exactly the variable that prior literature (Csávás–Szabó below) found
co-moves with EUR/HUF and FX-swap spreads. **Use Δ(nonresident HGB holdings) as the
primary foreign-flow regressor.**

- **ÁKK (akk.hu)** — Government Debt Management Agency. Publishes ownership structure of
  government securities (resident vs nonresident), financing plans, Debt Management Outlook
  (e.g. "Debt Management Outlook 2025", Dec 2024), and the 50% nonresident cap policy.
  https://akk.hu/
- **MNB securities statistics** — holdings of securities issued by Hungarian residents,
  resident/nonresident split, central-government breakdown; statistical database at
  https://statisztika.mnb.hu/statistical-topics/securities . MNB press release (2025)
  confirms nonresident holdings of Hungarian securities rose HUF 4,572bn (+17%) in 2024.
- **MNB balance-of-payments / financial-account statistics** — portfolio-investment
  flows (debt & equity), the macro cross-check.
- **Budapest Stock Exchange (bse.hu / bet.hu)** — turnover and listing data; KELER is the
  CSD/clearing layer. NOTE: BSE does not publish a clean daily *foreign net-buy* equity
  tape comparable to Korea/Taiwan/Thailand — foreign equity flow into Hungary is best
  proxied via MNB portfolio-equity flows + single-name foreign-ownership disclosures.
- **US-listed single-country ETF:** **NONE currently active.** The old **iShares MSCI
  Hungary ETF (NYSE: EWH? — no)**; the historical single-country product was *iShares MSCI
  Hungary* but it is **not a live, liquid US listing** today. Practical liquid proxies:
  domestic **OTP Fund Management BUX ETF** and the **Expat Hungary BUX UCITS ETF**
  (ISIN BGHUBUX01189) — both track BUX but are EU-listed, not US. For a tradable US ETF
  signal, Hungary only appears inside broad EM/EM-Europe baskets (e.g. iShares MSCI Emerging
  Markets **EEM**, Vanguard **VWO**), so there is no clean single-country US-ETF
  creation/redemption flow signal for Hungary. **Flag: model Hungary off bond-holding +
  GBI-EM/EM-bond-fund flows, not off a single-country ETF.**

---

## 3. Country-specific drivers

What empirically moves Hungary foreign flows / HUF / yields / equities:

1. **Global risk appetite (VIX / EM risk-on-off).** Hungary is a high-beta CEE risk proxy;
   nonresident HGB holdings and EUR/HUF move with global risk sentiment and EM local-bond
   fund flows (GBI-EM driven). Risk-off → foreign HGB selling + HUF weakness, fast.
2. **EU-funds / rule-of-law politics — the Hungary-specific idiosyncratic driver.** The
   EC withheld ~€17–22bn of EU funds over rule-of-law conditionality (frozen end-2022).
   News on fund release/freeze is a *first-order* forint and HGB catalyst that is largely
   orthogonal to global EM risk — a genuine country alpha factor for the algo.
3. **MNB policy / real-rate carry.** Very high real rates (held high partly for political/
   currency-stability reasons) are the carry magnet; rate-cut surprises or dovish
   communication weaken HUF and can prompt foreign HGB rotation.
4. **Sovereign rating & spread.** Hungary sits at the BBB-/BBB margin; rating actions and
   CDS/asset-swap spread moves drive foreign HGB demand. In stress (2008, 2011–12) foreign
   investors dumped HGBs and bid Hungarian CDS when cash bonds became illiquid.
5. **Domestic-absorption policy (Self-Financing Programme + 50% nonresident cap).** A
   structural, Hungary-specific damper: the MNB/ÁKK deliberately substitute domestic-bank
   demand for foreign demand, so the foreign-holding share is partly *policy-administered*,
   not purely market-driven — important regime variable for the flow model.
6. **EUR/HUF FX-swap basis.** Foreign HGB positions are funded in the EUR/HUF swap market;
   swap-spread blowouts (2008–09) coincide with foreign-holding declines — a useful
   leading microstructure stress indicator.
7. **CEE co-movement / contagion.** Hungary trades as a CEE-3 bloc with Poland (PLN/POLGBs)
   and Czechia; spillovers from Germany/US/EM and intra-CEE contagion raise correlations in
   turbulent periods (relevant for cross-sectional hedging in the algo).

---

## 4. Key papers

1. **Customer order flow, information and liquidity on the Hungarian foreign exchange market**
   — Gereben, Á.; Gyomai, G.; Kiss M., N. (2006), MNB Working Paper 2006/8.
   Link: https://ideas.repec.org/p/mnb/wpaper/2006-8.html · OA PDF:
   https://www.econstor.eu/bitstream/10419/83563/1/518714616.pdf
   Relevance **5/5**. Findings: (a) signed customer **order flow explains EUR/HUF**
   fluctuations; (b) **foreign customers' order flow carries the price-relevant
   information**, while domestic customers supply liquidity; (c) FX microstructure works in
   an EM setting. Why it matters: direct empirical proof that *foreign* order flow, not
   domestic, is the price-mover in HUF — the core premise of our algo.

2. **Macroeconomic announcements, communication and order flow on the Hungarian FX market**
   — Gereben, Á.; Gyomai, G.; Kiss M., N. (2009), MNB WP 2009/3.
   Link: https://ideas.repec.org/p/mnb/wpaper/2009-3.html
   Relevance **4/5**. Findings: news/communication shocks transmit to EUR/HUF partly *via*
   order flow; foreign flow intensifies around macro releases. Why it matters: tells us
   when (around scheduled news) foreign-flow → price elasticity is highest.

3. **Hungarian forint FX swap spreads during and beyond crisis times** — Novák, Zs.; Sereg, N. (2022),
   *Journal of International Studies* 15(1).
   Link: https://www.jois.eu/files/2_1133_Novak.pdf (OA PDF).
   Relevance **4/5**. Findings: EUR/HUF FX-swap spreads driven by TED spread, **changes in
   foreigners' HUF government-bond holdings**, and daily EUR/HUF moves; swap stress recurs
   in crises. Why it matters: links the *funding* leg (swap basis) to the *flow* leg
   (foreign HGB holdings) — a leading stress signal for our positions.

4. **Determinants of Sovereign Bond Spreads in Emerging Markets: Local Fundamentals and
   Global Factors vs. Ever-Changing Misalignments** — Csonto, B.; Ivaschenko, I. (2013),
   IMF Working Paper WP/13/164.
   Link/OA PDF: https://www.imf.org/external/pubs/ft/wp/2013/wp13164.pdf
   Relevance **4/5** (Hungary in CEE EM panel). Findings: global factors dominate spreads
   short-run, fundamentals long-run; stronger fundamentals → lower sensitivity to global
   risk aversion. Why it matters: justifies a global-risk regressor + a country-fundamental
   interaction term for HGB spreads.

5. **Investor sentiment and sovereign bonds** — Csonto, B. (2021), *Journal of
   International Money and Finance* 115, 102374.
   Link: https://ideas.repec.org/a/eee/jimfin/v115y2021ics0261560621000371.html
   OA: PAYWALLED (ScienceDirect).
   Relevance **4/5**. Findings: investor sentiment moves EM sovereign yields beyond
   fundamentals; sentiment-driven mispricing mean-reverts. Why it matters: supports a
   sentiment factor and mean-reversion overlay for HGB yield trades.

6. **Emerging Market Local Currency Bond Yields and Foreign Holdings** — Ebeke, C.;
   Lu, Y. (2014/15), IMF WP 14/29 (publ. *J. International Money & Finance*).
   Link/OA PDF: https://www.imf.org/external/pubs/ft/wp/2014/wp1429.pdf
   Relevance **5/5** (Hungary explicitly in the EM panel). Findings: **rising foreign
   holdings lower local yields in calm times but raise yield volatility / outflow risk in
   stress**; the foreign-holding share is a double-edged vulnerability metric. Why it
   matters: this is the quantitative backbone for using Δ(nonresident HGB share) as both a
   yield predictor and a tail-risk gauge — central to Gravity.

7. **Syllignakis, M.; Kouretas, G. (2011): Dynamic correlation analysis of financial
   contagion: Evidence from the Central and Eastern European markets** — *International
   Review of Economics & Finance* 20(4).
   Link: https://ideas.repec.org/a/eee/reveco/v20y2011i4p717-732.html · OA: PAYWALLED.
   Relevance **4/5**. Findings: DCC-GARCH on CEE (incl. Hungary) vs US/Germany/Russia;
   conditional correlations spike in crises (herding/contagion). Why it matters: quantifies
   when Hungary equity de-couples vs co-moves with CEE/DM — informs cross-sectional hedging.

8. **Sovereign credit risk premium in Hungary (CDS-based)** — Varga, L. (2009),
   MNB Bulletin.
   OA PDF: https://mnb.hu/letoltes/varga-angol-0908.pdf
   Relevance **4/5**. Findings: when the HGB market lost liquidity in 2008, investors who
   could not sell cash bonds bid Hungarian **sovereign CDS**, decoupling CDS from cash;
   foreign selling drove the spread. Why it matters: in stress, CDS leads cash — a
   tradeable early-warning channel for HGB positions.

9. **Trends in the liquidity of Hungarian financial markets — what does the MNB's new
   liquidity index show?** — Páles, J.; Varga, L. (2008), MNB Bulletin 3(1).
   Link: https://ideas.repec.org/a/mnb/bullet/v3y2008i1p44-51.html · OA PDF:
   https://www.mnb.hu/letoltes/mnb-bull-2008-04-judit-pales-lorant-varga-en.pdf
   Relevance **3/5**. Findings: constructs an aggregate market-liquidity index for HUF
   FX/bond/equity markets; liquidity dries up jointly in stress. Why it matters: a
   liquidity-state variable to gate position sizing.

10. **Albert, et al. (2024): Do ECB's rate hikes have spillover effects on the Hungarian
    BUBOR and the EUR/HUF exchange rate? A five-variable VAR (Diebold-Yilmaz spillover).**
    *Journal of Corporate Accounting & Finance* (Wiley).
    Link: https://onlinelibrary.wiley.com/doi/10.1002/jcaf.22716 · OA: PAYWALLED.
    Relevance **3/5** (Hungary-specific application). Findings: ECB policy spills to BUBOR
    and EUR/HUF; Hungarian short rates and FX are externally driven. Why it matters:
    confirms an external-rate driver for the HUF/HGB block (use ECB/global-rate factor).

11. **Csávás, Cs.; Kollarik, A. (2016): The effects of the MNB's Self-Financing Programme**
    — MNB Bulletin / occasional analysis.
    Link (series): https://www.mnb.hu/en/publications/studies-publications-statistics/occasional-papers
    Relevance **4/5**. Findings: the Self-Financing Programme shifted HGB demand from
    foreigners to domestic banks, **lowering financing costs and the nonresident share**.
    Why it matters: documents the policy regime that makes Hungary's foreign-holding share
    partly administered — a key state variable / structural break for the flow model.

12. **Potentials and limitations of non-governmental forint-denominated bond issues by
    non-residents** — MNB study (ResearchGate copy).
    Link: https://www.researchgate.net/publication/227351159
    Relevance **2/5**. Findings: structural limits on foreign HUF-bond supply outside govt;
    foreigners did not raise aggregate HUF exposure over the decade. Why it matters:
    context for why nonresident exposure concentrates in HGBs, not corporates.

13. **Hungary In-Depth Review 2024 / Macroeconomic Imbalance Procedure** — European
    Commission, Economy & Finance (IP284, 2024).
    OA PDF: https://economy-finance.ec.europa.eu/document/download/efaf659e-7a26-4cbe-a427-dc82ea6b1a9d_en?filename=ip284_en.pdf
    Relevance **3/5**. Findings: external-vulnerability + EU-funds analysis; quantifies the
    rule-of-law fund freeze and its forint/financing implications. Why it matters: source
    for the EU-funds idiosyncratic-driver factor.

> Also worth pulling for context (not full entries): MNB *Debt Management Outlook 2025*
> (akk.hu, Dec 2024) for the explicit 50% nonresident cap and financing plan; UniCredit GSS
> *Market Profile Hungary Jan-2025* for settlement/custody mechanics (KELER, Euroclear).

---

## 5. ScienceDirect / paywalled queue

Fetch full text / PDF later (no confident free direct-PDF link found):

- **Csonto, B. (2021)** "Investor sentiment and sovereign bonds", *J. International Money
  & Finance* 115:102374 — ScienceDirect. https://doi.org/10.1016/j.jimonfin.2021.102374
- **Syllignakis & Kouretas (2011)** "Dynamic correlation analysis of financial contagion:
  CEE markets", *Int. Review of Economics & Finance* 20(4):717-732 — ScienceDirect.
  https://doi.org/10.1016/j.iref.2011.01.006
- **Albert et al. (2024)** ECB→BUBOR/EUR-HUF Diebold-Yilmaz VAR, *J. Corporate Accounting
  & Finance* — Wiley. https://doi.org/10.1002/jcaf.22716
- **Ebeke & Lu** journal version (if used over the IMF WP): *J. International Money &
  Finance* — ScienceDirect (IMF WP1429 is the OA fallback).
- **Csávás & Kollarik (2016)** Self-Financing Programme effects — confirm exact MNB
  Bulletin issue/PDF on mnb.hu (occasional-papers index above).
- **Varga (2009) CDS premium** — confirm full MNB Bulletin PDF (varga-angol-0908.pdf is the
  bulletin article; OA above, verify completeness).
