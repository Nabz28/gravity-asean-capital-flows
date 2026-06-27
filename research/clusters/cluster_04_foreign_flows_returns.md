# Cluster 04 — Foreign Investor Flows and Returns in EM/Asia

**Scope:** Empirical literature on how *foreign portfolio flows* relate to *returns* in emerging/Asian
markets — flow persistence, price impact, flow→return predictability, herding, positive-feedback
trading, and forced fire-sale flows. This is the empirical backbone for **Gravity-ASEAN**, which
detects foreign portfolio flows into ASEAN equities/bonds and trades the price consequence.

**Status legend:** OA PDF = free full text verified or near-verified; PAYWALLED = no free version
found (publisher gated); ScienceDirect = Elsevier-hosted, abstract-only without subscription.

**Count:** 17 papers. **With a free/OA full-text route:** 12.

---

## A. FOUNDATIONAL / SEED PAPERS

### 1. Richards (2005) — Big Fish in Small Ponds
- **Citation:** Richards, A.J. (2005). "Big Fish in Small Ponds: The Trading Behavior and Price Impact of Foreign Investors in Asian Emerging Equity Markets." *Journal of Financial and Quantitative Analysis* 40(1), 1–27.
- **Link:** https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/big-fish-in-small-ponds-the-trading-behavior-and-price-impact-of-foreign-investors-in-asian-emerging-equity-markets/E0BD453E7759C9FB2FA2999BAE20DE7B
- **OA PDF:** https://www.rba.gov.au/publications/rdp/2004/pdf/rdp2004-05.pdf  (RBA Research Discussion Paper RDP 2004-05 — verified direct PDF, 624KB)
- **Relevance:** 5/5
- **Key findings:** Aggregate daily foreign flows in 6 Asian EMs (Jakarta/JSX, Korea/KSE, Philippines/PSE, Thailand/SET, Taiwan/TWSE, Kosdaq) show strong **positive-feedback trading** w.r.t. both global and domestic equity returns. Price impact of foreigners' trading is **much larger** than earlier (Korea-only) estimates implied — a given net-flow shock moves prices substantially because foreigners are "big fish in small ponds." Flows are persistent.
- **Why it matters for our algo:** This is the closest single paper to Gravity-ASEAN's thesis and covers Indonesia explicitly. Establishes that (a) foreign net flows have measurable, sizable contemporaneous price impact in exactly our markets, and (b) flows are autocorrelated/persistent — so a detection signal has a tradeable horizon. Calibration reference for expected price-impact magnitude per unit net flow.
- **Method/Data:** Aggregate daily trade-level foreign buy/sell data per market; vector autoregression / impulse responses of returns to flows; positive-feedback regressions of flows on lagged returns.

### 2. Froot, O'Connell & Seasholes (2001) — The Portfolio Flows of International Investors
- **Citation:** Froot, K.A., O'Connell, P.G.J., & Seasholes, M.S. (2001). "The Portfolio Flows of International Investors." *Journal of Financial Economics* 59(2), 151–193.
- **Link:** https://ideas.repec.org/a/eee/jfinec/v59y2001i2p151-193.html  (publisher: ScienceDirect, paywalled — https://doi.org/10.1016/S0304-405X(00)00084-2)
- **OA PDF:** https://www.nber.org/papers/w6687  (NBER WP 6687, "The Portfolio Flows of International Investors, I" — gated NBER PDF but freely indexed; author copies circulate)
- **Relevance:** 5/5
- **Key findings:** Daily international portfolio flows into/out of 44 countries (1994–1998, State Street custodial data). Flows are **highly persistent** (strong positive autocorrelation). Flows are positive-feedback/trend-following w.r.t. past returns, and flows **forecast future returns**, especially in emerging markets. Inflows precede price rises; price impact appears non-transitory in EM.
- **Why it matters for our algo:** The canonical persistence + predictability result. Persistence is what makes a flow-detection signal exploitable: today's detected inflow predicts continued inflow and further price appreciation. Defines the State Street custodial-flow methodology that most later flow-return work (incl. our own detection design) imitates.
- **Method/Data:** State Street Bank custodial daily cross-border flows, 44 countries; VARs, persistence/autocorrelation tests, forecasting regressions of returns on flows.

