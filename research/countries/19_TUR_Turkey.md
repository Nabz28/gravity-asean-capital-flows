# Turkey (TUR) — Gravity Country Dossier

> Scope: Turkey-only capital-flow microstructure + the best country-specific empirical
> studies. Global/methodology canon (push-pull surveys, Diebold-Yilmaz, carry, ETF/order-flow
> theory) lives in the global clusters — not repeated here.

## 1. Market structure (foreigner view)

**FX regime & convertibility.** The Turkish lira (TRY) is a **free-floating, fully convertible**
currency. There are **no formal capital controls** on portfolio inflows/outflows — foreigners can
repatriate capital, dividends and proceeds without approval. This is unusual for a large EM and
makes TRY a deep, liquid, **fully onshore-deliverable** market; the **onshore spot/forward market
is the primary venue**, though an active **offshore TRY swap/NDF-style market** historically existed
in London. A defining episode: in 2020 the CBRT/BDDK effectively **choked the offshore lira swap
market** (caps on banks' swap/forward/options TRY provision to non-residents — at one point ~1% of
bank capital), creating a wedge between onshore and offshore funding and stranding some foreign
positions. So while *de jure* convertible, **TRY liquidity for foreigners is policy-contingent**
and has been throttled in stress. Inflation has run ~40–75% YoY through the 2021–24 cycle, and TRY
has depreciated secularly; **carry is enormous but FX-loss risk dominates** total return.

**Equity.** Exchange = **Borsa Istanbul (BIST)**. Main index = **BIST 100 (XU100)**, a free-float
market-cap-weighted index of the 100 largest names; **BIST 30 (XU030)** is the liquid/derivatives
benchmark. **No foreign-ownership limits** on listed equities for the general market — foreigners can
own 100% (carve-outs only in strategic sectors: broadcasting, aviation, ports, etc.). Total equity
market cap ≈ **USD 250–370bn** (highly USD-volatile because the index is TRY-denominated against a
depreciating lira — TRY market cap rises while USD market cap can fall). **Foreign investors hold
roughly 35–40% of the BIST free float** (down from a historic ~65% pre-2018), but contribute a much
smaller share of daily *volume* (~15%) — i.e. **foreigners are the marginal owner, domestic retail is
the marginal trader.** This split is central: foreign flow moves the *price level / ownership stock*,
domestic retail dominates intraday *churn*.

**Government bonds (local-currency / "GDDS / DİBS").** Issued by the **Ministry of Treasury and
Finance**; settled at MKK. Foreign access is **fully open** (no quota). Turkey **is a member of the
J.P. Morgan GBI-EM Global Diversified** index (one of ~19–20 constituents; subject to the standard
10% cap / 1% floor, with a 15%/4% diversified variant introduced 2025) — so passive EM-local-debt
funds carry a structural TRY allocation. Turkey is **not in the FTSE WGBI** (that index is for
developed/high-grade markets) and is rated sub-investment-grade. **Foreign holding share of domestic
govt bonds is small and very cyclical**: it collapsed from ~25–30% pre-2013 (taper tantrum) to a
**~5–10% trough in 2020–23**, then recovered toward ~7–10%+ in the 2024–25 disinflation re-rating.
Because the foreign base is *thin*, marginal non-resident flow has an outsized impact on the long end
and the term premium (see Akıncı/CBRT paper below).

## 2. Foreign-flow data sources

The single best feature of Turkey for a flow-detection algo: **multiple official, high-frequency,
free, foreigner-specific series.**

