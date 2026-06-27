# Thailand (THA) — Gravity Country Dossier

> Scope: Thailand-specific capital-flow microstructure and empirical literature ONLY. Global/methodology canon (push-pull surveys, Diebold-Yilmaz, carry, ETF mechanics, order-flow theory) lives in the global clusters and is deliberately NOT repeated here. This file should let a future reader fully reconstruct how foreign portfolio flows enter/exit Thailand across FX, equity and bonds, where the measured flow series live, and which country-specific studies are worth reading.

---

## 1. Market structure (foreigner view)

### FX — THB convertibility & regime
- **Regime:** Managed float ("managed/dirty float") supervised by the **Bank of Thailand (BOT)**. THB is *partially convertible*; the BOT runs an explicit, long-standing campaign to **kill the offshore baht market** so it cannot fuel speculation (legacy of the 1997 attack on the peg).
- **Onshore vs offshore split (critical for a flow algo):**
  - Onshore THB is accessible to non-residents only through **Non-Resident Baht Accounts**: **NRBA** (general) and **NRBS** (Non-Resident Baht Account for **Securities** — the conduit for portfolio investment). There is also an **SNA** (Special Purpose Non-Resident Baht Account) for THB loans / THB-denominated securities issuance.
  - **Balance cap:** outstanding balance per non-resident across NRBA/NRBS is capped (historically **THB 200 million** per non-resident, aggregated across onshore institutions) — an explicit anti-speculation rail.
  - **NDF market:** Onshore financial institutions are **prohibited from undertaking NDF transactions**. Non-residents therefore express directional THB views **offshore via USD/THB NDFs and CFDs**. This means a meaningful chunk of foreign positioning is *invisible to onshore data* and shows up offshore — relevant when the onshore spot looks calm but NDF points diverge.
  - BOT limits THB lending by domestic banks to non-residents without an underlying trade/investment reason, to make large speculative short-THB positions hard to fund.
- **Implication for Gravity:** the cleanest observable "flow → price" channel onshore is the **securities** channel (NRBS funding equity/bond purchases). Pure FX speculation is pushed offshore (NDF), so an onshore-only FX flow proxy understates foreign positioning during stress.

### Equity — foreign-ownership limits & the NVDR mechanism
- **Exchange:** **Stock Exchange of Thailand (SET)**; smaller growth board **mai (Market for Alternative Investment)**.
- **Main index:** **SET Index** (broad); **SET50 / SET100** are the liquid large-cap subsets foreigners trade.
- **Approx market cap:** SET total market cap on the order of **~USD 0.5 trillion (~THB 17–18 trillion)** — one of ASEAN's largest.
- **Foreign Business Act + per-company foreign limits:** most SET-listed companies carry sector/company **foreign-ownership limits** (commonly ~25–49%). Shares trade on three boards: **Local board**, **Foreign board**, and via **NVDRs**.
- **NVDR (Non-Voting Depository Receipt) — the defining Thai microstructure feature:**
  - Issued by **Thai NVDR Company Ltd** (a SET subsidiary, est. 2000). An NVDR carries **identical economic rights** (price, dividends) to the underlying ordinary share but **no voting rights**.
  - It exists specifically to let foreigners gain economic exposure **once the foreign limit on the local/foreign board is exhausted**. NVDR holdings do **not** count against the company foreign limit.
  - Consequence for a flow algo: **a large share of "foreign" buying is intermediated through NVDRs**, and NVDR trading is reported separately. SET's "investor type" net-buy series (Foreign) and the NVDR series together are the truest read on foreign equity demand. Treating only the Foreign-board print understates real foreign flow.