### 3. Griffin, Nardari & Stulz (2004) — Daily Cross-Border Equity Flows: Pushed or Pulled?
- **Citation:** Griffin, J.M., Nardari, F., & Stulz, R.M. (2004). "Are Daily Cross-Border Equity Flows Pushed or Pulled?" *Review of Economics and Statistics* 86(3), 641–657. (NB: the seed listed RFS; the published venue is REStat.)
- **Link:** https://direct.mit.edu/rest/article-abstract/86/3/641/57484  (publisher gated)
- **OA PDF:** https://www.nber.org/papers/w9000  (NBER WP 9000 — freely indexed)
- **Relevance:** 5/5
- **Key findings:** Daily equity flows for 9 markets (incl. Korea, Taiwan, Thailand, Indonesia, Philippines). Flows are strongly related to **past local returns** (positive feedback) and to **lagged US/world returns** — i.e., partly "pushed" by global conditions and partly "pulled" by local performance. Inflows rise after host-market and global equity gains; flow does **not** strongly forecast future returns in all markets but is highly persistent.
- **Why it matters for our algo:** Directly informs the X-side of Gravity (global push factors: US returns, global risk) vs local pull. Tells us a detection model should condition foreign-flow expectations on lagged global equity/US returns, not just local price action. Same Asian market set as ours.
- **Method/Data:** Daily portfolio flows, 9 emerging/developed markets; VARs distinguishing push (global) vs pull (local) determinants.

### 4. Choe, Kho & Stulz (1999) — Do Foreign Investors Destabilize Stock Markets? (Korea 1997)
- **Citation:** Choe, H., Kho, B.-C., & Stulz, R.M. (1999). "Do Foreign Investors Destabilize Stock Markets? The Korean Experience in 1997." *Journal of Financial Economics* 54(2), 227–264.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X99000379  (ScienceDirect, paywalled)
- **OA PDF:** https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/0/30211/files/2016/05/foreign-investors-destabilize-13uo0br.pdf  (OSU author-hosted full text — verified downloadable PDF, 269KB) · NBER WP 6661: https://www.nber.org/papers/w6661
- **Relevance:** 5/5
- **Key findings:** Order/trade-level Korean data, Nov 1996–end 1997. Strong evidence of **herding** and **positive-feedback trading** by foreign investors *before* the crisis. During the crisis itself, herding falls and positive-feedback trading mostly disappears. Critically, the authors find **no evidence that foreign trading destabilized prices** or had a lasting adverse impact even during the crash — price impact is largely absorbed.
- **Why it matters for our algo:** The herding/feedback microstructure benchmark for Asia. Warns that the flow→return relationship is **regime-dependent**: feedback trading that is exploitable in normal times can break down in crises. Gravity-ASEAN should carry a crisis/regime flag that disables or inverts the naive momentum read.
- **Method/Data:** KSE intraday order and trade data by investor nationality; herding measures (LSV-style), feedback regressions, price-impact event analysis around the crisis.

### 5. Jotikasthira, Lundblad & Ramadorai (2012) — Asset Fire Sales and Purchases
- **Citation:** Jotikasthira, C., Lundblad, C.T., & Ramadorai, T. (2012). "Asset Fire Sales and Purchases and the International Transmission of Funding Shocks." *Journal of Finance* 67(6), 2015–2050.
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.2012.01780.x  (Wiley, paywalled)
- **OA PDF:** https://cdr.lib.unc.edu/downloads/xd07h290w?locale=en  (UNC Carolina Digital Repository — "InternationalAssetFireSales.pdf", verified public download) · record: https://cdr.lib.unc.edu/concern/articles/s7526p14k
- **Relevance:** 5/5
- **Key findings:** Investor flows into developed-market funds **force** those funds to rebalance their EM allocations. These forced ("fire-sale"/fire-purchase) trades are exogenous to EM fundamentals yet **move EM equity prices, raise cross-market correlations, and raise EM betas** to developed markets. Identifies a clean *non-information* channel from foreign fund flows to EM returns.
- **Why it matters for our algo:** This is the cleanest identification of the exact mechanism Gravity-ASEAN monetizes — a price consequence of foreign flows that is *not* driven by local news. Forced-flow pressure is predictable from upstream developed-market fund-flow data (EPFR-style), giving an *ex-ante* signal of impending ASEAN buy/sell pressure. Top design reference.
- **Method/Data:** Micro fund-level EM equity holdings + investor flows to the funds; instruments EM trades with fund-investor flows; panel regressions of EM returns/correlations/betas on forced flows.

