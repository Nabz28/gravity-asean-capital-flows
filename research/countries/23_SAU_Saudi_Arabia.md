# Saudi Arabia (SAU) — Gravity Country Dossier

> Scope: Saudi-Arabia-specific capital-flow microstructure + empirical literature only. Global/methodology canon (push–pull surveys, Diebold–Yilmaz, carry, ETF-arb, order-flow theory) lives in the global clusters and is deliberately NOT repeated here.
> Compiled 2026-06. Verify "uncertain" links before relying on them.

---

## 1. Market structure (foreigner view)

### FX — riyal (SAR), hard USD peg, fully convertible
- **Regime:** SAR is **pegged at 3.7500 per USD since June 1986** (de facto since 1981). The peg is the single most important fact for a flow-trader: **there is essentially no FX price channel** — a capital inflow into Saudi assets does NOT move spot USD/SAR; it instead shows up in (a) SAMA (Saudi Central Bank) reserves, (b) the 12M SAR forward points / implied yield, and (c) onshore SAIBOR vs USD SOFR spread.
- **Convertibility:** Full. Article 6 of the Currency Law mandates 100% FX backing of issued currency (currency issued cannot exceed FX assets). No capital controls on portfolio in/outflows; profit/dividend repatriation is free.
- **Onshore vs offshore / NDF:** SAR is a **deliverable, onshore-traded** currency — it is **not** a classic NDF currency. A modest **offshore SAR forwards / FX-swap** market exists and is where peg-pressure speculation concentrates (banks book forwards off-balance-sheet). SAMA's last notable FX intervention was in the **forward market in 1998**. **Watch the 12M SAR forward points as the de-peg-risk barometer** (they spiked in 2016 and 2020 during oil crashes); this is your proxy for "stress on the inflow channel" because spot cannot move.
- **Trading instruments for our algo:** Because spot is dead, the FX leg of a Gravity signal must be read through **forward points / implied SAR yield and SAMA reserve deltas**, not spot returns.

### Equity — Tadawul / Saudi Exchange (largest market in MENA)
- **Index:** **TASI** (Tadawul All Share Index). MSCI/FTSE EM tracker: **MSCI Saudi Arabia Index** (~31–40 constituents).
- **Market cap:** roughly **USD 2.5–2.8 trillion** (one of the ~10 largest exchanges globally; dwarfs GCC peers — Aramco alone is a huge weight).
- **Foreign-ownership mechanism — three eras (critical context):**
  1. **Pre-2015 (swap era):** Non-GCC foreigners could only access Saudi equities **indirectly via total-return swaps / P-notes** through authorized persons, or via local mutual funds. No direct ownership.
  2. **2015–Jan 2026 (QFI era):** **QFI (Qualified Foreign Investor) framework launched 15 June 2015**; initially a ~USD 5bn AUM threshold (later cut to ~USD 500m), regulatory-supervision and track-record requirements. Direct registration with CMA. This is the regime under which **MSCI EM inclusion (2-tranche, May + Aug 2019)** and **FTSE EM inclusion (2019)** happened, unlocking an estimated **USD 40–50bn of passive + active inflows**.
  3. **From 1 February 2026 (open era):** CMA **abolished the QFI concept** on the Main Market — **all** foreign institutional AND individual investors can now invest directly without qualification.
- **Ownership caps (still in force as of mid-2026):** **49% aggregate foreign ownership per listed company**, **10% per single foreign investor**. CMA has publicly signalled intent to lift/phase-out the 49% cap (possibly 2026). These caps **mechanically constrain MSCI/FTSE weight** and thus the size of passive inflows — important for sizing index-rebalance flow events.
- **Foreign participation level:** Foreign ownership of free-float rose from **~2.4% (Nov-2015) → ~15.3% (Nov-2021)**. Foreign holdings ≈ **USD 105–123bn** (2025–early 2026); foreign share of total market ≈ 4–4.3%. Market is **retail-dominated in turnover** (~80–90% of trades historically by Saudi individuals) but **institution-dominated in ownership** (~70%). This retail-turnover / institutional-ownership split matters: foreign *flow* is a small share of turnover but a strong *directional/informational* signal.

### Government bonds — local SAR debt + sukuk, newly index-eligible
- **Foreign access:** Open. Saudi linked to **Euroclear**, expanded primary-dealer network to international banks, enabled cross-border settlement. SAR government sukuk/bonds are foreign-accessible via the local market and Euroclear.
- **Index membership (the big 2026–27 catalyst):**
  - **JPM GBI-EM Global Diversified:** SAR-denominated government **sukuk** approved for inclusion, phasing in **from 29 January 2027**, expected terminal weight **~2.52%**; covers ~8 issuances (~USD 69bn nominal). Projected initial foreign inflow **~USD 5bn (SAR 18.75bn)**.
  - **Bloomberg EM Local Currency Government Index:** also adding Saudi government sukuk.
  - **FTSE WGBI / WGBI-DM:** not a member (DM-only benchmark; Saudi is EM).