### Government bonds — foreign access & index membership
- **Access:** Foreigners buy Thai government bonds (LB-series / loan bonds, T-bills, BOT bonds) through the **NRBS** account; settlement via Thailand Securities Depository. No quota system comparable to China's; access is relatively open.
- **Tax:** Historically **15% withholding tax** on interest/discount/capital gains for non-resident institutions on corporate paper; for **government / government-agency bonds**, non-resident withholding tax on interest has at times been **exempted** (treatment has changed over time — verify the current rule before trading the carry).
- **Index membership:**
  - Thailand is **NOT in FTSE WGBI** (does not meet WGBI inclusion at the relevant size/access thresholds historically) — confirm current status.
  - Thailand **IS a constituent of the J.P. Morgan GBI-EM Global Diversified** family — a major passive/benchmark anchor for foreign THB-bond demand. Rebalances and weight changes here are a mechanical foreign-flow driver.
  - Not a standalone MSCI bond consideration; MSCI matters on the equity side (Thailand is an MSCI Emerging Markets equity constituent).
- **Approx foreign-holding share (govt bonds):** non-residents have historically held **~14–18%** of outstanding government bonds (≈16% reported end-2020), **but contribute ~half of secondary-market turnover** — i.e. foreigners are a small share of the *stock* but dominate the *flow*, which is exactly why they lead yields.

---

## 2. Foreign-flow data sources

| Series | Publisher | What it is | Where |
|---|---|---|---|
| **Equity foreign net buy/sell (daily & cumulative)** | SET — "Market statistics → Investor type" | Daily net value by investor type: **Foreign / Local Institution / Proprietary (broker) / Local Individual**. The canonical equity flow tape. | https://www.set.or.th/en/market/statistics/investor-type |
| **NVDR trading** | Thai NVDR Co. (SET) | Daily NVDR buy/sell/net by stock — captures foreign economic demand routed around foreign limits | https://www.set.or.th/nvdr/en/ |
| **Non-resident bond flows (daily)** | **ThaiBMA** — "Non-resident Flows" | Daily NR net buy/sell of Thai bonds, split short-term vs long-term; plus NR holding outstanding | https://www.thaibma.or.th/EN/Market/NR/NRDaily.aspx |
| **Govt bond yield curve / indices** | ThaiBMA | Official Thai govt benchmark yield curve + ThaiBMA Bond Index | https://www.thaibma.or.th/EN/Market/Index/BondIndex.aspx |
| **FX regulations / NRBA-NRBS rules / reserves** | Bank of Thailand | Exchange-control rules, anti-speculation measures, official reserves, BOP/portfolio-flow statistics | https://www.bot.or.th/en/our-roles/financial-markets/foreign-exchange-regulations/ |
| **Balance-of-payments portfolio investment** | BOT statistics | Monthly/quarterly registered portfolio inflow/outflow (equity + debt) | https://www.bot.or.th/en/statistics.html |
| **US-listed single-country ETF** | BlackRock / iShares | **THD = iShares MSCI Thailand ETF** (tracks MSCI Thailand IMI 25/50). AUM ~USD 0.26bn, ER 0.59%, inception 2008. Daily creation/redemption + premium/discount = a clean offshore proxy for US-investor THB-equity demand. | https://www.ishares.com/us/products/239688/ishares-msci-thailand-capped-etf |

**Best single flow source for our algo:** the **SET investor-type daily Foreign net-buy series** (free, daily, long history) for equities, paired with **ThaiBMA daily non-resident bond flows** for the rates leg. THD ETF flows/premium give the offshore/US-investor cross-check.

---

## 3. Country-specific drivers

What empirically moves Thai foreign flows / THB / yields / SET:

