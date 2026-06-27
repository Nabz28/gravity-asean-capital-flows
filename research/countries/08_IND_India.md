# India (IND) — Gravity Country Dossier

> Scope: India-specific capital-flow microstructure + empirical literature only. Global push-pull / Diebold-Yilmaz / carry / ETF / order-flow canon lives in the 12 global clusters and is deliberately NOT repeated here.

## 1. Market structure (foreigner view)

**FX regime & convertibility.** The rupee (INR) is a *managed float* — RBI tolerates a trading band and intervenes heavily. The capital account is **only partially open**: full convertibility on the current account, restricted on the capital account. Foreign portfolio investors transact onshore through designated AD (authorised dealer) banks. There is a very large, **deliverable onshore forward/swap market** and an even larger **offshore non-deliverable forward (NDF) market**.

- **NDF reality (critical for a flow-trader).** The USD/INR NDF, booked in Singapore/London/Hong Kong and cash-settled in USD, is the dominant offshore hedging/speculation venue. BIS data put cross-border rupee trades at ~$60bn/day in April 2025 — roughly two-thirds of total outright-forward turnover; some estimates put total offshore rupee turnover near ~$150bn/day, larger than onshore. The onshore/offshore basis is the key tell of foreign positioning pressure. Since 2020 RBI has allowed onshore banks to participate in the NDF market (via IFSC/GIFT City and overseas branches) to compress the basis and reclaim price discovery. In 2026 RBI further tightened NDF rules and mandated offshore rupee-trade reporting — explicitly to shrink the onshore-offshore wedge and damp basis-driven volatility. **For Gravity: the onshore-minus-NDF basis and NDF-implied yields are a high-frequency proxy for foreign flow/positioning that often leads spot.**

**Equity market.** Two exchanges — **NSE** (dominant, benchmark **Nifty 50**) and **BSE** (benchmark **Sensex 30**). India is among the largest EMs by market cap (well above USD 4 trillion; one of the top-5 global equity markets by 2024-25). Foreign access is via the **FPI (Foreign Portfolio Investor)** regime administered by SEBI (replaced the old "FII" label in 2014, though "FII" is still used colloquially and in exchange data). Aggregate foreign ownership ceiling is the sectoral FDI cap; there are stock-level FPI limits and the rupee is bought onshore. Domestic institutions (DIIs — mutual funds + insurers/EPFO) have become the structural counterweight: since 2021 FIIs have net-sold ~₹8.7 lakh cr (~$95bn) while DIIs net-bought ~₹19.4 lakh cr (~$213bn). **For Gravity: India is the textbook case where foreign net-sell no longer mechanically tanks the index — DII absorption breaks the old flow→price link, so the FII signal must be conditioned on DII flow.**

**Government bond market & index inclusion.** Foreign access to govt securities (G-Secs) runs through quotas (the "General"/"Long-Term" investment limits) plus the uncapped **Fully Accessible Route (FAR)**, introduced 2020. FAR bonds are exempt from foreign-investment ceilings and are the index-eligible universe.
- **JPM GBI-EM Global Diversified:** phased inclusion began **28 June 2024**, ramping +1%/month to the **10% country cap** by ~April 2025; ~23 FAR bonds (~USD 330bn outstanding) eligible; est. ~USD 20-25bn passive inflow over the inclusion window.
- **Bloomberg EM Local Currency index:** inclusion announced for Jan 2025.
- **FTSE Russell EM Government Bond Index (EMGBI):** inclusion confirmed, phased from Sept 2025.
- Foreign ownership of FAR/G-Secs remains *low* (rose to ~4.4-4.5% all-time high after inclusion vs. >25-30% in some peer EMs) — meaning the bond channel is structurally under-owned and index-flow sensitive. **For Gravity: India bonds are an inclusion-driven, low-foreign-base story — passive index rebalancing is a measurable, scheduled flow event.**

## 2. Foreign-flow data sources

