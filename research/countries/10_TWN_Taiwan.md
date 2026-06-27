# Taiwan (TWN) — Gravity Country Dossier

> Scope: Taiwan-specific capital-flow microstructure and empirical literature only. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF/order-flow theory) lives in the global clusters and is deliberately excluded here.
> One-line thesis for the algo: **Taiwan is the cleanest "foreign-flow → price" laboratory in EM Asia** — daily, exchange-published foreign net-buy data; foreigners own ~half the float and are the marginal equity buyer; the *bond* channel is nearly closed, so the cross-border flow signal is overwhelmingly **equity-driven**, with a distinctive **life-insurer FX-hedging feedback loop** that makes TWD a flow-amplified currency.

---

## 1. Market structure (foreigner view)

**FX regime & convertibility.** The New Taiwan Dollar (TWD/NTD) is a **managed float**, tightly steered by the Central Bank of the Republic of China (CBC, "Taiwan central bank"). The current account is convertible, but the **capital account is administered**: portfolio inflows must be registered, and the CBC actively "smooths" the TWD — it is repeatedly named in the US Treasury FX report and signed a bilateral statement with US Treasury (2025) pledging not to manipulate. There is **no onshore deliverable forward market freely open to offshore players**; instead Taiwan runs a distinctive split:
- **Onshore DF/NDF**: NTD non-deliverable forwards (NDF) are restricted — permitted only between domestic authorized banks and their overseas branches/head offices, not freely to offshore speculators.
- **Offshore NTD NDF**: an active offshore NDF market exists (foreign banks dominate it); CBC let domestic banks' overseas branches enter from Sept 2014 to compete. This makes TWD a **partially offshore-traded currency where the CBC controls the onshore fix** — foreigners hedging Taiwan equity exposure often use the offshore NDF.
- Practical foreigner takeaway: you can get TWD exposure spot/NDF, but the CBC is a permanent counterparty near the close and can lean against flow.

**Equity market.** Main board = **Taiwan Stock Exchange (TWSE)**; index = **TAIEX (TWSE Capitalization Weighted Stock Index)**. Tech-heavy (TSMC alone is a huge index weight). Approx market cap **~US$2.5 trillion (2025)**, one of the largest EM/Asia ex-Japan markets. Foreign-investability:
- QFII abolished — quotas/ceilings on offshore institutional portfolio investment were **removed in 2003**. Today foreign portfolio investors face **no aggregate ownership ceiling** except in a short list of restricted/strategic sectors (telecom, media, some utilities).
- Foreign investors must register (FINI/FIDI framework; offshore foreign institutional/individual investors).
- Foreign ownership is structurally huge: **foreigners hold ~49% of total TWSE market capitalization** and account for **~30–35% of average daily trading value** (state.gov 2025/26 climate statement; TWSE). Foreigners are effectively the **marginal price-setter** in Taiwan equity.
- Index membership: **MSCI Taiwan / MSCI Emerging Markets** (large weight), **FTSE TWSE Taiwan 50**. The US-listed single-country proxy is **iShares MSCI Taiwan ETF — ticker EWT** (NYSE Arca, launched 2000, tracks MSCI Taiwan 25/50). EWT is the primary offshore single-country flow vehicle.

**Government bond market (the closed channel).** Central government bonds trade mostly OTC / on **Taipei Exchange (TPEx)**. Critical for the algo: **foreign holdings of Taiwan government bonds (TGBs) are very small** — the investor base is domestic banks, **life insurers**, bills-finance corporations and the postal system; foreigners are a marginal presence. Reasons: low TGB yields, registration friction, and CBC discouragement of "hot money" into fixed income (foreign-held cash parked in low-risk NTD instruments has historically been capped/scrutinized). Index membership: **Taiwan is NOT in JPM GBI-EM, NOT in FTSE WGBI, and NOT in Bloomberg Global Agg** (Taiwan is excluded from major global bond indices on accessibility grounds). **Implication: there is essentially no index-driven foreign bond flow into Taiwan — the cross-border flow signal is an equity story, not a rates story.**

---

## 2. Foreign-flow data sources

This is Taiwan's superpower for a flow algo: the exchange publishes foreign net-buy **daily** and free.

- **TWSE "Trading Value of Foreign & Other Investors" (three-investor / institutional breakdown)** — daily foreign net buy/sell in TWD, split foreign vs. investment-trust (domestic mutual funds) vs. dealers.
  `https://www.twse.com.tw/en/trading/foreign/bfi82u.html`
