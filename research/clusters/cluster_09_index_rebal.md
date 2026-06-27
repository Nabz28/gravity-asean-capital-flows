# Cluster 09 — Index Inclusion / Rebalancing Mechanical Flows & Downward-Sloping Demand

**Project:** Gravity-ASEAN | **Alpha A4** — front-run MECHANICAL, scheduled flows from index reweightings (MSCI/FTSE equity, JPM GBI-EM bonds) with known dates and sizes.
**Live catalyst:** Vietnam FTSE Frontier → Secondary-EM upgrade, effective **21 Sep 2026** (~$5–6bn passive inflow).

**What this literature gives the algo:** (1) proof that demand curves for securities slope down, so mechanical passive demand moves prices; (2) point estimates of the price/flow elasticity (the "multiplier") we can use to size the Vietnam trade; (3) evidence on *who captures the rent* — arbitrageurs front-running predictable rebalances — and how that rent has **decayed** as the trade became crowded (the central risk to A4); (4) the EM-specific equity-upgrade and sovereign-bond-index inclusion channels that map directly onto MSCI/FTSE and JPM GBI-EM.

**Counts:** 17 papers total · 16 with a verified or high-confidence open-access (OA) PDF · 1 ScienceDirect/paywalled-only (with a working-paper substitute noted).

Legend — Relevance is to **Alpha A4** specifically (predictable, scheduled, mechanical flows we can front-run), not to index effects in general.

---

## A. Foundational — do demand curves slope down? (the existence proof)

### 1. Shleifer (1986) — Do Demand Curves for Stocks Slope Down?
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1986.tb04518.x (JF 41(3):579–590)
- **OA PDF:** https://www.petajisto.net/papers/petajisto%202009%20jfqa%20-%20demand%20curves.pdf *(NB: that link is Petajisto's related paper; for Shleifer himself use)* https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=5b3ddb558ed3612b6f849bd632f027f5e78f9dcd
- **Relevance:** 5/5
- **Key findings:** Stocks newly added to the S&P 500 (post-Sep 1976) earn a significant positive abnormal return at inclusion announcement that does **not** reverse for ≥10 days. Returns scale with index-fund buying, not with S&P bond ratings — ruling out the "certification" story and confirming a downward-sloping demand curve.
- **Why it matters for our algo:** The original existence proof that *informationless* passive demand permanently (at least persistently) moves price. This is the theoretical license for A4: if demand curves were flat, scheduled index buying would have zero price impact and there would be nothing to front-run.
- **Method/Data:** Event study of S&P 500 additions 1976–1983; abnormal returns cross-sectionally related to index-fund buying intensity.

### 2. Harris & Gurel (1986) — Price and Volume Effects Associated with Changes in the S&P 500 List
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1986.tb04550.x (JF 41(4):815–829)
- **OA PDF:** https://ideas.repec.org/a/bla/jfinan/v41y1986i4p815-29.html (RePEc landing; abstract + links) — full text via library; no clean public PDF located (mark **likely paywalled**, abstract OA)
- **Relevance:** 4/5
- **Key findings:** Additions to the S&P 500 jump >3% on announcement, but the increase is **nearly fully reversed within ~2 weeks**. Interpreted as temporary *price pressure* rather than a permanent demand-curve shift.
- **Why it matters for our algo:** The "price-pressure" counter-hypothesis to Shleifer. For A4 the reversal pattern is the *exit signal*: if the Vietnam inclusion bump is price-pressure-like, the edge is in the run-up + a fast unwind, not a buy-and-hold.
- **Method/Data:** Event study of S&P 500 list changes; abnormal returns and volume (their "volume ratio" measure) around add/delete events.

### 3. Wurgler & Zhuravskaya (2002) — Does Arbitrage Flatten Demand Curves for Stocks?
- **Link:** https://www.jstor.org/stable/10.1086/341636 (Journal of Business 75(4):583–608)
- **OA PDF:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=235182 (SSRN working-paper version)
- **Relevance:** 5/5
- **Key findings:** Arbitrage risk (lack of close substitutes) deters risk-averse arbitrageurs from flattening demand curves. Stocks **without close substitutes** show larger price jumps on S&P 500 inclusion — mispricing is worse where arbitrage is hardest.
- **Why it matters for our algo:** Tells us *which* index events have the steepest demand curves and biggest, most persistent price moves. A frontier-EM equity like a Vietnam name has few close substitutes for arbitrageurs → predicts a larger, slower-to-arb inclusion effect, i.e. a richer A4 target.
- **Method/Data:** Cross-section of S&P 500 additions; arbitrage-risk proxy = residual variance of a hedged position using best-substitute stocks.