### 6. Brennan & Cao (1997) — International Portfolio Investment Flows
- **Citation:** Brennan, M.J., & Cao, H.H. (1997). "International Portfolio Investment Flows." *Journal of Finance* 52(5), 1851–1880.
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1997.tb02744.x  (Wiley, paywalled)
- **OA PDF:** PAYWALLED — no clean free full text located; SSRN abstract https://papers.ssrn.com/sol3/papers.cfm?abstract_id=8339 ; UC Berkeley WP RPF-271 https://econpapers.repec.org/RePEc:ucb:calbrf:rpf-271
- **Relevance:** 4/5
- **Key findings:** Theory + evidence. When foreign investors are **less informed** than locals about the local market, rational learning makes foreigners **buy after high foreign-asset returns and sell after low returns** — i.e., information asymmetry *endogenously generates* positive-feedback trading and trend-chasing in cross-border flows. Empirically consistent with US net purchases of foreign equity rising with foreign returns.
- **Why it matters for our algo:** Supplies the *mechanism* (information asymmetry) behind the trend-chasing we exploit, and predicts feedback trading should be **stronger in opaque markets** — i.e., strongest in the least-transparent ASEAN names. Useful for cross-sectional signal weighting (lean harder on flow signals in low-disclosure stocks).
- **Method/Data:** Rational-expectations model with asymmetrically informed domestic vs foreign investors; supporting evidence from US cross-border equity flow data.

### 7. Bekaert & Harvey (2000) — Foreign Speculators and Emerging Equity Markets
- **Citation:** Bekaert, G., & Harvey, C.R. (2000). "Foreign Speculators and Emerging Equity Markets." *Journal of Finance* 55(2), 565–613.
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00220  (Wiley, paywalled)
- **OA PDF:** https://www.nber.org/papers/w6312  (NBER WP 6312, freely indexed) · related author full text (Bekaert–Harvey "Emerging markets finance"): https://people.duke.edu/~charvey/Research/Published_Papers/P83_Emerging_markets_finance.pdf
- **Relevance:** 4/5
- **Key findings:** Equity-market liberalizations (admitting foreign investors) **lower the cost of capital** and are associated with rising prices around liberalization, with **little systematic increase in volatility**. Foreign-investor access changes the level and dynamics of EM returns; integration matters for how flows price.
- **Why it matters for our algo:** Establishes the structural backdrop — foreign participation is *first-order* for ASEAN return dynamics, not a marginal effect. Important regime control: the flow-return relationship strengthens with the degree of market openness/integration, which varies across ASEAN venues and over time.
- **Method/Data:** Liberalization event dating across many EMs; regressions of cost of capital, returns, volatility, and integration measures on liberalization indicators.

---

## B. FLOW→RETURN DYNAMICS, PREDICTABILITY & PRICE PRESSURE

### 8. Froot & Ramadorai (2008) — Institutional Portfolio Flows and International Investments
- **Citation:** Froot, K.A., & Ramadorai, T. (2008). "Institutional Portfolio Flows and International Investments." *Review of Financial Studies* 21(2), 937–971.
- **Link:** https://academic.oup.com/rfs/article-abstract/21/2/937/1609654  (OUP, paywalled)
- **OA PDF:** https://www.tarunramadorai.com/TarunPapers/instflows_january2007_total.pdf  (author-hosted full text — verified downloadable PDF, 754KB) · NBER precursor "Information Content of International Portfolio Flows" WP 8472: https://www.nber.org/papers/w8472
- **Relevance:** 5/5
- **Key findings:** Weekly institutional cross-border flows, 25 countries, 1994–2002. Decomposes the flow–return link: in EM, **institutional flows forecast price returns**, and the price impact has a **transitory (price-pressure) component plus a permanent (fundamentals/information) component**. Closed-end-fund flows forecast price returns but not NAV — i.e., pure price pressure. Institutional flows track fundamentals more.
- **Why it matters for our algo:** Gives the decomposition Gravity-ASEAN needs: how much of the post-flow price move **reverses** (price pressure — trade the round-trip) vs **persists** (information — trade the drift). Determines holding-period design. Weekly-frequency analogue to the daily seed papers.
- **Method/Data:** State Street institutional flows (weekly, 25 countries); VAR decomposition of returns into expected-return vs price-pressure components; closed-end-fund NAV vs price comparison.