- **NSDL FPI Monitor** — `https://www.fpi.nsdl.co.in/` — the authoritative depository-level FPI series. Key reports: *Daily Trends in FPI Investments* (`/Reports/Latest.aspx`), *Fortnightly Sector-wise FPI Investment*, calendar/financial-year and quarterly net-investment tables. Splits equity vs debt vs hybrid. **This is the cleanest measured foreign-flow source for India.**
- **CDSL FPI data** — `https://www.cdslindia.com/Publications/ForeignPortInvestor.html` — second depository, complementary FPI publication.
- **NSE FII/DII trading activity** — `https://www.nseindia.com/reports/fii-dii` — daily provisional cash-segment net buy/sell for FII and DII (also derivatives). Widely mirrored (5paisa, Moneycontrol, Trendlyne) with a ~T+0 provisional and T+1 final revision. Use this for the **daily FII-vs-DII signal**.
- **BSE** — equivalent FII/DII provisional figures.
- **SEBI** — `https://www.sebi.gov.in/curation/fpi.html` — FPI registration, AUC (assets under custody), regulatory limits.
- **RBI** — Weekly Statistical Supplement / Database on Indian Economy (DBIE) for FX reserves, BoP capital account, and G-Sec ownership pattern; *Public Debt Management / CCIL* for FAR-bond foreign holdings.
- **CCIL** (Clearing Corp of India) — G-Sec and forex settlement data; FAR-segment activity.
- **US-listed single-country ETFs (offshore proxy for foreign appetite):**
  - **INDA** — iShares MSCI India ETF (NYSE Arca) — the primary large/mid-cap US proxy.
  - **INDY** — iShares India 50 ETF (Nifty-50 tracker).
  - **SMIN** — iShares MSCI India Small-Cap ETF.
  - **EPI** — WisdomTree India Earnings Fund; **PIN** (legacy VanEck/Invesco India). INDA premium/discount + creation/redemption is a usable high-frequency offshore-demand signal.

## 3. Country-specific drivers

What empirically moves Indian foreign flows / FX / yields / equities (India-specific, beyond the global canon):
1. **Domestic equity momentum / return-chasing.** India's strongest documented regularity: net FII flow is correlated with contemporaneous returns and is *more effect than cause* (return-chasing, positive-feedback). Flows follow performance.
2. **Rupee level & exchange-rate volatility.** Lower INR volatility and a stable/strengthening rupee pull flows; rising vol repels them. The currency is itself a flow signal via the **NDF basis**.
3. **DII offsetting flow.** The structural buffer — mutual-fund SIP inflows and insurer/EPFO buying absorb FII selling, decoupling flow from price. Must be modelled jointly with FII.
4. **Interest-rate differential & domestic monetary policy.** RBI policy shocks (rate differential + money-supply growth) explain ~10% of FPI-flow variance; positive rate differential attracts flows.
5. **EM competition / relative attractiveness.** When *other* EMs outperform, India's share of flows falls — India explicitly competes for the EM allocation bucket (a relative, not absolute, pull factor).
6. **Index-inclusion mechanics (bonds).** Scheduled GBI-EM/Bloomberg/FTSE rebalancing creates predictable passive debt inflows; FAR-segment foreign holding is the tracking variable.
7. **Current-account-deficit / Fed-cycle fragility.** India's "Fragile Five" episode (2013 taper tantrum) shows acute sudden-stop vulnerability when CAD is wide and US rates rise — the rupee fell ~20%, yields spiked, FPI fled. Twin-deficit + Fed tightening is the canonical crisis trigger.
8. **Oil price.** India is a major crude importer; oil shocks hit the CAD, the rupee, and by extension portfolio sentiment (well-known macro linkage, India-specific magnitude).

## 4. Key papers