- **Foreign-holding share of local debt:** still low (single digits) but rising into the index-inclusion event — this is a **clean, datable flow catalyst** for the bond leg.
- **DMO:** **National Debt Management Center (NDMC)** publishes issuance + investor data.

---

## 2. Foreign-flow data sources

| Series | Publisher | Notes / URL |
|---|---|---|
| **Weekly foreign net buy/sell + ownership by investor type** (foreign institutions vs foreign individuals vs QFI legacy vs Saudi retail/institutions, % of turnover) | **Saudi Exchange (Tadawul)** "Trading by Nationality / Ownership & Trading Activity" reports | tadawulgroup.sa / saudiexchange.sa — the **primary daily/weekly foreign-flow series**; this is the best single flow source for the equity leg. |
| Aggregate foreign ownership value (SAR/USD) by free-float | Saudi Exchange / CMA | Published monthly/quarterly (e.g. SAR ~462bn Mar-2026; ~SAR 519bn Q3-2025). |
| FX reserves (SAMA net foreign assets) — the de facto "inflow gauge" given the peg | **SAMA (Saudi Central Bank)** monthly statistical bulletin | sama.gov.sa — reserve deltas ≈ balance-of-payments flow proxy when spot is pegged. |
| 12M SAR forward points / implied yield (peg-stress barometer) | Bloomberg / Refinitiv (interbank) | Not free; the key FX-leg signal. |
| Government debt issuance + investor breakdown | **NDMC (National Debt Management Center)** + **Ministry of Finance** | ndmc.gov.sa / mof.gov.sa |
| BoP / portfolio-investment financial account | SAMA + IMF (SDDS), GASTAT | dsbb.imf.org SDDS page for SAU. |
| **US-listed single-country ETFs (offshore flow proxy / tradable instrument):** | | |
| **KSA** — iShares MSCI Saudi Arabia ETF (NYSE Arca) | BlackRock/iShares | Largest/most-liquid US Saudi single-country ETF — use creation/redemption + premium/discount as a same-day offshore-demand proxy. |
| **FLSA** — Franklin FTSE Saudi Arabia ETF (NYSE Arca) | Franklin Templeton | Lower fee, smaller/less liquid; secondary proxy. |

**Recommended best flow-data source for Gravity:** the **Saudi Exchange "Trading by Nationality" weekly foreign net-buy series** (equity leg) cross-checked against **KSA/FLSA ETF flows** (offshore leg) and **SAMA reserve deltas** (because the peg kills the spot-FX channel).

---

## 3. Country-specific drivers (what actually moves SAU flows / FX / yields / equities)

1. **Oil price (Brent) is the master variable.** Saudi is the archetypal oil-exporter; oil drives the fiscal balance, BoP, sovereign risk, and equity earnings (Aramco + petrochem + banks). Oil shocks are **amplified in Saudi equities after crises** and transmit through GCC. For the FX leg, an oil crash → de-peg fear → **forward-point spike** (not spot move). This is the dominant push/pull driver.
2. **The USD peg removes the FX-return channel.** Inflows are absorbed by reserves and forward points, not spot. SAR rates **track US rates** (SAIBOR ≈ SOFR + domestic spread), so **US monetary policy (Fed)** transmits almost 1:1 — a Fed hike pulls liquidity out and pressures TASI; a Fed cut is a tailwind. This is a structural, mechanical channel unique to peg countries.
3. **Index-inclusion / rebalance events are clean, datable flow catalysts:** MSCI EM (May + Aug 2019) and FTSE EM (2019) for equity; JPM GBI-EM + Bloomberg EM-LC (Jan-2027 phase-in) for bonds. Passive flows cluster around effective dates; the 49% cap throttles the maximum index weight.
4. **Foreign flows lead/Granger-cause domestic equity returns** (Kalyanaraman 2024) — and **domestic market size (mkt cap) and return volatility** are the domestic covariates that attract/repel foreign flow. Reverse causality (returns → flows) is weak. This is the single most algo-relevant Saudi finding: foreign net-buy has predictive content for next-period TASI returns.
5. **Geopolitical risk (GPR):** local Saudi GPR has limited long-run equity effect (Saudi is the regional heavyweight), but **oil volatility amplifies the adverse impact of geopolitical shocks** on returns (Alqahtani et al.). Regional conflict spikes hit GCC peers more than Saudi.
6. **Retail-driven herding:** Tadawul turnover is retail-dominated and exhibits **pervasive herding, stronger in up-markets / high-turnover regimes** (Balcilar–Demirer–Hammoudeh). Foreign-institutional flow sits against a noisy retail tape — so foreign net-buy is a relatively *clean* informational signal embedded in a *noisy* price series.
7. **Vision-2030 / IPO supply (Aramco 2019, ongoing privatizations):** large primary supply absorbs foreign demand and can dampen the price impact of inflows; watch the IPO calendar as a flow-sink.