- **TWSE Daily Foreign Shareholding by stock / by industry** (foreign held-share %, ceiling, room remaining per stock):
  `https://www.twse.com.tw/en/trading/foreign/mi-qfiis-cat.html`
- **TWSE Foreign Investment overview / Fact Book** (cumulative foreign holdings, share of mkt cap):
  `https://www.twse.com.tw/en/about/company/factbooks.html`
- **TPEx (Taipei Exchange) Foreign & Institutional Investors Trading Summary** — same three-investor breakdown for the OTC/emerging board:
  `https://www.tpex.org.tw/en-us/mainboard/trading/major-institutional/summary/day.html`
- **TAIFEX (Taiwan Futures Exchange)** — daily institutional/foreign open interest in **TAIEX futures**; foreigners often build futures positions *before* cash equity, so TAIFEX foreign OI is a documented **leading indicator** for cash flows.
  `https://www.taifex.com.tw/enl/eng3/`
- **CBC (central bank)** — FX historical data (daily), foreign-exchange reserves, balance-of-payments / portfolio-investment flows:
  `https://www.cbc.gov.tw/en/lp-4237-2.html`
- **Convenient packaged series (TWD vs. cumulative foreign net buy)** — MacroMicro:
  `https://en.macromicro.me/series/5637/net-amount-foreign-investor-accumulated`
- **US-listed single-country ETF flow proxy:** **EWT** (iShares MSCI Taiwan) — use creation/redemption + AUM/flow as an offshore sentiment gauge.

**Best single flow source = TWSE daily "Trading Value of Foreign & Other Investors" (bfi82u)** — it is the highest-frequency, exchange-authoritative, free foreign net-buy series in the whole EM-Asia universe and maps almost 1:1 onto next-day TAIEX/TWD pressure.

---

## 3. Country-specific drivers (what actually moves Taiwan flows / FX / yields / equities)

1. **The semiconductor / TSMC cycle = the master driver.** Foreign equity flow into Taiwan is largely a **global tech / AI-capex bet** expressed through TSMC and the chip supply chain. Global semis up-cycle → foreign inflows → TAIEX up + TWD up. This is the dominant signal; Taiwan equity beta ≈ global tech beta.
2. **Foreigners are the marginal buyer.** With ~49% of market cap and ~1/3 of turnover foreign-held, **daily foreign net-buy directly forecasts next-day TAIEX returns** (positive feedback + price impact, documented below). Domestic retail (huge, dominant by *account count*) systematically *loses* to foreigners.
3. **TWD is a flow-amplified currency via the life-insurer hedging loop (Taiwan-unique).** Taiwan life insurers hold **~US$700bn+ of foreign (mostly USD fixed-income) assets**, historically **under-hedged (~hedge ratio ~50% or less)**. When TWD strengthens (e.g., the **May 2025 surge: TWD +~8% in two days**), insurers scramble to add USD hedges, **selling USD/buying TWD**, which *amplifies* the appreciation — a reflexive feedback loop. NDF hedging costs spiked toward ~14%. The FSC/CBC repeatedly adjust accounting/hedging rules to relieve this. **For the algo: a foreign-equity-inflow shock into Taiwan can trigger a non-linear TWD squeeze via insurer hedging — the FX move can overshoot the flow.**
4. **CBC smoothing / intervention** caps and lags TWD moves intraday; the central bank leans against rapid appreciation, so TWD often "pent up" and then jumps (regime of suppressed vol then bursts).
5. **Closed bond channel** → almost no foreign rates flow; TGB yields driven by domestic banks/insurers and CBC policy, largely **decoupled** from the foreign portfolio signal. Don't model Taiwan like an Indo/SA "bond-inclusion" story.
6. **Political / cross-Strait risk** as a tail driver — Taiwan equity shows jump-intensity spikes around cross-Strait tension and presidential elections (Lin-Lee-Chiu jump models); risk-off → foreign outflow + TWD weakness.
7. **Index rebalancing events** (MSCI Taiwan weight changes, FTSE) mechanically move foreign flow on rebalance dates.
8. **Futures lead cash:** foreign TAIFEX positioning often leads cash equity net-buy by a day or so — a usable lead-lag.

---

## 4. Key papers