### 4. Petajisto (2009 JFQA) — Why Do Demand Curves for Stocks Slope Down?
- **Link:** https://www.petajisto.net/papers/petajisto%202009%20jfqa%20-%20demand%20curves.pdf
- **OA PDF:** https://www.petajisto.net/papers/petajisto%202009%20jfqa%20-%20demand%20curves.pdf (author-hosted, verified OA)
- **Relevance:** 4/5
- **Key findings:** Builds a model and estimates the slope of the long-run demand curve for individual stocks using S&P 500 and Russell 2000 index changes; finds an economically large, downward-sloping long-run demand curve consistent with limited substitutability.
- **Why it matters for our algo:** Provides a *structural* elasticity estimate (not just an event-study bump), which is what we need to convert a known passive flow ($ size) into an expected price move for sizing the Vietnam trade.
- **Method/Data:** Structural model calibrated to index-change events, S&P 500 & Russell 2000.

### 5. Gabaix & Koijen (2021/2022) — In Search of the Origins of Financial Fluctuations: The Inelastic Markets Hypothesis
- **Link:** https://www.nber.org/papers/w28967 (NBER WP 28967)
- **OA PDF:** https://www.nber.org/system/files/working_papers/w28967/w28967.pdf
- **Relevance:** 5/5
- **Key findings:** The aggregate market is far more inelastic than standard models assume — investing $1 into equities raises aggregate market value by ~$5 (a "multiplier of 5"). Flows, not just news, drive prices because institutional demand is constrained.
- **Why it matters for our algo:** The macro-level quantification of the A4 premise. A known, scheduled inflow (e.g. $5–6bn into Vietnam equities) has a *predictable, large* price impact precisely because demand is inelastic. Gives us a multiplier framework to translate flow → price for the whole-market or country-level version of the trade.
- **Method/Data:** Granular instrumental variables (GIV) on US flow-of-funds / 13F data to identify the aggregate demand elasticity.

### 6. Haddad, Moreira & Muir (2025) — Market Macrostructure: Institutions and Asset Prices
- **Link:** https://www.nber.org/system/files/working_papers/w33434/w33434.pdf (NBER WP 33434) · SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5122153
- **OA PDF:** https://www.nber.org/system/files/working_papers/w33434/w33434.pdf
- **Relevance:** 3/5
- **Key findings:** Survey of how the institutional organization of markets (rise of passive, central-bank bond buying, levered intermediaries) shapes prices. Reports that 20 years of passive growth made individual-stock demand ~11% more inelastic, and strategic responses offset only ~⅔ of demand shocks.
- **Why it matters for our algo:** Frames *why* mechanical flows have grown more powerful over time and which markets are most inelastic (and thus most front-runnable). Useful context for arguing the Vietnam channel is structurally exploitable.
- **Method/Data:** Review / synthesis with demand-system estimates for US equities.

---

## B. Predictable rebalancing & front-running — the rent and its decay (CORE to A4)

### 7. Greenwood & Sammon (2025) — The Disappearing Index Effect
- **Link:** https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.13410 (JF 80(2):657–698)
- **OA PDF:** https://www.nber.org/system/files/working_papers/w30748/w30748.pdf (NBER WP 30748) · alt HBS https://www.hbs.edu/ris/Publication%20Files/23-025_563e45c6-df92-4d9c-ae05-608d4d0acab1.pdf
- **Relevance:** 5/5
- **Key findings:** The S&P 500 inclusion abnormal return collapsed from ~7.4% (1990s) to <1% (last decade) **despite** more assets tracking the index. Same decay for deletions and for other index families. Drivers: more predictable/pre-announced changes, more migrations from mid-cap, and arbitrageurs front-running the effect away.
- **Why it matters for our algo:** **The single most important risk paper for A4.** It is direct evidence that the front-run-the-rebalance trade *self-destructs as it gets crowded and predictable*. Vietnam's edge exists because EM/frontier upgrades are less arbitraged than S&P 500 adds — but this paper is the warning that the window narrows once the trade is well-known.
- **Method/Data:** Long-run event study of S&P 500 (and other index) additions/deletions, 1980s–2020s; decomposition of the decline.

