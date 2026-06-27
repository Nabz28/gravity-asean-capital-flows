# Cluster 07 — Carry Trade, UIP Failure & Currency Crash Risk

**Project:** Gravity-ASEAN
**Alpha A5:** Harvest ASEAN carry, but use flow/regime detection as the de-risking switch.
**Anchor finding (our data):** carry vs. capital-attraction correlation = **−0.72** → carry is *risk*, not an attractor; UIP fails; high-carry currencies crash in risk-off. This literature is the theoretical and empirical backbone for treating carry as a risk-loading to be switched off, not a signal to be chased.

**Curatorial thesis:** The cluster establishes four things our algo relies on: (1) carry returns are real and large but are compensation for a *crash-prone* risk factor, not free alpha (LRV 2011, Menkhoff et al. 2012, Lettau-Maggiori-Weber 2014); (2) the risk is conditional/asymmetric — it detonates in global risk-off (Brunnermeier-Nagel-Pedersen 2009, Daniel-Hodrick-Lu 2017, Rafferty); (3) the *switch* is observable ex-ante via global volatility (VIX), the global financial cycle, and capital-flow co-movement (Menkhoff et al. 2012, Miranda-Agrippino-Rey 2020, Kalemli-Özcan-Varela 2021); (4) the EM/UIP-premium version of the effect is exactly the −0.72 we measured — UIP premium co-moves *positively* with VIX and *negatively* with capital inflows (Kalemli-Özcan-Varela 2021).

**Verification note:** "Verified" = direct PDF URL returned a live `application/pdf` binary (byte-size noted). Several NBER/host PDFs return compressed streams that the extractor can't parse as text; a successful binary download is treated as confirmation the OA file is live. AER / QJE / RFS / JF / JFE final versions are paywalled; OA = NBER working paper, author-hosted, or institutional-repository copy.

---

## 1. Lustig, Roussanov & Verdelhan (2011) — *Common Risk Factors in Currency Markets*
- **Link:** RFS 24(11):3731–3777 — https://academic.oup.com/rfs/article-abstract/24/11/3731/1589752
- **OA PDF:** NBER w14082 — https://www.nber.org/papers/w14082 (working-paper); SSRN — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1139447; MIT DSpace — https://dspace.mit.edu/handle/1721.1/66103
- **Relevance:** 5/5
- **Key findings:** Two factors price the cross-section of currency returns: a **dollar factor** (RX, average return) and a **slope/carry factor (HMLFX)** — long high-rate, short low-rate currencies. High-rate currencies load *more* on HMLFX. The slope factor is tightly linked to **global equity-market volatility** — i.e., it is a global-risk factor, so carry is compensation for bearing it.
- **Why it matters for our algo:** This is the canonical "carry = systematic risk factor" result. It justifies modeling ASEAN carry as a *factor loading* whose premium is harvestable only when the global-risk state is benign. The HMLFX-vs-global-vol link is the conceptual parent of our VIX/flow de-risking switch.
- **Method/Data:** Portfolio sorts on forward discount; 35+ currencies; no-arbitrage 2-factor (country-specific + global) SDF model; 1983–2009.

## 2. Brunnermeier, Nagel & Pedersen (2009) — *Carry Trades and Currency Crashes*
- **Link:** NBER Macroeconomics Annual 2008, vol. 23 — https://www.journals.uchicago.edu/doi/10.1086/593088
- **OA PDF:** **VERIFIED** NBER w14473 (254KB) — https://www.nber.org/system/files/working_papers/w14473/w14473.pdf
- **Relevance:** 5/5
- **Key findings:** Carry-trade returns are **negatively skewed** — "going up by the stairs, down by the elevator." Crashes coincide with **funding-liquidity shocks** and spikes in the VIX; carry positions unwind when funding constraints bind and risk appetite collapses. Skewness is *increasing* in the interest-rate differential (more carry → more crash risk).
- **Why it matters for our algo:** The single most important paper for A5's thesis. It is the mechanism behind our −0.72: carry currencies attract flows in calm, then crash on risk-off/funding stress. Directly motivates a **VIX / funding-liquidity de-risking trigger** as the switch.
- **Method/Data:** Weekly carry returns vs. VIX, TED spread, speculator futures positions (CFTC); 8 currencies vs USD; 1986–2008.