1. **Foreign Portfolio Investment Flows to India: Determinants and Analysis** — Waqas, Hashmi & Nazir(?) / (Pal & Pradhan school) — *World Development* (Elsevier), 2014. Link: https://www.sciencedirect.com/science/article/abs/pii/S0305750X14000400 — **PAYWALLED (ScienceDirect)**. Relevance 5/5. Findings: (a) domestic stock-market performance, exchange rate and domestic output growth are the dominant pull factors; (b) lower exchange-rate volatility and diversification benefit attract flows; (c) strong EM-peer returns *reduce* India's flows (relative competition). Why it matters: the canonical determinants regression for the Gravity X-vector on India.

2. **Foreign Institutional Investment in the Indian Equity Market: An Analysis of Daily Flows during January 1999–May 2002** — Paramita Mukherjee, Suchismita Bose, Dipankor Coondoo — *Money & Finance* (ICRA), 2002. SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=430700 — **OA (SSRN)**. Relevance 5/5. Findings: (a) FII net flow correlates with equity returns but is *more the effect than the cause* — return-chasing; (b) flows respond to domestic returns, not foreign returns; (c) daily-frequency feedback structure. Why it matters: founding evidence that India flow→price causality runs *backwards* — guards against naïve "flow predicts return" in the algo.

3. **The Dynamics of Foreign Portfolio Inflows and Equity Returns in India** — ICRIER Working Paper No. 109 — Link: https://www.icrier.org/pdf/wp109.pdf — **OA (PDF)**. Relevance 4/5. Findings: bidirectional but return-led FII-equity dynamics; flows are momentum-sensitive; vulnerability to reversal. Why it matters: corroborates the feedback structure on a longer sample; OA PDF for replication.

4. **Examining the impact of domestic monetary policy on foreign portfolio investment flows to India** — Kumar et al. — *International Review of Finance* (Wiley), 2025. Link: https://onlinelibrary.wiley.com/doi/10.1111/irfi.70023 — **PAYWALLED (Wiley)**. Relevance 4/5. Findings: (a) domestic monetary-policy shock (rate differential + money-supply growth) significantly drives FPI flows; (b) explains ~10.1% of FPI-flow variance; (c) policy-uncertainty amplifies. Why it matters: quantifies the RBI-policy channel for the macro-X side of Gravity.

5. **Policy information uncertainty and foreign institutional investors' trading behavior: evidence from India** — *Review of Quantitative Finance and Accounting* (Springer), 2025. Link: https://link.springer.com/article/10.1007/s11156-025-01448-8 — **PAYWALLED (Springer)**. Relevance 4/5. Findings: (a) FII trading retreats under elevated policy/information uncertainty; (b) flow timing clusters around policy events; (c) behavioural-bias evidence in FII flow. Why it matters: event-conditioning — flows go quiet/reverse around policy uncertainty spikes.

6. **From FII Dependence to DII Dominance: Behavioral Dynamics and Minskyan Risk in India's Stock Market** — *Journal of Risk and Financial Management* (MDPI), 2025. Link: https://doi.org/10.3390/jrfm19050315 — **OA (MDPI)**. Relevance 5/5. Findings: (a) documents the structural shift — FII net-outflows since 2021 absorbed by DII (mutual funds); (b) DII buffering decouples flow from index; (c) Minskyan fragility build-up. Why it matters: the single most important India-specific structural fact for Gravity — model FII *jointly* with DII or the price signal is mis-specified.

7. **Feedback Trading and Its Implications for Return Autocorrelations in India During COVID** — Paramita Mukherjee, Rajashri Chatterjee — *Journal of Emerging Market Finance*, 2024. Link: https://doi.org/10.1177/09726527231215541 — **PAYWALLED (Sage)**. Relevance 4/5. Findings: (a) positive-feedback trading induces return autocorrelation; (b) effect strengthens in stress (COVID); (c) regime-dependent flow behaviour. Why it matters: feedback intensity is state-dependent — flow-momentum coupling is stronger in crises.