- **Foreign order flow is itself a momentum/positive-feedback engine.** Across FX, equity AND bonds (Krohn-Sushko-Synsatayakul 2023; Phansatan et al. 2012), foreigners trade momentum; local financials follow with a lag (amplifying), non-financials provide liquidity. Foreign order-flow innovations **predict returns** but the predictability is **not from macro fundamentals** — a structural reason Thai prices can decouple from local fundamentals when foreigners dominate.
- **Foreigners "lead" the bond market through information, not size.** In govt bonds, NR are ~16% of stock but ~50% of turnover and **lead medium/long yields** because they are perceived better-informed (Koosakul / PIER 2016). So NR bond flow is a *leading* signal for THB yields.
- **Global risk sentiment (VIX / risk-on-off) dominates inflows.** BOT's own analysis: rising global risk sentiment, expected THB volatility and Thai inflation **reduce** foreign inflows into both bond and stock markets; expected growth, expected THB appreciation, and a widening THB–US policy-rate differential **increase** inflows.
- **Carry / yield differential (THB vs US):** positive on inflows but empirically *mixed* on the spot exchange rate — the rate differential does not always show a clean significant link to THB level (several Thai studies find terms-of-trade and reserves more robust for the THB/USD level).
- **Foreign selling >> foreign buying for volatility.** Foreign *sales* (not purchases) have the highest explanatory power for SET/equity volatility despite being a small share of turnover (Wang 2007) — asymmetric impact, important for risk sizing.
- **Forced fund flows / fire-sale channel.** Redemptions at developed-market global EM funds force mechanical selling of Thai positions independent of Thai fundamentals (Jotikasthira-Lundblad-Ramadorai 2012) — a "push" / co-ownership-spillover transmission Thailand is exposed to via EPFR-tracked funds and via GBI-EM / MSCI EM index membership.
- **Sentiment.** Investor sentiment forecasts returns in both SET and mai; on the smaller **mai** board sentiment also drives foreign flows (French & Li 2017).
- **Policy / capital-control regime shifts are large, discrete drivers.** The **Dec-2006 30% URR** (unremunerated reserve requirement) triggered an immediate ~−15% SET crash on announcement; lifted Mar-2008. Any re-introduction of macroprudential FX measures is a step-change in the flow environment.
- **THB is a regional risk-proxy / "Asia beta."** THB co-moves with regional EM-Asia currencies; idiosyncratic decoupling tends to be temporary.

---

## 4. Key papers

1. **Foreign investor feedback trading in an emerging financial market** — Krohn, Sushko, Synsatayakul — 2023 — *BIS Working Papers No. 1154*.
   Link: https://www.bis.org/publ/work1154.htm · OA PDF: https://www.bis.org/publ/work1154.pdf · Relevance **5/5**.
   - Uses granular Thai order-flow data **across FX, equity AND fixed income** simultaneously — exactly our cross-asset frame.
   - Foreigners momentum-trade; locals follow with a lag (amplify); non-financials provide liquidity. Foreign order-flow innovations predict returns *not* from macro fundamentals.
   - Momentum profitability rises with foreign inflows; heavy foreign presence reduces the weight of local fundamentals.
   - *Why it matters:* the single most on-target paper — validates building a cross-asset foreign-order-flow momentum signal for THB.

2. **Investor type trading behavior and trade performance: Evidence from the Thai stock market** — Phansatan, Powell, Tanthanongsakkun, Treepongkaruna — 2012 — *Pacific-Basin Finance Journal* 20(1).
   Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X11000424 · PAYWALLED (ScienceDirect) · Relevance **5/5**.
   - Foreigners = positive-feedback/momentum traders and good *short-term market timers* but weak at security selection (macro edge, not micro).
   - Individuals are contrarian, gain on selection but lose on timing; foreigners have a market-timing informational advantage.
   - *Why it matters:* tells us the foreign signal is a **market-level/timing** signal, not stock-specific — use aggregate foreign net-buy, not single-name.

3. **Friends or Foes: Foreign Flows in the Thai Government Bond Market** — Koosakul (Jakree) — 2016 — *PIER Discussion Paper No. 30/2016*.
   Link: https://www.pier.or.th/abridged/2016/17/ · likely OA via PIER · Relevance **5/5**.
   - NR are small share of bond stock but ~half of turnover and **lead medium/long govt-bond yields**.
   - Leadership stems from *perceived information advantage*, not transaction size; foreigners aid price discovery but raise fragility.
   - *Why it matters:* justifies using NR bond flow (ThaiBMA) as a **leading indicator for THB yields**.

4. **Foreign equity trading and emerging market volatility: Evidence from Indonesia and Thailand** — Jian-Xin Wang — 2007 — *Journal of Development Economics* 84(2):798–811.
   Link: https://www.sciencedirect.com/science/article/abs/pii/S0304387806000605 · SSRN PDF: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=900259 · Relevance **5/5**.
   - Foreign trading (esp. **foreign selling**) has the highest explanatory power for market volatility despite small turnover share.
   - Within-group (foreign-foreign, local-local) trading is often *negatively* related to volatility.
   - *Why it matters:* size risk asymmetrically — foreign outflows are the volatility driver; weight downside flow heavier.