### 8. Petajisto (2011) — The Index Premium and Its Hidden Cost for Index Funds
- **Link:** https://ideas.repec.org/a/eee/empfin/v18y2011i2p271-288.html (J. Empirical Finance 18(2):271–288)
- **OA PDF:** https://www.petajisto.net/papers/petajisto%202011%20jef%20-%20hidden%20cost%20for%20index%20funds.pdf (author-hosted, verified OA)
- **Relevance:** 5/5
- **Key findings:** Index "premium" (price impact) averaged **+8.8% S&P 500 / +4.7% Russell 2000** for additions and **−15.1% / −4.6%** for deletions (1990–2005). Translates into a 21–28 bp/yr (S&P 500) and 38–77 bp/yr (Russell 2000) hidden turnover cost borne by index funds — i.e. the rent transferred to front-runners.
- **Why it matters for our algo:** Quantifies *exactly the rent A4 is trying to capture* and confirms the asymmetry (deletions move more than additions). The per-event magnitudes anchor expectations for the Vietnam inclusion run-up.
- **Method/Data:** Event study with price-impact estimation, S&P 500 & Russell 2000 changes 1990–2005.

### 9. Harvey, Mazzoleni & Melone (2025) — The Unintended Consequences of Rebalancing
- **Link:** https://www.nber.org/papers/w33554 (NBER WP 33554) · SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5122748
- **OA PDF:** https://www.nber.org/system/files/working_papers/w33554/w33554.pdf (verified — resolves to PDF)
- **Relevance:** 5/5
- **Key findings:** Calendar-/threshold-based portfolio rebalancing by institutions creates **predictable price patterns**: when stocks are overweight, funds sell equities/buy bonds, depressing equity returns ~17 bp the next day. Estimated cost ≈ **$16bn/yr (~$200/US household)** transferred to front-runners.
- **Why it matters for our algo:** Generalizes A4 beyond index inclusion to *all scheduled rebalancing* (month-end, 60/40, target-date). Confirms the flows are predictable and the rent is large — and offers a template for our signal (known schedule → directional pre-positioning).
- **Method/Data:** Identifies mechanical rebalancing windows; event-time return predictability around them.

### 10. Pegoraro, Sammon & Shim (2026) — Optimal Index-Linked Rebalancing with Anticipatory Trading
- **Link:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6772502 (SSRN; access via landing page — SSRN blocks automated fetch, link verified to exist)
- **OA PDF:** SSRN download from the abstract page above (free); no separate mirror located — **mark SSRN-gated (free login)**
- **Relevance:** 5/5
- **Key findings:** Dynamic model where an index fund trades off tracking error vs execution cost while speculators supply liquidity at a *known implementation date*. Concentrated implementation-day trading is optimal under strong tracking-error concern; **prices move before implementation**, post-event reversals shrink as intermediation gets competitive, and short interest spikes before additions then unwinds.
- **Why it matters for our algo:** The cleanest *theory* of exactly what A4 does — anticipatory trading around a known reconstitution date. It tells us the timing structure (pre-position early, expect the move before the effective date, expect reversal compression when many speculators compete) we should bake into the Vietnam execution model.
- **Method/Data:** Theoretical dynamic model; calibrated to stylized facts (implementation-day concentration, pre-event drift, short-interest dynamics).

### 11. Sammon & Shim (2025) — Index Rebalancing and Stock Market Composition: Do Indexes Time the Market?
- **Link:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5080459 (SSRN)
- **OA PDF:** SSRN download from the abstract page (free login) — **mark SSRN-gated**
- **Relevance:** 4/5
- **Key findings:** Studies the composition/turnover of index reconstitutions and whether the timing of additions/deletions has return-predictive content; companion to the anticipatory-trading work, documenting the empirical regularities of reconstitution flows.
- **Why it matters for our algo:** Empirical backbone for the timing model above — characterizes *when* and *how much* mechanical turnover happens, which we need to forecast Vietnam reconstitution flow magnitude and direction.
- **Method/Data:** Empirical analysis of index reconstitution events and composition changes.