---

## 4. Key papers

1. **Determinants of foreign portfolio investment in emerging markets: evidence from the Saudi stock market** — Badawi, A.; Al Qudah, A.; Rashideh, W.M. — 2019 — *Journal of Economics and Finance* 43(4):779–794. Link: https://link.springer.com/article/10.1007/s12197-019-09482-8 · OA-PDF: https://www.researchgate.net/profile/Anas-Alqudah-2/publication/333957924 (ResearchGate full text) · Relevance **5/5**. Findings: (a) foreign investors prefer privately-owned firms with higher tangible assets; (b) disfavour government-owned and high-liquidity firms; (c) firm-level determinants drive QFI allocation. Why it matters: gives the cross-sectional "which Saudi stocks attract foreign flow" filter for a stock-selection overlay on the country signal.

2. **Domestic Market Determinants of Foreign Portfolio Flows to an Emerging Market: A Study of the Saudi Capital Market** — Kalyanaraman, L. — 2024 — (journal per Semantic Scholar record; verify venue). Link: https://www.semanticscholar.org/paper/698538c4c5c059b9e744ff9e742bf2b300b3015b · OA: ResearchGate https://www.researchgate.net/publication/381820716 (Request-PDF — may be paywalled) · Relevance **5/5**. Findings (monthly Mar-2017–Sep-2023): (a) **market cap and return volatility** are the covariates of foreign portfolio flows; (b) **foreign flows Granger-cause domestic market return; reverse causality absent.** Why it matters: directly supports Gravity's thesis — foreign net-buy leads price; we can trade the price consequence.

3. **Herding where retail investors dominate trading: The case of Saudi Arabia** — Balcilar, M.; Demirer, R.; Hammoudeh, S. — 2015 — *The Quarterly Review of Economics and Finance* (ScienceDirect pii S1062976915000034). Link: https://www.sciencedirect.com/science/article/abs/pii/S1062976915000034 · PAYWALLED (ScienceDirect/Elsevier) · Relevance **4/5**. Findings: (a) pervasive herding among Saudi market participants; (b) herding intensifies in **rising markets / high trading activity**; (c) regime-dependent. Why it matters: characterizes the noisy retail tape our foreign-flow signal must cut through; predicts stronger momentum/overshoot on up-moves.

4. **The impact of oil and global markets on Saudi stock market predictability: A machine-learning approach** — (authors per record; verify) — 2024 — *Energy Economics* 132, pii S0140988324001245. Link: https://www.sciencedirect.com/science/article/pii/S0140988324001245 · PAYWALLED (Elsevier) · RePEc: https://ideas.repec.org/a/eee/eneeco/v132y2024ics0140988324001245.html · Relevance **4/5**. Findings: oil + global market variables materially improve out-of-sample predictability of Saudi returns; oil dominates. Why it matters: confirms oil as the master conditioning variable for the country signal.

5. **The Dynamic Effects of Economic Uncertainties and Geopolitical Risks on Saudi Stock Market Returns: Evidence from Local Projections** — 2025 — *Journal of Risk and Financial Management* 18(5):264 (MDPI, **Open Access**). Link: https://www.mdpi.com/1911-8074/18/5/264 · OA-PDF: https://www.mdpi.com/1911-8074/18/5/264/pdf · Relevance **3/5**. Findings: local-projection IRFs show GPR and uncertainty shocks depress Saudi returns with horizon-dependent magnitude; oil interacts. Why it matters: gives the risk-off conditioning for when foreign-flow signals should be down-weighted.

6. **Predictability of GCC stock returns: The role of geopolitical risk and crude oil returns** — Alqahtani, A.; et al. — 2020 — *(GCC stock-return predictability; PMC OA copy).* Link/OA: https://pmc.ncbi.nlm.nih.gov/articles/PMC7524431/ · Relevance **3/5**. Findings: (a) weak in-sample predictability of excess returns from GPR; (b) **global** GPR beats local for out-of-sample forecasting in some GCC markets; (c) Saudi shows no long-run reaction to its own local GPR. Why it matters: tells us to use a *global* risk gauge (e.g. VIX/global GPR) rather than local Saudi GPR when conditioning the Saudi flow signal.