- **CBRT (TCMB) Securities Statistics — WEEKLY non-resident holdings.** The Central Bank publishes
  **weekly** non-resident holdings of (a) **government domestic debt securities**, (b) **equities**,
  (c) corporate bonds — in both stock (USD/TRY) and **net flow** terms. This is the canonical
  bond-flow series quoted in the press ("non-residents bought a net $XXXm of domestic govt debt this
  week"). Access via **EVDS** (Electronic Data Delivery System, evds2.tcmb.gov.tr) — free API with a
  key. **THIS IS THE PRIMARY FLOW-DATA SOURCE for bonds & equity stock.**
  - Page: https://www.tcmb.gov.tr/wps/wcm/connect/EN/TCMB+EN/Main+Menu/Statistics/Monetary+and+Financial+Statistics/Securities+Statistics
  - Weekly money & banking stats also carry the headline non-resident numbers.
- **Borsa Istanbul / MKK (Merkezi Kayıt İstanbul, the CSD).** MKK custodies all securities and
  publishes the **foreign-investor ownership ratio** and portfolio value (e.g. ~37% of BIST, ~USD
  74bn, ~29k foreign investors as of late 2024), plus geographic breakdown (US is the largest foreign
  bloc). Borsa Istanbul Datastore sells **member/customer-type traded-value breakdowns** ("transactions
  on behalf of foreign banks/brokerages/individuals") — the cleanest **equity foreign net-buy** proxy.
  - MKK system statistics: https://www.mkk.com.tr/en/data-services/system-statistics
  - BIST market-data products: https://www.borsaistanbul.com/en/sayfa/2727/market-data-products
- **CBRT Balance of Payments / IIP** — monthly portfolio-investment liabilities (equity vs debt),
  for lower-frequency confirmation.
- **US-listed single-country ETF = `TUR`** — **iShares MSCI Turkey ETF** (BlackRock; tracks MSCI
  Turkey IMI 25/50). This is the **best real-time, US-hours proxy for foreign appetite into Turkish
  equity** — its premium/discount, creation/redemption flow, and price (vs the TRY-priced underlying)
  are directly tradable signals. There is also a UCITS version (IE00B1FZS574). No liquid US-listed
  single-country Turkey *bond* ETF; use EM-local-debt ETFs (EMLC/VanEck, EBND) where Turkey is a sleeve.

## 3. Country-specific drivers

What empirically moves Turkish foreign flows / TRY / yields / equity:

1. **CBRT policy-rate credibility / real rate.** The dominant switch. The 2021–23 ultra-low-rate
   "Erdoğanomics" period drove foreigners *out* (foreign bond share to ~1%); the **mid-2023 pivot**
   (policy rate 8.5% → 50% by Mar-2024, holding ~46–50% into 2025) drove the **re-rating and foreign
   re-entry**. Foreign flow is a *step-function* of perceived orthodoxy, not a smooth carry trade.
2. **Real / expected inflation & disinflation trajectory.** Pull factor; expected-inflation change &
   inflation uncertainty proxy domestic risk (Akıncı/CBRT term-premium paper).
3. **Global risk-off (VIX, MOVE, US 10y, DXY, Fed path).** Classic push; Turkey is among the
   highest-beta EMs to global financial conditions because of its **structural current-account deficit /
   external-financing need** — sudden stops hit hard (2018, 2020).
4. **FX reserves adequacy & the offshore-swap plumbing.** Net reserves, swap-line usage, and the
   on/offshore TRY funding wedge gate *how much* foreign capital can actually move; the 2020 swap
   throttle is the canonical microstructure shock.
5. **Political-risk / institutional shocks** (central-bank governor sackings, snap policy reversals,
   geopolitical headlines) produce abrupt, idiosyncratic foreign exits — a fat-tail driver less
   present in peer EMs.
6. **Index events** — GBI-EM weight changes and MSCI reviews move passive TRY allocation.

For the algo: **TUR ETF flow + CBRT weekly non-resident bond/equity net-buy are the two cleanest,
highest-frequency foreign-flow signals; the price consequence shows up first in TRY, then the long
bond, then BIST.** Note the documented **negative-feedback** behaviour of foreigners (they buy local
dips in rising/unstable markets) — flow and contemporaneous return can be *negatively* correlated,
unlike a naive momentum prior.

## 4. Key papers

1. **The interaction between foreigners' trading and emerging stock returns: Evidence from Turkey**
   — Bekaert-style flow study; authors incl. **Hasan F. Baklaci et al.**, *Emerging Markets Review* (2012).
   Link: https://www.sciencedirect.com/science/article/abs/pii/S1566014112000283 — PAYWALLED (ScienceDirect).
   Relevance **5/5**. Findings: (i) net foreign flows **forecast future market returns but not individual
   stock returns**; (ii) foreigners' price impact is **permanent → trades carry information**; (iii)
   evidence of negative-feedback trading vs past local returns. *Why it matters:* directly validates that
   aggregate foreign net-buy is a leading signal for the BIST level — the core Gravity hypothesis.

2. **Do Foreigners Act as Positive Feedback Traders in Turkey?** — Cüneyt Akar, *ISE Review* 10(39),
   2008. Link: https://ideas.repec.org/a/bor/iserev/v10y2008i39p59-66.html — OA (RePEc abstract; ISE Review OA).
   Relevance **4/5**. Findings: unidirectional causality **returns → net foreign volume**; foreigners are
   **negative-feedback traders** (buy after declines) in the ISE. *Why it matters:* warns that flow and
   contemporaneous return can be negatively correlated — the sign convention matters for the model.

3. **Term premium in Turkish lira interest rates: The role of foreign investors' share** —
   (Akıncı / Gürkaynak / CBRT authors), *Central Bank Review* / earlier CBRT WP **No. 19/33**, 2019/2024.
   Links: paper https://www.sciencedirect.com/science/article/pii/S221484502400005X — PAYWALLED;
   WP (likely OA PDF) https://ideas.repec.org/p/tcb/wpaper/1933.html .
   Relevance **5/5**. Findings: (i) decomposes TRY yields into expected-rate + term premium; (ii) term
   premium is **countercyclical**, driven by expected inflation and **the share of foreign investors in
   the bond market** (sample mean share ~15.7%); (iii) premium ranges −3 to +8pp. *Why it matters:* gives
   the explicit channel — foreign bond share → term premium → long-yield — for trading the bond leg.

4. **Turkish currency crunch: Examining behavior across investor types** — *Journal of International
   Money & Finance* (2023). Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443123000288
   — PAYWALLED (ScienceDirect). Relevance **5/5**. Findings: decomposes the 2018/2021 lira-crisis trading
   by investor type; foreign vs domestic, institutional vs retail behave asymmetrically in the sudden stop;
   identifies who leads the exit. *Why it matters:* models the *price consequence* of a foreign sudden stop
   in TRY — the tail event Gravity must trade.

5. **The impacts of foreign portfolio flows and monetary policy responses on stock markets … COVID-19:
   Evidence from Turkey** — *Borsa İstanbul Review* / Elsevier OA (2021).
   Link: https://www.sciencedirect.com/science/article/pii/S2214845021000545 — **OPEN ACCESS** (Borsa
   Istanbul Review, gold OA). Relevance **4/5**. Findings: both foreign portfolio flows (foreign retention
   share) and CBRT responses move the BIST index; **foreign-flow effect > monetary-policy effect**.
   *Why it matters:* quantifies flow elasticity of the equity index — sizing input for the equity leg.

6. **An Empirical Examination of Bilateral Interaction Between Foreign Investors' Trading and Returns
   in Turkey** — Hasan F. Baklaci, *ISE Review* 11(42), 2009.
   Link: https://ideas.repec.org/a/bor/iserev/v11y2009i42p35-58.html — OA (ISE Review).
   Relevance **4/5**. Findings: bidirectional dynamics between foreign trading and returns; foreigners act
   as **liquidity providers / net buyers during crisis-volatility spikes** (e.g. Asian crisis). *Why it
   matters:* foreigners stabilize on dips — informs contrarian flow positioning.

7. **Foreign Investors and Noise Trade in Istanbul Stock Exchange** — (Turkish microstructure authors),
   working paper / ResearchGate (mid-2010s).
   Link: https://www.researchgate.net/publication/286359973_Foreign_Investors_and_Noise_Trade_in_Istanbul_Stock_Exchange
   — link uncertain (RG self-archive). Relevance **3/5**. Findings: tests whether foreign flow is
   informed vs noise; foreigners largely informed, domestic retail noisier. *Why it matters:* supports
   treating foreign net-buy as a signal rather than noise.

8. **Behavior and Effects of Foreign Investors on Istanbul Stock Exchange** — ResearchGate working paper.
   Link: https://www.researchgate.net/publication/256066628_Behavior_and_Effects_of_Foreign_Investors_on_Istanbul_Stock_Exchange
   — link uncertain. Relevance **3/5**. Findings: foreigners >98% institutional; historically held ~65% of
   free float but ~15% of volume; sophisticated style-switching. *Why it matters:* the ownership-vs-volume
   asymmetry that defines BIST flow microstructure.

9. **Emerging Market Local Currency Bond Yields and Foreign Holdings** — IMF WP 14/29 (Ebeke & Lu);
   Turkey is a core sample country. Link: https://www.imf.org/external/pubs/ft/wp/2014/wp1429.pdf —
   **OPEN ACCESS (IMF PDF).** Relevance **4/5** (Turkey-relevant, multi-country). Findings: higher
   foreign holding share → lower yields in normal times but **greater yield/volatility sensitivity in
   stress** (taper-tantrum amplification). *Why it matters:* the foreign-share → yield-fragility mapping
   for the Turkish bond leg.

10. **Foreign participation in the local currency bond market (Turkey chapter)** — BIS Papers No. 113,
    ch. on Turkey (CBRT contribution). Link: https://www.bis.org/publ/bppdf/bispap113_h.pdf — **OPEN
    ACCESS (BIS PDF).** Relevance **4/5**. Findings: central-bank's own account of the non-resident base,
    its collapse post-2013, and plumbing/market-maker structure of TRY govt debt. *Why it matters:*
    authoritative microstructure of who holds Turkish bonds and how flows clear.

11. **Foreign Currency Balance Sheets in Türkiye: Exposure and Interconnectedness** — IMF WP 2023/132.
    Link: https://www.elibrary.imf.org/view/journals/001/2023/132/article-A001-en.xml — **OPEN ACCESS.**
    Relevance **3/5**. Findings: maps FX assets/liabilities by sector (CBRT+TÜİK+BDDK data); the
    dollarization/FX-mismatch that amplifies sudden stops. *Why it matters:* the balance-sheet channel
    behind TRY's flow-driven fragility.

12. **The interaction between foreigners' trading and emerging stock returns (working version / RG)** —
    companion self-archive. Link: https://www.researchgate.net/publication/257626293 — link uncertain.
    Relevance **4/5** (same result set as #1). *Why it matters:* potential OA route to #1's tables.

13. **Modeling 2018 currency crisis of Turkey: A balance-of-payments approach** — *Economics Bulletin*
    (2022). Link: https://ideas.repec.org/a/ebl/ecbull/eb-22-00170.html — OA (Economics Bulletin).
    Relevance **3/5**. Findings: BoP-flow model linking external factors to excess TRY depreciation /
    sudden stop. *Why it matters:* structural model of the flow→FX consequence Gravity trades.

## 5. ScienceDirect / paywalled queue

- The interaction between foreigners' trading and emerging stock returns: Evidence from Turkey —
  *Emerging Markets Review* (2012). https://www.sciencedirect.com/science/article/abs/pii/S1566014112000283
- Turkish currency crunch: Examining behavior across investor types — *J. Int. Money & Finance* (2023).
  https://www.sciencedirect.com/science/article/abs/pii/S1042443123000288
- Term premium in Turkish lira interest rates: The role of foreign investors' share — *Central Bank
  Review* (2024). https://www.sciencedirect.com/science/article/pii/S221484502400005X
  (try OA CBRT WP 19/33: https://ideas.repec.org/p/tcb/wpaper/1933.html)
- The impacts of foreign portfolio flows and monetary policy responses … COVID-19: Turkey — *Borsa
  İstanbul Review* (2021) — likely GOLD OA, confirm:
  https://www.sciencedirect.com/science/article/pii/S2214845021000545

### Confirmed open-access PDFs (see .urls.txt)
- IMF WP 14/29 (Ebeke & Lu) — local-currency yields & foreign holdings.
- BIS Papers No. 113 Turkey chapter — foreign participation in local-currency bond market.
- IMF WP 2023/132 — FX balance sheets in Türkiye (elibrary, OA xml; PDF via imf.org).