5. **Sentiment, foreign equity flows, and returns: Evidence from Thailand's stock markets** — French & Li — 2017 — *Research in International Business and Finance* 42:816–831.
   Link: https://www.sciencedirect.com/science/article/abs/pii/S0275531916303129 · RePEc: https://ideas.repec.org/a/eee/riibaf/v42y2017icp816-831.html · PAYWALLED (ScienceDirect) · Relevance **4/5**.
   - Sentiment forecasts returns in both SET and mai; on **mai** sentiment also drives foreign flows.
   - Notably finds **no clean causal pressure of foreign equity flows on returns** in their setup — a useful counter-result to over-fitting flow→return.
   - *Why it matters:* tempers naive "foreign buy ⇒ price up"; sentiment is a co-driver to control for.

6. **Asset Fire Sales and Purchases and the International Transmission of Funding Shocks** — Jotikasthira, Lundblad, Ramadorai — 2012 — *Journal of Finance* 67(6).
   Link: https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.2012.01780.x · OA PDF: https://www.tarunramadorai.com/TarunPapers/IntlAssetFireSales.pdf · Relevance **4/5** (Thailand is one of the EMs in the EPFR sample).
   - DM-fund investor flows force mechanical EM trades ("fire sales/purchases") that move EM prices, correlations, betas — a *push* / co-ownership spillover channel.
   - *Why it matters:* models the forced-flow transmission Thailand inherits via GBI-EM/MSCI EM membership and EPFR-tracked global funds.

7. **A reexamination of capital controls' effectiveness: Recent experience of Thailand** — (Thai 2006 URR study) — 2011 — *International Review of Economics & Finance* (S1049-0078).
   Link: https://www.sciencedirect.com/science/article/abs/pii/S1049007811001084 · ResearchGate: https://www.researchgate.net/publication/254407972 · PAYWALLED · Relevance **4/5**.
   - The 30% URR reduced *net* inflows and shifted composition toward long-term, but failed to fully stabilize the THB or curb short-term external debt.
   - *Why it matters:* the canonical Thai capital-control natural experiment — a regime-shift dummy for any THB flow model.

8. **The spillover effects of unremunerated reserve requirements: Evidence from Thailand** — 2014 — *Journal of Banking & Finance* (S0378-4266).
   Link: https://www.sciencedirect.com/science/article/abs/pii/S0378426614001046 · PAYWALLED · Relevance **3/5**.
   - URR had cross-market/asset spillovers; THB onshore became more stable but not isolated from regional Asian FX.
   - *Why it matters:* documents how a THB-targeted control leaks across assets — relevant to cross-asset contagion modelling.

9. **Unremunerated reserve requirements, exchange rate volatility, and firm value** — 2012 — *Journal of International Money & Finance* (S1042-4431).
   Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443112000984 · PAYWALLED · Relevance **3/5**.
   - Links the 2006 URR / THB volatility to Thai firm value — micro evidence of the control's real cost.
   - *Why it matters:* shows the policy-shock channel propagating into equity valuations.

10. **Determinants of capital inflows into Asia: the relevance of contagion effects as push factors** — 2010 — *Emerging Markets Review* (S1566-0141).
    Link: https://www.sciencedirect.com/science/article/abs/pii/S1566014110000142 · PAYWALLED · Relevance **3/5** (Thailand in the Asia panel).
    - Contagion/push factors materially drive inflows into Asian EMs incl. Thailand, esp. in crisis.
    - *Why it matters:* supports a global-push block in the Thai flow model.