8. **Relationship Between FIIs' Herding and Returns in the Indian Equity Market: Further Empirical Evidence** — Kapil Choudhary, Parminder Singh, Amit Soni — *Global Business Review* (Sage), 2022. Link: https://journals.sagepub.com/doi/10.1177/0972150919845223 — **PAYWALLED (Sage)**. Relevance 4/5. Findings: (a) significant FII herding around return moves; (b) herding asymmetric across up/down markets; (c) amplifies volatility. Why it matters: herding → flow clustering and self-reinforcing price moves the algo can ride/avoid.

9. **Dynamics of Foreign Portfolio Investment and Stock Market Returns During the COVID-19 Pandemic: Evidence from India** — *Asian Economics Letters*, 2021. Link: https://a-e-l.scholasticahq.com/article/17658 — **OA**. Relevance 3/5. Findings: (a) unidirectional causality FPI→returns *during* COVID (vs none pre-COVID); (b) regime change in causality direction under stress. Why it matters: causality direction flips in crisis — a regime flag for the model.

10. **Foreign Institutional Investment in India: Determinants and the Impact of Crises** — Sethi / co-authors — (working paper / journal), ~2015. ResearchGate: https://www.researchgate.net/publication/272290092 — **OA (RG preprint)**, also CDE-DSE WP: http://www.cdedse.org/pdf/work225.pdf — **OA (PDF)**. Relevance 4/5. Findings: (a) push-pull determinants of FII; (b) crisis episodes (GFC, taper) sharply reverse flows; (c) exchange-rate and country-risk channels. Why it matters: explicit crisis-reversal modelling for India sudden stops.

11. **Foreign Portfolio Investment Flows to India: Determinants** — CDE-DSE Working Paper No. 225 — http://www.cdedse.org/pdf/work225.pdf — **OA (PDF)**. Relevance 4/5. Findings: rigorous determinants regression (interest differential, vol, country risk, EM-relative returns). Why it matters: clean OA replication target for the determinants block.

12. **Foreign institutional investment, the stock market and volatility** — *Indian Journal of Capital Markets*. Link/PDF: https://www.indianjournalofcapitalmarkets.com/index.php/IJF/article/download/72101/56147/119855 — **OA (PDF)**. Relevance 3/5. Findings: (a) FII activity and conditional volatility linkage; (b) flows raise short-run vol; (c) GARCH evidence. Why it matters: flow→volatility (not just level) mapping for risk-sizing.

13. **FII Flow and Indian Stock Market: A Causal Study** — ResearchGate working paper. Link: https://www.researchgate.net/publication/338884616 — **OA (RG)**. Relevance 3/5. Findings: Granger-causality FII↔Sensex; return-led direction confirmed. Why it matters: supplementary causality robustness.

14. **Foreign Portfolio Investment in India's Capital Market: A Comprehensive Analysis of Equity and Debt Flows** — IJERESM, 2025. PDF: https://ijeresm.com/wp-content/uploads/2025/03/54112-FPI_in_Indias_Capital_Market...pdf — **OA (PDF)**. Relevance 3/5. Findings: equity-vs-debt flow decomposition; post-index-inclusion debt-flow dynamics. Why it matters: equity/debt split + bond-inclusion flow context.

## 5. ScienceDirect / paywalled queue

Retrieve via institutional access / library:
- Waqas/Pal-Pradhan et al., *World Development* (2014) — `S0305750X14000400` (ScienceDirect) — flagship determinants paper. **HIGH PRIORITY.**
- Kumar et al., *International Review of Finance* (2025) — `10.1111/irfi.70023` (Wiley) — monetary-policy channel.
- *Review of Quantitative Finance and Accounting* (2025) — `10.1007/s11156-025-01448-8` (Springer) — policy-uncertainty & FII behaviour.
- Mukherjee & Chatterjee, *Journal of Emerging Market Finance* (2024) — `10.1177/09726527231215541` (Sage) — COVID feedback trading.
- Choudhary, Singh & Soni, *Global Business Review* (2022) — `10.1177/0972150919845223` (Sage) — FII herding.