### 9. Bekaert, Harvey & Lumsdaine (2002) — Capital Flows and the Behavior of Emerging Market Equity Returns
- **Citation:** Bekaert, G., Harvey, C.R., & Lumsdaine, R.L. (2002). "The Dynamics of Emerging Market Equity Flows." *Journal of International Money and Finance* 21(3), 295–350. (NBER WP 6669 circulated as "Capital Flows and the Behavior of Emerging Market Equity Returns.")
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0261560602000482  (ScienceDirect, paywalled)
- **OA PDF:** https://www.nber.org/system/files/working_papers/w6669/w6669.pdf  (NBER WP 6669 — verified direct PDF)
- **Relevance:** 4/5
- **Key findings:** Net US equity flows into EMs are **persistent**, raise local returns contemporaneously, and are followed by a period of higher returns then partial reversal. Flows respond to (and help forecast) changes in expected returns, dividend yields, and the cost of capital; "structural breaks" in integration shift the flow-return relationship.
- **Why it matters for our algo:** Documents the **persistence + partial reversal** shape of the EM flow-return response at monthly frequency — the canonical impulse-response Gravity-ASEAN is trying to front-run. Confirms flows lead returns (not just coincident), supporting a predictive rather than purely contemporaneous signal.
- **Method/Data:** Monthly net US-to-EM equity flows; VARs, structural-break tests on integration; impulse responses of returns to flow shocks.

### 10. Ülkü & Weber (2014) — Identifying the Interaction between Foreign Investor Flows and Emerging Stock Market Returns
- **Citation:** Ülkü, N., & Weber, E. (2014). "Identifying the Interaction between Foreign Investor Flows and Emerging Stock Market Returns." *Review of Finance* 18(4), 1541–1581.
- **Link:** https://academic.oup.com/rof/article/18/4/1541/1606457  (OUP, paywalled)
- **OA PDF:** PAYWALLED — no clean free full text located (check SSRN / author pages; working-paper versions circulate). DOI: https://doi.org/10.1093/rof/rft030
- **Relevance:** 5/5
- **Key findings:** Introduces a **structural conditional correlation (SCC)** method to separate the *contemporaneous* two-way return–flow interaction from latent common drivers, using daily data from emerging markets (European + Asian). Finds significant **bilateral intraday interaction**: flows move returns *and* returns move flows within the day, plus shared latent drivers — so naive contemporaneous regressions overstate causal flow→return impact.
- **Why it matters for our algo:** Methodologically the most important caution for Gravity-ASEAN: foreign flow and return are *simultaneously* determined intraday, so a detection signal built on contemporaneous correlation will be contaminated by reverse causality (feedback trading). Their SCC identification is a candidate technique for cleanly estimating the *exploitable* (price-impact) component vs the feedback component.
- **Method/Data:** Daily net foreign flows + returns, several EMs; structural conditional correlation / structural-VAR identification of simultaneous interaction.

### 11. Boyer & Zheng (2009) — Investor Flows and Stock Market Returns
- **Citation:** Boyer, B.H., & Zheng, L. (2009). "Investor Flows and Stock Market Returns." *Journal of Empirical Finance* 16(1), 87–100.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0927539808000455  (ScienceDirect, paywalled)
- **OA PDF:** PAYWALLED — SSRN abstract https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1838594 (working-paper versions circulate)
- **Relevance:** 3/5
- **Key findings:** US 1952–2004. Significant **positive contemporaneous relation** between aggregate stock-market returns and flows from mutual funds and **foreign investors**; foreign-investor flow is among the investor groups whose flow co-moves most strongly with returns. Some groups' flows forecast returns with reversal.
- **Why it matters for our algo:** Cross-market validation (US) that foreign-investor flow specifically carries return information distinct from domestic-investor flow — supports treating foreign net flow as its own factor rather than lumping all order flow together. Lower direct relevance (US, not ASEAN), hence 3/5.
- **Method/Data:** Aggregate flows by investor type (Flow of Funds), US market; contemporaneous and predictive regressions with reversal tests.

---

## C. ASIA / ASEAN-SPECIFIC EVIDENCE (Indonesia, Thailand, Taiwan, Korea, Vietnam)