## 3. Menkhoff, Sarno, Schmeling & Schrimpf (2012) — *Carry Trades and Global Foreign Exchange Volatility*
- **Link:** Journal of Finance 67(2):681–718 — https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.2012.01728.x
- **OA PDF:** SSRN — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1342968; City Research Online (OA) — https://openaccess.city.ac.uk/id/eprint/3391/
- **Relevance:** 5/5
- **Key findings:** A **global FX volatility innovation factor** prices the cross-section of carry returns: high-rate currencies have *low* (negative) betas to global vol — they pay off poorly exactly when global vol spikes. Liquidity is a secondary but related channel. Carry is the short leg of a global-volatility insurance trade.
- **Why it matters for our algo:** Gives a *tradeable, observable* state variable — global FX volatility — as the de-risking switch input. This is the academic basis for using a realized/implied-vol regime filter to cut ASEAN carry exposure before the unwind.
- **Method/Data:** Global FX vol = average absolute daily FX return across currencies; portfolio sorts + cross-sectional asset pricing; 1983–2009; 48 currencies.

## 4. Lettau, Maggiori & Weber (2014) — *Conditional Risk Premia in Currency Markets and Other Asset Classes*
- **Link:** JFE 114(2):197–225 — https://www.sciencedirect.com/science/article/abs/pii/S0304405X14001433 *(ScienceDirect)*
- **OA PDF:** **VERIFIED-host** NBER w18844 — https://www.nber.org/system/files/working_papers/w18844/revisions/w18844.rev0.pdf; eScholarship — https://escholarship.org/uc/item/1kz1h4hk
- **Relevance:** 5/5
- **Key findings:** A **Downside-Risk CAPM (DR-CAPM)** prices currencies (and equities, commodities, sovereign bonds) with a single market factor. The high-minus-low carry beta to the market is **much larger conditional on bad market states**, when the price of risk is also high. Carry pays a premium precisely because it loses in downturns.
- **Why it matters for our algo:** Formalizes "carry beta is state-dependent and worst in risk-off." Supports a *conditional* exposure rule: scale ASEAN carry down as a function of downside-market-state probability, not a static allocation.
- **Method/Data:** Downside beta estimation conditional on US market return; cross-asset; 1974–2010.

## 5. Daniel, Hodrick & Lu (2017) — *The Carry Trade: Risks and Drawdowns*
- **Link:** Critical Finance Review 6(2):211–262 — https://www.emerald.com/cfr/article-abstract/6/2/211/1322410
- **OA PDF:** **VERIFIED** Columbia (293KB) — https://business.columbia.edu/sites/default/files-efs/pubfiles/6378/Daniel.Hodrick.Lu.Carry%20Trade.Critical%20Finance%20Review.2017.pdf; NBER w20433 — https://www.nber.org/system/files/working_papers/w20433/w20433.pdf
- **Relevance:** 5/5
- **Key findings:** Distinguishes **dollar-neutral** carry (highly negatively skewed, big drawdowns, correlated with risk factors) from **dollar-carry** (less skew). Crucially, **dynamic carry strategies that condition on volatility / drawdown signals improve Sharpe ratios** and cut downside — i.e., a de-risking overlay *works* empirically.
- **Why it matters for our algo:** Direct evidence that a volatility/regime-conditioned switch on a carry book improves risk-adjusted returns — this is essentially a backtest of A5's core design choice.
- **Method/Data:** G10 carry portfolios; skewness, max drawdown, conditioning rules; 1976–2013.

## 6. Lustig & Verdelhan (2007) — *The Cross Section of Foreign Currency Risk Premia and Consumption Growth Risk*
- **Link:** AER 97(1):89–117 — https://www.aeaweb.org/articles?id=10.1257/aer.97.1.89
- **OA PDF:** NBER w11104 — https://www.nber.org/papers/w11104; revised NBER w13129 PDF — https://www.nber.org/system/files/working_papers/w13129/revisions/w13129.rev1.pdf
- **Relevance:** 4/5
- **Key findings:** Foundational seed of the carry-as-risk research program: the cross-section of currency excess returns (sorted on interest rates) is partly explained by **US consumption-growth risk** — high-rate currencies do badly in US bad times. UIP fails because investors demand a consumption-risk premium.
- **Why it matters for our algo:** Establishes that carry compensates for *bad-times* risk tied to the US/global cycle — the macro foundation for why a US-cycle/global-risk switch (not a local one) governs the ASEAN carry premium.
- **Method/Data:** 8 interest-sorted currency portfolios; consumption-CAPM / Durable-CCAPM; 1953–2002.