11. **What are the determinants of capital inflows to Thailand?** — Bank of Thailand — 2013 — *Monetary Policy Report box (Q2 2013)*.
    Link: https://www.bot.or.th/content/dam/bot/documents/en/our-roles/monetary-policy/mpc-publication/monetary-policy-report/mpr-box/MPR_2013_Q2_BOX1.pdf · OA PDF · Relevance **4/5**.
    - BOT's own decomposition: expected growth, expected THB appreciation, THB–US rate differential → inflows; global risk sentiment (VIX), expected THB vol, Thai inflation → outflows.
    - *Why it matters:* central-bank-blessed driver set for THB equity+bond inflows — a ready feature list.

12. **Thailand's experiences with rising capital flows** — Bank of Thailand staff — 2008 — *BIS Papers No. 44*.
    Link: https://www.bis.org/publ/bppdf/bispap44w.pdf · OA PDF · Relevance **3/5**.
    - Practitioner account of how BOT manages surges, the NRBA/NRBS rails, and offshore-baht containment.
    - *Why it matters:* primary-source description of the exact plumbing our flow proxies sit on.

13. **Managing Capital Flows: The Case of Thailand** — Kanit Sangsubhan — 2008 — *ADBI Discussion Paper No. 95*.
    Link: https://www.adb.org/sites/default/files/publication/156734/adbi-dp95.pdf · OA PDF · Relevance **3/5**.
    - Post-1997 narrative of Thai capital-flow management, the 2006 URR rationale and reversal.
    - *Why it matters:* context for regime dummies and the policy-reaction-function of BOT.

14. **Equity Fund Flows and the Stock Market Returns over Business Cycle in Thailand** — 2024 — *Development Economic Review (NER, Thai journal)*.
    Link: https://so06.tci-thaijo.org/index.php/NER/article/view/275807 · likely OA (TCI) · Relevance **3/5**.
    - Feedback-trader hypothesis for foreign fund flow↔return holds **mainly in recessions** (state-dependent).
    - *Why it matters:* flow→return coupling is regime-dependent — argues for a business-cycle gate in the signal.

15. **Portfolio Flows, Global Risk Aversion and Asset Prices in Emerging Markets** — IMF Working Paper WP/14/156 — 2014.
    Link: https://www.imf.org/external/pubs/ft/wp/2014/wp14156.pdf · OA PDF · Relevance **3/5** (Thailand in EM panel).
    - Global risk aversion (VIX) is a first-order driver of EM portfolio flows and asset prices.
    - *Why it matters:* anchors the VIX/global-risk block; Thailand sits in the sample.

---

## 5. ScienceDirect / paywalled queue

Papers needing institutional/ScienceDirect/publisher access (fetch full text later):

- Phansatan et al. 2012, *Pacific-Basin Finance Journal* — https://www.sciencedirect.com/science/article/abs/pii/S0927538X11000424
- French & Li 2017, *Research in Int'l Business & Finance* — https://www.sciencedirect.com/science/article/abs/pii/S0275531916303129
- A reexamination of capital controls' effectiveness (Thailand 2006), *Int'l Review of Econ & Finance* 2011 — https://www.sciencedirect.com/science/article/abs/pii/S1049007811001084
- Spillover effects of URR (Thailand) 2014, *J. Banking & Finance* — https://www.sciencedirect.com/science/article/abs/pii/S0378426614001046
- URR, exchange-rate volatility, and firm value 2012, *J. Int'l Money & Finance* — https://www.sciencedirect.com/science/article/abs/pii/S1042443112000984
- Determinants of capital inflows into Asia (contagion/push) 2010, *Emerging Markets Review* — https://www.sciencedirect.com/science/article/abs/pii/S1566014110000142
- Wang 2007, *J. Development Economics* — https://www.sciencedirect.com/science/article/abs/pii/S0304387806000605 (OA SSRN copy exists, see urls.txt)

### Uncertain / verify-before-cite
- **PIER DP 30/2016 (Koosakul) direct PDF** — abridged page confirmed at pier.or.th/abridged/2016/17/; the full DP PDF URL on pier.or.th was not verified — locate before treating as a direct link.
- **Thai-bond non-resident withholding-tax exemption** — treatment has changed over time; confirm the *current* rule with BOT/Revenue Dept before sizing carry.
- **FTSE WGBI Thailand status** — Thailand historically excluded; verify current inclusion list before assuming benchmark demand.