### 12. Rudiawarni, Sulistiawan & Sergi (2024) — Net Purchase of Stocks by Foreign Investors and Returns (Indonesia)
- **Citation:** Rudiawarni, F.A., Sulistiawan, D., & Sergi, B.S. (2024). "The role of the net purchase of stocks by foreign investors in boosting stock returns: Evidence from the Indonesian stock market." *Economic Modelling* 135, 106730.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0264999324000865  (ScienceDirect, paywalled) · DOI: https://doi.org/10.1016/j.econmod.2024.106730
- **OA PDF:** Harvard CID landing (working-paper route): https://www.hks.harvard.edu/centers/cid/publications/role-net-purchase-stocks-foreign-investors-boosting-stock-returns-evidence  (landing page; PDF link not directly verified — 403 on direct fetch, but a free CID WP version is referenced here)
- **Relevance:** 5/5
- **Key findings:** In Indonesia (low cap, high information asymmetry, mostly young retail investors), **net purchases by foreign investors lead to higher excess returns**. Two channels: (1) foreign trading value moves prices in a *thin* market; (2) foreign net buying **reduces information asymmetry** and signals sentiment, drawing in local participants. Firms with foreign net buying earn higher subsequent returns.
- **Why it matters for our algo:** The most current, directly-on-target Indonesia paper. Confirms the Gravity-ASEAN thesis in our flagship market with recent data, and identifies *thinness* + *information signaling* as the why — implying the strategy should size up in less-liquid IDX names where foreign flow moves prices most.
- **Method/Data:** IDX firm-level foreign net-purchase data; panel return regressions, information-asymmetry proxies (spreads), sentiment channel tests.

### 13. Wang (2007) — Foreign Equity Trading and Emerging Market Volatility (Indonesia & Thailand)
- **Citation:** Wang, J. (2007). "Foreign equity trading and emerging market volatility: Evidence from Indonesia and Thailand." *Journal of Development Economics* 84(2), 798–811.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304387806000605  (ScienceDirect, paywalled) · RePEc: https://ideas.repec.org/a/eee/deveco/v84y2007i2p798-811.html
- **OA PDF:** PAYWALLED (ScienceDirect; no clean free full text located)
- **Relevance:** 4/5
- **Key findings:** Daily foreign trading in Indonesia (JSX) and Thailand (SET). Foreign trading is **often negatively related to subsequent volatility**, and broadening the investor base via liberalization **reduces** total return volatility — foreigners are not destabilizing here. Foreign net flows still carry information about returns.
- **Why it matters for our algo:** ASEAN-core (our two largest target markets) microstructure evidence on the volatility consequence of foreign flow. Tells us foreign-flow-driven moves are not pure noise/destabilization — supporting a directional (not just volatility-arb) read of detected flows in ID/TH.
- **Method/Data:** Daily foreign buy/sell + returns, JSX and SET; GARCH-type volatility models with foreign-flow terms; liberalization-period comparison.

### 14. Vo (2017) — Trading of Foreign Investors and Stock Returns (Vietnam)
- **Citation:** Vo, X.V. (2017). "Trading of foreign investors and stock returns in an emerging market — Evidence from Vietnam." *International Review of Financial Analysis* 52, 88–93.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1057521917300704  (ScienceDirect, paywalled) · RePEc: https://ideas.repec.org/a/eee/finana/v52y2017icp88-93.html
- **OA PDF:** PAYWALLED (ScienceDirect; no clean free full text located)
- **Relevance:** 4/5
- **Key findings:** In Vietnam, **foreign investors are positive-feedback traders** (buy after rises, sell after falls). Documents foreign-investor timing/return-chasing behavior in a frontier ASEAN market and its relation to returns.
- **Why it matters for our algo:** Extends the positive-feedback finding to Vietnam, a Gravity-ASEAN expansion market. Confirms the feedback pattern is pan-ASEAN (Indonesia, Thailand, Vietnam), so the same flow-momentum signal architecture should port across venues — but reinforces the reverse-causality caution from Ülkü-Weber.
- **Method/Data:** Daily/weekly foreign net trading + returns on Ho Chi Minh exchange; feedback-trading and lead-lag regressions.

### 15. Kim & Wei (2002) — Foreign Portfolio Investors Before and During a Crisis
- **Citation:** Kim, W., & Wei, S.-J. (2002). "Foreign portfolio investors before and during a crisis." *Journal of International Economics* 56(1), 77–96.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S002219960100109X  (ScienceDirect, paywalled)
- **OA PDF:** https://users.nber.org/~wei/data/kim&wei2002a/kim&wei2002a.pdf  (author/NBER-hosted full text — verified downloadable PDF, 146KB)
- **Relevance:** 4/5
- **Key findings:** Investor-level Korean data around the 1997–98 crisis. **Non-resident foreign investors engaged in positive-feedback trading**, more so than resident/branch investors, and **herded**, particularly before and during the crisis. Offshore funds and unaffiliated foreign investors were the most aggressive feedback traders.
- **Why it matters for our algo:** Granular complement to Choe-Kho-Stulz — shows *which* foreign sub-groups feedback-trade and herd hardest (offshore, non-resident). Suggests a flow-detection signal can be sharpened by decomposing foreign flow by investor sub-type where the data allow, and that crisis windows amplify (not kill) feedback for some groups.
- **Method/Data:** Disaggregated Korean foreign-investor transaction data by investor type; herding (LSV) and feedback-trading regressions across the crisis.