7. **Volatility connectedness of GCC stock markets: how global oil-price volatility drives volatility spillover** — 2022 — (PMC OA). Link/OA: https://pmc.ncbi.nlm.nih.gov/articles/PMC9510561/ · Relevance **3/5**. Findings: oil-vol is the dominant driver of GCC equity-vol spillovers; Saudi a central node. Why it matters: cross-asset vol regime input for position sizing on the Saudi leg.

8. **Risk spillover from crude oil prices to GCC stock-market returns: new evidence during the COVID-19 outbreak** — 2022/2023 — (PMC OA). Link/OA: https://pmc.ncbi.nlm.nih.gov/articles/PMC9760372/ · Relevance **3/5**. Findings: Saudi was the **only** GCC market with significantly higher oil-risk exposure in parts of the COVID crisis; tail-risk spillover rises in stress. Why it matters: flags regime shifts where the oil→Saudi-equity beta jumps — relevant for stop/scaling rules.

9. **Saudi Arabia's currency misalignment and international competitiveness, accounting for geopolitical risks and the super-contango oil market** — 2021 — *Resources Policy* (ScienceDirect pii S030142072100074X). Link: https://www.sciencedirect.com/science/article/pii/S030142072100074X · PAYWALLED (Elsevier) · Relevance **3/5**. Findings: analyzes peg sustainability/misalignment vs oil and GPR; informs the forward-points / de-peg-risk read. Why it matters: directly addresses the FX-leg de-peg risk that our forward-points proxy is tracking.

10. **Information arrival and volatility: Evidence from the Saudi Stock Exchange (Tadawul)** — (authors per record) — ~2016/2017 — (ResearchGate full text). Link/OA: https://www.researchgate.net/publication/310666570 · Relevance **3/5**. Findings: mixed-distribution / information-flow tests of Tadawul volatility; supports an information-driven (not purely noise) component in trading. Why it matters: validates that flow/information has a measurable volatility footprint we can exploit.

11. **What factors drive Saudi stock markets? — Firm characteristics that attract retail trades** — 2022 — *International Review of Economics & Finance* (ScienceDirect pii S1059056022000247). Link: https://www.sciencedirect.com/science/article/abs/pii/S1059056022000247 · PAYWALLED (Elsevier) · Relevance **3/5**. Findings: identifies firm characteristics (size, liquidity, attention) that pull dominant retail trading. Why it matters: the retail-attention cross-section is the counterparty to foreign-institutional flow; helps separate informed (foreign) from noise (retail) demand at the stock level.

12. **Factors in Saudi FDI Inflow** — Samargandi, N.; Alghfais, M.A.; AlHuthail, H.M. — 2022 — *SAGE Open* 12(1) (Open Access). Link/OA: https://journals.sagepub.com/doi/full/10.1177/21582440211067242 · Relevance **2/5** (FDI not portfolio, but same macro drivers). Findings: oil, openness, infrastructure and stability drive FDI. Why it matters: corroborates the macro push/pull set even though the instrument differs from portfolio flow.

13. **Herding in Oil-Rich Markets: Evidence from Saudi Arabia and the UAE** — 2024/2025 — (ResearchGate working paper). Link/OA: https://www.researchgate.net/publication/396282815 · Relevance **2/5**. Findings: confirms herding persists post-liberalization; oil-state specificity. Why it matters: updates the herding evidence into the QFI-open era relevant to current trading.

---

## 5. ScienceDirect / paywalled queue

- Balcilar, Demirer & Hammoudeh (2015), *Quarterly Review of Economics and Finance* — herding in retail-dominated Saudi — https://www.sciencedirect.com/science/article/abs/pii/S1062976915000034 (Elsevier paywall; 403 on fetch).
- "Impact of oil and global markets on Saudi stock-market predictability: ML approach" (2024), *Energy Economics* 132 — https://www.sciencedirect.com/science/article/pii/S0140988324001245 (Elsevier).
- Saudi currency misalignment / super-contango (2021), *Resources Policy* — https://www.sciencedirect.com/science/article/pii/S030142072100074X (Elsevier).
- "What factors drive Saudi stock markets? Firm characteristics that attract retail trades" (2022), *Int. Rev. Econ. & Finance* — https://www.sciencedirect.com/science/article/abs/pii/S1059056022000247 (Elsevier).
- Kalyanaraman (2024) "Domestic Market Determinants of Foreign Portfolio Flows… Saudi" — venue to confirm; ResearchGate Request-PDF — https://www.researchgate.net/publication/381820716 (may need request).

> Retrieval note for the queue: try institutional access or author copies on ResearchGate; PMC/MDPI/SAGE items above are already OA and listed in the .urls.txt.