## 7. Koijen, Moskowitz, Pedersen & Vrugt (2018) — *Carry*
- **Link:** JFE 127(2):197–225 — https://www.sciencedirect.com/science/article/abs/pii/S0304405X17302666 *(ScienceDirect)*
- **OA PDF:** **VERIFIED-host** NBER w19325 — https://www.nber.org/system/files/working_papers/w19325/w19325.pdf; AQR — https://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2019/04/Carry.pdf
- **Relevance:** 4/5
- **Key findings:** Generalizes "carry" to all asset classes (FX, bonds, equities, commodities, credit). Carry predicts returns in time-series and cross-section everywhere. Carry strategies suffer **large losses in "carry-unwind" episodes that are correlated across asset classes** — a global liquidity/recession state.
- **Why it matters for our algo:** Tells us carry-unwind is a *cross-asset, global* event — so the de-risking switch should read a global-risk aggregate, and ASEAN-FX carry will co-crash with other carry books. Useful for portfolio-level hedging logic.
- **Method/Data:** Model-free carry definition; global multi-asset; carry "drawdown" / recession-state analysis; 1980s–2012.

## 8. Burnside, Eichenbaum, Kleshchelski & Rebelo (2011) — *Do Peso Problems Explain the Returns to the Carry Trade?*
- **Link:** RFS 24(3):853–891 — https://academic.oup.com/rfs/article-abstract/24/3/853/1591669
- **OA PDF:** NBER w14054 (rev2) — https://www.nber.org/system/files/working_papers/w14054/revisions/w14054.rev2.pdf
- **Relevance:** 4/5
- **Key findings:** Carry payoffs are large and ~uncorrelated with traditional risk factors. The "peso problem" interpretation: returns reflect a rare disaster where the **stochastic discount factor is very high** (not merely large negative payoffs). Hedged carry (with options) still profitable — crash insurance is underpriced/expensive.
- **Why it matters for our algo:** Sharpens the de-risking case: the tail event that kills carry is a *high-marginal-utility* state. Argues the switch must pre-empt the tail (you can't cheaply insure it after the fact), reinforcing a leading-indicator (flow/regime) trigger over a reactive one.
- **Method/Data:** Carry returns + currency options; SDF-implied peso event; 1976–2009.

## 9. Engel (2016) — *Exchange Rates, Interest Rates, and the Risk Premium*
- **Link:** AER 106(2):436–474 — https://www.aeaweb.org/articles?id=10.1257/aer.20121365
- **OA PDF:** Semantic Scholar (PDF) — https://www.semanticscholar.org/paper/3605433b6accc5dadb40edff26575f8fc0ca5db5 (author working-paper copies circulate; AER final paywalled)
- **Relevance:** 4/5
- **Key findings:** Reconciles two puzzles: (a) high-rate currencies have high *expected* short-term returns (the carry/UIP puzzle), yet (b) high *real*-rate currencies are *stronger than UIP predicts* in levels. Shows the FX risk premium and its dynamics must be **time-varying and sign-switching** to fit both — a nuanced, modern statement of UIP failure.
- **Why it matters for our algo:** Warns that the carry premium is *not* a stable constant — it is conditional and can reverse. Justifies a regime-switching specification rather than a fixed carry tilt.
- **Method/Data:** Survey + new theory; reconciles UIP regressions with real-rate/level evidence.

## 10. Engel (1996) — *The Forward Discount Anomaly and the Risk Premium: A Survey of Recent Evidence*
- **Link:** Journal of Empirical Finance 3(2):123–192 — https://ideas.repec.org/a/eee/empfin/v3y1996i2p123-192.html *(ScienceDirect for full text)*
- **OA PDF:** No clean OA copy located; NBER w5312 precursor — https://www.nber.org/papers/w5312 (working-paper form). **Honest flag: OA PDF uncertain — final is ScienceDirect/Elsevier paywalled.**
- **Relevance:** 3/5
- **Key findings:** The canonical survey of the **forward premium anomaly**: forward rates are biased predictors; the forward discount often points the *wrong way* for the subsequent spot change. Catalogs risk-premium vs. expectational-error explanations.
- **Why it matters for our algo:** Background/citation anchor establishing UIP failure as a robust, long-documented stylized fact — the premise A5 is built on. Lower operational relevance (no switch design) but essential lineage.
- **Method/Data:** Literature survey; forward-premium regressions across studies.

## 11. Fama (1984) — *Forward and Spot Exchange Rates*
- **Link:** Journal of Monetary Economics 14(3):319–338 — https://ideas.repec.org/a/eee/moneco/v14y1984i3p319-338.html *(ScienceDirect for full text)*
- **OA PDF:** No author OA PDF located (1984 Elsevier). **Honest flag: PAYWALLED — ScienceDirect-only; no legitimate free PDF found.** RePEc abstract/metadata only.
- **Relevance:** 4/5
- **Key findings:** The origin of the **"Fama puzzle"**: decomposes the forward-spot relationship and shows the forward-premium regression slope is reliably *negative*, implying the risk premium is (i) negatively correlated with expected depreciation and (ii) more variable than expected depreciation. UIP is rejected.
- **Why it matters for our algo:** The seminal statement that carry exists *because* UIP fails systematically — the root citation for "carry = exploiting a persistent UIP deviation that carries embedded risk." Conceptually load-bearing even though operationally upstream.
- **Method/Data:** Forward-premium regressions; major currencies vs USD; floating-rate era to 1984.

## 12. Verdelhan (2018) — *The Share of Systematic Variation in Bilateral Exchange Rates*
- **Link:** Journal of Finance 73(1):375–418 — https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.12587
- **OA PDF:** MIT DSpace — https://dspace.mit.edu/handle/1721.1/122354; ECB conf. PDF — https://www.ecb.europa.eu/events/pdf/conferences/130627/2.1a_A.Verdelhan_Paper.pdf; SSRN — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1930516
- **Relevance:** 3/5
- **Key findings:** Two factors — a **dollar factor** and a **carry (HMLFX) factor** — explain a large, time-varying share of bilateral exchange-rate variation. Dollar-beta sorts produce a distinct cross-section orthogonal to the carry factor. Systematic share rises in turbulent periods.
- **Why it matters for our algo:** Confirms ASEAN bilateral rates are driven substantially by *common* dollar/carry factors (not idiosyncratic), so a global-state switch is the right control variable. The rising systematic share in turbulence supports regime-conditioning.
- **Method/Data:** Factor decomposition of bilateral FX; dollar-beta sorts; 1983–2010s.

## 13. Lustig, Roussanov & Verdelhan (2014) — *Countercyclical Currency Risk Premia*
- **Link:** JFE 111(3):527–553 — https://www.sciencedirect.com/science/article/abs/pii/S0304405X1300305X *(ScienceDirect)*
- **OA PDF:** **VERIFIED** MIT (792KB) — http://web.mit.edu/adrienv/www/LRV_JFE_2014.pdf; NBER w16427 — https://www.nber.org/papers/w16427
- **Relevance:** 4/5
- **Key findings:** Introduces the **"dollar carry trade"** — go long/short the USD basket based on the average forward discount (US vs rest-of-world rates). Returns are large, **countercyclical**, and compensate for shorting the dollar in *bad global times*. The aggregate price of currency risk is time-varying and high in recessions.
- **Why it matters for our algo:** The premium itself is *countercyclical and time-varying* — exactly the property A5 exploits. The average-forward-discount state variable is a clean, computable input for the de-risking switch alongside VIX.
- **Method/Data:** Dollar-carry portfolios sorted on US-vs-world avg forward discount; cyclicality vs US recessions; 1983–2010.

## 14. Rafferty (2012, WP; later JFQA-related) — *Currency Returns, Skewness and Crash Risk*
- **Link:** SSRN working paper — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2022920 (related published work: "Skewness Risk Premia and the Cross-Section of Currency Returns," JFQA — https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/skewness-risk-premia-and-the-cross-section-of-currency-returns/1BBBEF83D79377FDBF6545BECAA06C3F)
- **OA PDF:** SSRN download (free) — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2022920
- **Relevance:** 4/5
- **Key findings:** Constructs a **global currency skewness factor** (intramonth daily skewness, signed by interest differential, averaged across currencies). High-return carry portfolios co-vary positively with it; the skewness factor prices the cross-section *better* than existing FX risk factors. Carry = bearing global crash/skewness risk.
- **Why it matters for our algo:** Gives a concrete, computable **crash-risk state variable** (realized signed skewness) that can feed the de-risking switch — a more direct crash proxy than VIX for FX books.
- **Method/Data:** Realized intramonth FX skewness; global skewness factor; portfolio sorts; ~1985–2010.

## 15. Miranda-Agrippino & Rey (2020) — *U.S. Monetary Policy and the Global Financial Cycle*
- **Link:** Review of Economic Studies 87(6):2754–2776 — https://academic.oup.com/restud/article/87/6/2754/5834728
- **OA PDF:** Author copy (host live, transient socket on fetch) — http://helenerey.eu/Content/_Documents/MirandaAgrippinoRey_REStud_Final.pdf; NBER w21722 — https://www.nber.org/papers/w21722; LBS Research Online — http://lbsresearch.london.edu/id/eprint/1400/
- **Relevance:** 4/5
- **Key findings:** A **single global factor** drives a large share of risky-asset price variation worldwide (the "Global Financial Cycle"). US monetary tightening contracts the GFCy, raises global risk aversion, and triggers capital outflows from risk assets / EMs. The GFCy is closely tied to the VIX.
- **Why it matters for our algo:** Identifies the *driver* of the risk-off states that crash carry — US monetary policy → GFCy → EM/ASEAN outflows. Supports using a GFCy/US-policy proxy (alongside VIX) as a leading input to the de-risking switch; ties directly to our capital-flow variable.
- **Method/Data:** Bayesian VAR; global dynamic factor on ~858 risky-asset prices; high-frequency US MP shocks; 1980–2010s.

## 16. Kalemli-Özcan & Varela (2021) — *Five Facts about the UIP Premium*
- **Link:** NBER w28923 — https://www.nber.org/papers/w28923
- **OA PDF:** NBER (rev1) — https://www.nber.org/system/files/working_papers/w28923/revisions/w28923.rev1.pdf; author copy — https://sebnemkalemliozcan.com/assets/workingpapers/draft_2024_march_nber.pdf
- **Relevance:** 5/5
- **Key findings:** Five facts on UIP deviations for 34 currencies. **(1)** The UIP premium co-moves with **global risk (VIX) for all currencies**; **(2)** for **EM currencies specifically there is a *negative* co-movement between the UIP premium and capital inflows**; **(3)** country/policy-uncertainty risk drives both, via interest-rate differentials; **(4)** no overshooting/predictability-reversal puzzle once survey expectations are used. The carry/UIP premium is a *risk* compensation that spikes in risk-off and as inflows reverse.
- **Why it matters for our algo:** This is essentially the academic statement of our **−0.72**: in EMs, high carry / UIP premium coincides with *outflows* and *high VIX* — carry is anti-correlated with capital attraction. It empirically validates A5's premise and tells us *which* observables (VIX + capital-flow co-movement + policy-uncertainty) to wire into the de-risking switch for ASEAN.
- **Method/Data:** 34 advanced + EM currencies; UIP premium vs VIX, capital flows, policy uncertainty; survey-based exchange-rate expectations; panel; ~2000s–2019.

---

## Cross-cutting takeaways for A5 (the de-risking switch)

1. **Carry is a risk-factor loading, not alpha** (LRV 2011, Menkhoff 2012, Lettau-Maggiori-Weber 2014). Treat ASEAN carry as exposure to global FX-vol / downside risk.
2. **The crash is conditional and observable ex-ante.** State variables with literature support, in rough priority for our switch:
   - **Global FX volatility / VIX** (Menkhoff 2012; BNP 2009; Kalemli-Özcan-Varela 2021)
   - **Capital-flow co-movement (EM-specific, negative)** — closest to our −0.72 (Kalemli-Özcan-Varela 2021)
   - **Global Financial Cycle / US monetary policy** (Miranda-Agrippino-Rey 2020)
   - **Realized signed FX skewness / funding liquidity** (Rafferty; BNP 2009)
   - **Average forward discount / dollar state** (LRV 2014; Verdelhan 2018)
3. **Conditioning the carry book on these states empirically improves Sharpe and cuts drawdown** (Daniel-Hodrick-Lu 2017) — direct support that A5's design is not just defensible but performance-enhancing.
4. **Pre-empt, don't react:** the tail is a high-marginal-utility/peso state and insurance is expensive after the fact (Burnside et al. 2011) — argues for *leading* flow/regime indicators over reactive vol triggers.

## ScienceDirect-only / paywalled criticals (no clean OA PDF)
- **Fama (1984)** — *J. Monetary Economics*: PAYWALLED, ScienceDirect-only. No legitimate free PDF located. (High relevance 4/5 — seminal UIP-failure citation; cite from RePEc metadata if PDF unobtainable.)
- **Engel (1996) survey** — *J. Empirical Finance*: OA PDF uncertain; NBER w5312 precursor is the closest free form. ScienceDirect for final.
- Final journal versions of **Lettau-Maggiori-Weber 2014, Koijen et al. 2018, LRV 2014** are ScienceDirect-hosted, but each has a fully usable NBER/author OA PDF (no access barrier in practice).