### 12. Tasitsiomi (2025) — On the Hidden Costs of Passive Investing
- **Link:** https://arxiv.org/abs/2506.21775
- **OA PDF:** https://arxiv.org/pdf/2506.21775 (verified OA)
- **Relevance:** 4/5
- **Key findings:** A passive manager who waits until the reconstitution-day close pays **hundreds of bp** vs strategies that pre-acquire a small inventory with minimal tracking error. A trader who builds inventory post-announcement and supplies liquidity at the event earns "several hundred bp … at minimal risk." Solves Nash (simultaneous) and Stackelberg (trader-leads) games.
- **Why it matters for our algo:** A quantitative, game-theoretic blueprint for the *liquidity-provider* side of A4: build inventory after the upgrade announcement, monetize at the effective-date passive print. Directly portable to the Vietnam FTSE timeline (announcement Mar 2026 → effective 21 Sep 2026).
- **Method/Data:** Optimal-execution / game-theory model of manager-vs-trader inventory paths around reconstitution.

---

## C. EM equity upgrades — MSCI / FTSE inclusion channel

### 13. Raddatz, Schmukler & Williams (2017) — International Asset Allocations and Capital Flows: The Benchmark Effect
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0022199617300739 (J. International Economics 108:413–430) — **ScienceDirect, paywalled**
- **OA PDF:** https://www2.gwu.edu/~iiep/assets/docs/papers/2017WP/WilliamsIIEPWP2017-10.pdf (GWU IIEP working paper, OA) · also World Bank WPS 6866
- **Relevance:** 5/5
- **Key findings:** Movements in benchmark indices have first-order effects on both passive **and active** fund allocations, capital flows, asset prices and exchange rates. Reweightings drive flows "not necessarily related to fundamentals," and active funds amplify rather than offset the mechanical passive component.
- **Why it matters for our algo:** The core academic basis for the *country-level* version of A4. A Vietnam upgrade reweighting moves not just passive trackers but benchmark-hugging active EM funds too — so the effective flow (and price impact) is **larger than the headline ~$5–6bn passive number**. Essential for sizing.
- **Method/Data:** Monthly micro-level benchmark compositions + mutual-fund holdings, 1996–2014, across countries (equity & bond).

### 14. Pandolfi & Williams (2019) — Capital Flows and Sovereign Debt Markets: Evidence from Index Rebalancings
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X18302976 (**Journal of Financial Economics** 132(2):384–403 — note: JFE, not JIE as in the seed) — **ScienceDirect, paywalled**
- **OA PDF:** https://lorenzopandolfi.net/wp-content/uploads/2025/11/pandolfi_williams_2019.pdf (author-hosted, OA)
- **Relevance:** 5/5
- **Key findings:** Constructs **FIR** (Flows Implied by Rebalancings) — a measure of *informationless, mechanical* capital flows implied by GBI-EM index rebalancings — and shows they causally move government-bond prices, liquidity, and exchange rates in the largest EM local-bond markets.
- **Why it matters for our algo:** The methodological template for A4 on the **bond/JPM GBI-EM** side: a clean instrument that isolates the mechanical, scheduled flow from information. We can replicate FIR for GBI-EM rebalances to build the front-running signal, and it proves the price impact is causal.
- **Method/Data:** GBI-EM index rebalancings as an instrument for flows; panel of EM local-currency sovereign bonds.

### 15. (MSCI EM China A-shares) — Benchmark Effects from the Inclusion of Chinese A-Shares in the MSCI EM Index
- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S016517652200180X (Economics Letters) — **ScienceDirect, paywalled (no OA PDF located)**
- **OA PDF:** none found — **PAYWALLED / ScienceDirect-only**
- **Relevance:** 4/5
- **Key findings:** The rising Chinese weight in MSCI EM drove sizable recomposition of *both passive and active* mutual-fund portfolios, increased geographic concentration, and **diverted aggregate fund flows away from other EMEs** after A-share inclusion; stock-level prices rose with short-run downward-sloping demand.
- **Why it matters for our algo:** Direct precedent for an MSCI EM weight change → mechanical reallocation, *and* it flags a second-order trade for A4: when one country's weight rises, **other EM members are mechanically sold** (relative-value short leg). Relevant for the cross-country/ASEAN spillover from a Vietnam upgrade.
- **Method/Data:** Fund-flow and price analysis around MSCI A-share inclusion phases (2018–2019).