1. **Just How Much Do Individual Investors Lose by Trading?** — Barber, Lee, Liu, Odean (2009), *Review of Financial Studies* 22(2). Link: https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf — **OA PDF (author copy)**. Relevance **5/5**. Findings: complete TWSE trading record (all investors, 1995–1999); individuals lose ~3.8pp/yr (aggregate losses >2% of Taiwan GDP); institutions gain ~1.5pp/yr and **foreign institutions capture ~half of institutional profits**. Why it matters: hard proof that **foreigners are the informed, winning side** in Taiwan — the flow you want to follow.
2. **Do Individual Day Traders Make Money? Evidence from Taiwan** — Barber, Lee, Liu, Odean (2004 WP; later "The cross-section of speculator skill," 2014 *JFM*). Link: http://www.econ.yale.edu/~shiller/behfin/2004-04-10/barber-lee-liu-odean.pdf — **OA PDF**. Relevance **4/5**. Findings: most day traders lose; only a tiny skilled cohort persists; retail churn is the liquidity that institutions/foreigners harvest. Why it matters: characterizes the domestic counterparty to foreign flow.
3. **Structural changes in foreign investors' trading behavior and the corresponding impact on Taiwan's stock market** — Lin, Lee, Chiu (2008), *Research in International Business and Finance*. Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC7148904/ — **OA (PMC full text; publisher PDF paywalled)**. Relevance **5/5**. Findings: two structural breaks in foreign net purchases (Oct-1998, Mar-2003); as foreign access liberalized, foreign flow became **stabilizing** (reduces volatility) not destabilizing; jump-intensity rises on cross-Strait political shocks. Why it matters: tells the algo that foreign flow's volatility sign **flips with the liberalization regime** and is politically jump-prone.
4. **The price impact of foreign institutional herding on large-size stocks in the Taiwan stock market** — (2013), *Review of Quantitative Finance and Accounting* 38. Link: https://link.springer.com/article/10.1007/s11156-011-0244-1 — **PAYWALLED (Springer)**. Relevance **5/5**. Findings: significant foreign **herding** with measurable **price impact on large caps**; intra-year **positive-feedback trading**; foreigners buy what domestic institutions sell. Why it matters: confirms foreign flow is *directional and price-moving*, concentrated in large caps (TSMC-type names) — exactly where the algo trades.
5. **Foreign investors' trading behavior and market conditions: Evidence from Taiwan** — (2019), *Journal of Multinational Financial Management* 52–53. Link: https://www.sciencedirect.com/science/article/abs/pii/S1042444X19300490 — **PAYWALLED (ScienceDirect)**. Relevance **5/5**. Findings: foreign performance/edge is **state-dependent** — foreigners outperform when the market deviates from equilibrium and in stress (2008–09 "financial tsunami"); edge fades in calm/non-event periods. Why it matters: the foreign-flow signal is strongest in volatile/dislocated regimes — condition the algo on market state.
6. **The trading behavior of foreign, domestic institutional, and domestic individual investors: Evidence from the Taiwan stock market** — Chen, Wang, et al. (2012), *Pacific-Basin Finance Journal* 20. Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X12000200 — **PAYWALLED (ScienceDirect)**. Relevance **5/5**. Findings: three-investor decomposition; foreigners are momentum/positive-feedback traders with predictive content; domestic individuals are contrarian losers. Why it matters: validates the **three-investor breakdown** (exactly the TWSE bfi82u columns) as the modeling unit.
7. **Has the Asian crisis changed the role of foreign investors in emerging equity markets: Taiwan's experience** — (2005), *Research in International Business and Finance / Int. Rev. Econ & Finance*. Link: https://www.sciencedirect.com/science/article/abs/pii/S1059056005000298 — **PAYWALLED (ScienceDirect)**. Relevance **4/5**. Findings: post-1997-crisis foreign role shifted; relaxed restrictions changed flow-return dynamics. Why it matters: regime-awareness for long backtests.
8. **Why and how do foreign institutional investors outperform domestic investors in futures trading: Evidence from Taiwan** — Chuang et al. (2019), *Journal of Futures Markets* 39(3). Link: https://onlinelibrary.wiley.com/doi/abs/10.1002/fut.21975 — **PAYWALLED (Wiley)**. Relevance **4/5**. Findings: foreign edge in TAIFEX futures driven more by **information advantage** than order-submission strategy; persists in stress. Why it matters: supports using **TAIFEX foreign OI as a leading flow signal**.
9. **The impact of foreign institutional traders on price efficiency: Evidence from the Taiwan futures market** — (2015), *Pacific-Basin Finance Journal* 36. Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X1500061X — **PAYWALLED (ScienceDirect)**. Relevance **4/5**. Findings: foreign futures traders improve price efficiency / carry information into prices. Why it matters: foreign flow in derivatives → cash price discovery; futures lead.
10. **Do foreign institutions outperform in the Taiwan options market?** — (2015), *Journal of International Money and Finance* 56. Link: https://www.sciencedirect.com/science/article/abs/pii/S1062940815000923 — **PAYWALLED (ScienceDirect/Elsevier)**. Relevance **3/5**. Findings: foreign institutions have predictive/informational edge in TAIEX options. Why it matters: corroborates pervasive foreign information advantage across the whole Taiwan complex.
11. **Foreign versus domestic institutional ownership and stock price synchronicity in Taiwan** — (2024), *Financial Markets and Portfolio Management* 38(2). Link: https://ideas.repec.org/a/kap/fmktpm/v38y2024i2d10.1007_s11408-023-00441-2.html — **PAYWALLED (Springer)**. Relevance **3/5**. Findings: foreign ownership lowers price synchronicity (more firm-specific information impounded). Why it matters: foreign presence changes the cross-sectional info structure the algo trades against.
12. **Market states and institutional herds: evidence from the Taiwan stock market** — (2025), *Cogent Economics & Finance*. Link: https://www.tandfonline.com/doi/full/10.1080/23322039.2025.2571399 — **OA (Cogent, open access)**. Relevance **4/5**. Findings: institutional/foreign herding varies by market state (bull vs bear), firm size, and investor type; herding in favored stocks always, un-favored only in bear markets. Why it matters: recent, state-conditional herding map for the flow signal.
13. **The Influence of Foreign Portfolio Investment on Domestic Stock Returns: Evidence from Taiwan** — (2013), *International Journal of Business and Finance Research* 7(3). Link: https://ideas.repec.org/a/ibf/ijbfre/v7y2013i3p1-11.html — likely **OA via IBF/RePEc**. Relevance **4/5**. Findings: foreign portfolio flows have positive contemporaneous and predictive effect on TAIEX returns. Why it matters: direct flow→return estimate, the core algo relationship.
14. **The portfolio flows of international investors** — Froot, O'Connell, Seasholes (2001), *Journal of Financial Economics* 59(2). Link: https://www.tarunramadorai.com/TarunPapers/instflows_january2007_total.pdf — **OA PDF (working copy)**. Relevance **3/5** (44-country incl. Taiwan; borderline global — included because Taiwan is a headline EM case and flows→price sensitivity is largest in EM). Findings: inflows forecast future EM returns; positive-feedback trading; large price sensitivity to inflows. Why it matters: cross-country benchmark for the Taiwan flow→price elasticity.