### 16. Bae, Chan & Ng (2004) — Investibility and Return Volatility
- **Citation:** Bae, K.-H., Chan, K., & Ng, A. (2004). "Investibility and return volatility." *Journal of Financial Economics* 71(2), 239–263.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X03001661  (ScienceDirect, paywalled) · RePEc: https://ideas.repec.org/a/eee/jfinec/v71y2004i2p239-263.html
- **OA PDF:** PAYWALLED — Semantic Scholar entry (sometimes hosts PDF): https://www.semanticscholar.org/paper/75c0e7f090649b432b03dff6b7bf6250b3f9ccc9 ; SSRN abstract https://papers.ssrn.com/sol3/papers.cfm?abstract_id=326481
- **Relevance:** 3/5
- **Key findings:** Across emerging markets, a stock's **investibility** (degree to which it can be foreign-owned) is **positively related to its return volatility**, even after controlling for size, turnover, country, and industry — consistent with foreign capital flows being a source of price/volatility dynamics in the most foreign-accessible stocks.
- **Why it matters for our algo:** Cross-sectional targeting: the stocks most exposed to foreign flow (high investibility / high foreign-ownership limits headroom) are precisely where flow-driven price moves concentrate. A practical screen for which ASEAN names to run the Gravity signal on.
- **Method/Data:** Firm-level investibility (foreign ownership limits) across many EMs; cross-sectional/panel volatility regressions with controls.

### 17. Dahlquist & Robertsson (2001) — Direct Foreign Ownership, Institutional Investors, and Firm Characteristics
- **Citation:** Dahlquist, M., & Robertsson, G. (2001). "Direct foreign ownership, institutional investors, and firm characteristics." *Journal of Financial Economics* 59(3), 413–440.
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X00000928  (ScienceDirect, paywalled) · RePEc: https://ideas.repec.org/a/eee/jfinec/v59y2001i3p413-440.html
- **OA PDF:** PAYWALLED (ScienceDirect; no clean free full text located)
- **Relevance:** 3/5
- **Key findings:** Foreign investors **systematically tilt** toward large, liquid, widely-held, export-oriented, low-leverage firms with high cash holdings; much of the apparent "foreign" preference is really an *institutional* preference. Foreign holdings are not random across firms.
- **Why it matters for our algo:** Defines the cross-sectional *clientele* of foreign flow — the firm characteristics that attract (and repel) foreign capital. Useful as a prior on which ASEAN names will actually receive detected inflows, and as controls so the flow signal is not just proxying for the size/liquidity factor.
- **Method/Data:** Swedish firm-level foreign ownership register; cross-sectional regressions of foreign/institutional ownership on firm characteristics.

---

## Synthesis for Gravity-ASEAN

- **Persistence** (Froot-O'Connell-Seasholes #2, Bekaert-Harvey-Lumsdaine #9) is the property that makes detected flow tradeable: an inflow today predicts continued inflow and price drift.
- **Price impact is large in thin Asian markets** (Richards #1, Rudiawarni #12) — biggest in low-liquidity / high-information-asymmetry IDX names.
- **The fire-sale channel** (Jotikasthira-Lundblad-Ramadorai #5) gives an *ex-ante*, fundamentals-orthogonal signal sourced from upstream developed-market fund flows — the cleanest thing to monetize.
- **Decompose the move** into transitory price-pressure (reverses → trade the round-trip) vs permanent information (persists → trade the drift): Froot-Ramadorai #8.
- **Simultaneity / reverse causality** is the central econometric hazard (Ülkü-Weber #10): foreigners feedback-trade, so contemporaneous flow-return correlation overstates causal impact. Identification (SCC / structural VAR) is required.
- **Regime dependence** (Choe-Kho-Stulz #4, Kim-Wei #15): feedback/herding intensifies pre-crisis and can break or invert in-crisis — carry a regime flag.
- **Cross-sectional targeting** (Bae-Chan-Ng #16, Dahlquist-Robertsson #17): run the signal on high-investibility, foreign-clientele stocks.