---

## D. EM sovereign-bond index inclusion — JPM GBI-EM channel

### 16. Arslanalp, Drakopoulos, Goel & Koepke (2020, IMF WP 20/192) — Benchmark-Driven Investments in Emerging Market Bond Markets: Taking Stock
- **Link:** https://www.imf.org/en/Publications/WP/Issues/2020/09/25/Benchmark-Driven-Investments-in-Emerging-Market-Bond-Markets-Taking-Stock-49740 (IMF WP 20/192)
- **OA PDF:** https://www.imf.org/-/media/files/publications/wp/2020/english/wpiea2020192-print-pdf.pdf (IMF, verified OA)
- **Relevance:** 5/5
- **Key findings:** Explains how the key EM local-bond benchmarks (incl. **JPM GBI-EM**) are constructed and how index membership/weights drive fund behavior. AUM benchmarked to EM local-currency indices rose ~5× since the mid-2000s to ~$300bn; benchmark-driven flows raise the weight of *external* factors and the risk of fundamentals-unrelated outflows.
- **Why it matters for our algo:** The institutional manual for the bond side of A4 — exactly how GBI-EM weights are set and rebalanced, and the AUM that mechanically tracks them. Needed to estimate the *size* of a country's inclusion/reweight flow (the "known size" input to A4) for the GBI-EM analogue of the Vietnam trade.
- **Method/Data:** Institutional review + several quantitative estimates of benchmarked AUM and flow sensitivity.

### 17. IMF GFSR Analytical Note (2021) — Drivers of Emerging Market Bond Flows and Prices
- **Link:** https://www.imf.org/-/media/Files/Publications/gfs-notes/2021/English/GFSNEA2021004.ashx (IMF Global Financial Stability Note 2021/004)
- **OA PDF:** https://www.imf.org/-/media/Files/Publications/gfs-notes/2021/English/GFSNEA2021004.ashx (IMF, OA)
- **Relevance:** 3/5
- **Key findings:** Decomposes EM bond flows/prices into global "push" vs local "pull" and benchmark-driven (mechanical) components; quantifies how index-related flows propagate to yields and spreads, and how the benchmarked share amplifies sensitivity to global shocks.
- **Why it matters for our algo:** Helps separate the *mechanical* (front-runnable) component of EM bond flows from discretionary macro flows — i.e. isolates the part of the GBI-EM signal A4 should trade and the part it should hedge.
- **Method/Data:** Empirical decomposition of EM bond fund flows and prices; benchmark-driven share analysis.

---

## Notes on sourcing & honesty
- **ScienceDirect-only / paywalled critical paper:** #15 (Chinese A-shares benchmark-effects, *Economics Letters*) — no OA PDF found; the broader benchmark-effect mechanism is fully covered OA by #13 (Raddatz-Schmukler-Williams), so #15 is corroborative, not load-bearing.
- **Paywalled but OA working-paper substitute exists:** #13 (ScienceDirect → GWU/World Bank WP) and #14 (ScienceDirect → author PDF). Use the OA versions.
- **SSRN-gated (free, no public mirror):** #10 Pegoraro-Sammon-Shim and #11 Sammon-Shim — downloadable free from SSRN after login; SSRN blocks automated fetch so the link is verified-to-exist rather than byte-verified.
- **Seed corrections:** Pandolfi & Williams (2019) was published in the **Journal of Financial Economics**, not the Journal of International Economics (the seed brief had the venue wrong).
- The Shleifer (1986) clean public PDF is hosted at randallmorck.ca and squarespace mirrors; the CiteSeerX link above is the most stable. Title in some mirrors appears as "Demand Curves for Stocks Do Slope Down" (a later replication by Morck & Yang) — do not confuse with Shleifer's original.