---

## 5. ScienceDirect / paywalled queue

Items to pull full text via institutional access / publisher (not direct-PDF-linkable):

- Foreign institutional **herding price impact** on large caps — Springer, RQFA 2013 — DOI 10.1007/s11156-011-0244-1.
- **Foreign investors' trading behavior and market conditions** — ScienceDirect, J. Multinational Financial Mgmt 2019 — S1042444X19300490.
- **Trading behavior of foreign / domestic institutional / individual investors** — ScienceDirect, Pacific-Basin Finance J 2012 — S0927538X12000200.
- **Has the Asian crisis changed the role of foreign investors… Taiwan** — ScienceDirect 2005 — S1059056005000298.
- **Why/how foreign institutions outperform in futures** — Wiley, J. Futures Markets 2019 — 10.1002/fut.21975.
- **Foreign institutional traders & price efficiency in TAIFEX** — ScienceDirect, Pacific-Basin Finance J 2015 — S0927538X1500061X.
- **Do foreign institutions outperform in the Taiwan options market?** — ScienceDirect, JIMF 2015 — S1062940815000923.
- **Foreign vs domestic institutional ownership & price synchronicity** — Springer, FMPM 2024 — 10.1007/s11408-023-00441-2.
- (Verify) **Analyst responses to MSCI Taiwan Index additions** — Wiley, Rev. Financial Economics 2012 — index-rebalance flow angle, worth pulling.
