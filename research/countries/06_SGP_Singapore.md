# Singapore (SGP) — Gravity Country Dossier

> Scope: Singapore-only capital-flow microstructure + the best country-specific empirical studies.
> Singapore is an unusual Gravity node: it is an **international financial centre**, so a large share of
> "foreign flows" is intermediated/booked here rather than destined for the domestic economy. The
> exchange rate (S$NEER) is the **policy instrument**, not the residual — this inverts the usual
> push-pull causal chain and is the single most important fact for modelling SGP. Treat SGD, SGS
> yields, and STI as three loosely-coupled instruments where the FX leg is policy-anchored.

---

## 1. Market structure (foreigner view)

**FX convertibility & regime — fully convertible, exchange-rate-CENTRED policy (BBC band).**
- The SGD is **fully convertible**; no capital controls on portfolio flows. Singapore has an open
  capital account and is a top-3 global FX trading hub.
- **Monetary policy targets the exchange rate, not interest rates.** MAS manages the
  **S$NEER (nominal effective exchange rate)** within an undisclosed policy **band** around a central
  parity that **crawls** at a chosen slope — the classic **basket-band-crawl (BBC)** system, in place
  since 1981. MAS adjusts three levers at semi-annual (now quarterly-capable) reviews: **slope**
  (rate of crawl), **width** of the band, and **level** (re-centring). Domestic SGD interest rates are
  **endogenous** — they are determined by external rates plus expected SGD appreciation (uncovered
  interest parity holds tightly because of the open account). *This is the crux for Gravity:* a capital
  inflow does not freely move SGD; it is partly absorbed by MAS defending the band, and partly shows up
  in rates. The price consequence of a flow is split across FX (bounded by the band) and the rate curve.
- **No onshore/offshore split, no NDF.** SGD is deliverable and freely traded onshore and offshore —
  there is **no NDF market** (unlike INR/IDR/KRW/TWD). The one residual restriction is **MAS Notice 757**
  ("Lending of S$ to Non-Resident Financial Institutions"): banks may not extend SGD credit > S$5m to a
  non-resident FI where proceeds may be used to **speculate against the SGD**, and SGD raised by
  non-residents to fund offshore activity must be swapped to FX first. This is an anti-speculation
  safeguard, *not* a convertibility limit; the old "non-internationalisation" policy was progressively
  dismantled 1998–2004.

**Equity — Straits Times Index (STI), no general foreign-ownership limit.**
- Main index: **FTSE Straits Times Index (STI)**, 30 constituents (banks DBS/OCBC/UOB dominate weight),
  maintained by FTSE Russell + SPH + SGX. International benchmark: **MSCI Singapore Index / MSCI Singapore
  25-50** (~85% of free-float cap; the basis for the US ETF below).
- **Foreign ownership: essentially unrestricted** for listed equities in general. Sector caps exist only
  in a few strategic names (e.g. legacy limits on Singtel and the local banks were liberalised; media
  and a handful of utilities retain controls). For Gravity purposes, treat SGP equity as **fully open**.
- **Market cap:** SGX-listed equity ≈ **US$0.6–0.8 trillion** (mainboard). Note SGX is also a major
  **derivatives** venue — a large slice of pan-Asian (China A50, Nifty until 2023, JP, TW) futures risk is
  traded on SGX, so SGX activity is **not** a clean read on Singapore-domestic flows.

**Government bonds (SGS) — fully open to foreigners, in WGBI, AAA.**
- **Singapore Government Securities (SGS)** are **fully accessible to non-residents**; no quota, no
  withholding tax on SGS coupon for most holders, free repatriation. Singapore is one of the few **AAA**
  sovereigns in Asia.
- **Index membership:** SGS is a constituent of the **FTSE World Government Bond Index (WGBI)**. It is
  **NOT** in JPM **GBI-EM** (Singapore is classified developed/high-income, not EM). It carries a **FTSE
  Singapore Government Bond Index** sub-benchmark.
- Quirk: SGS is issued for **market-development / liquidity** reasons, not to fund deficits (Singapore runs
  fiscal surpluses). Supply is policy-driven. **Foreign-holding share** is published by MAS in the *SGS
  Statistics / Bonds & Bills* series but is comparatively **modest vs EM peers** (much of the demand base is
  domestic institutions, MAS, and reserve-style holders); SGS increasingly trades as a **regional safe
  haven** (2025–26 demand shift away from US Treasuries — Bloomberg/Eastspring) rather than a carry play.

---

## 2. Foreign-flow data sources

| Flow | Publisher | Series / URL | Notes |
|---|---|---|---|
| Equity institutional vs retail net buy (weekly) | **SGX** Research / Market Updates | `https://www.sgx.com/research-education/market-updates` and `https://www.sgx.com/research-education/data-reports` | SGX publishes **institutional vs retail** weekly net-buy by stock & sector. *Caveat:* SGX does **not** publish a clean resident/non-resident split the way Korea/Taiwan/Indonesia do — "institutional" is the closest proxy and includes domestic institutions. |
| Equity fund-flow tracker (weekly, by sector/stock) | **SGinvestors.io** (3rd-party, parses SGX) | `https://sginvestors.io/market/sgx-fund-flow-summary` ; `.../sgx-fund-flow-weekly-statistics` | Convenient machine-readable view of SGX institutional/retail/market-maker net flow. |
| STI-constituent weekly fund flow | **SG DLC / Société Générale** | `https://dlc.socgen.com/en/market/singapore-stocks-fund-flow` | Mirror of SGX weekly flow on STI names. |
| SGS prices/yields (daily) | **MAS eServices** | `https://eservices.mas.gov.sg/statistics/fdanet/BenchmarkPricesAndYields.aspx` | Daily benchmark SGS yields — the bond-leg target series. |
| SGS / bond-market statistics, savings bonds, T-bills, auctions | **MAS** | `https://www.mas.gov.sg/bonds-and-bills/bonds-and-bills-statistics` ; `.../SGS-Bond-Statistics` | Includes outstanding, auction bid-cover, and holder-composition data (foreign-holding share lives here / in MAS Annual Report). |
| Balance-of-payments / portfolio investment flows (quarterly) | **Department of Statistics Singapore (SingStat)** + MAS | `https://www.singstat.gov.sg` ; MAS *Monthly Statistical Bulletin* | Official portfolio inflow/outflow at the BoP level (residency-based). |
| Reserves & S$NEER policy stance | **MAS** | MAS *Monetary Policy Statement* (semi-annual/quarterly), official foreign reserves monthly | The policy band re-centrings are the FX regime shocks. |
| US-listed single-country ETF | **BlackRock iShares** | **`EWS` — iShares MSCI Singapore ETF** (NYSE Arca, inception 1996-03-12, tracks MSCI Singapore 25-50) | The cleanest **high-frequency US-session proxy** for foreign (USD-based) appetite for Singapore equity; EWS creation/redemption + premium/discount is a usable daily flow signal. |

**Best single flow source for Gravity:** **SGX weekly institutional-vs-retail net-buy** (equity leg) combined with **EWS** (daily USD-investor proxy) and **MAS daily SGS benchmark yields** (rate leg). Because there is no resident/non-resident equity split and no NDF, the FX leg must be read off **S$NEER vs the policy band**, not off a foreign-flow series.

---

## 3. Country-specific drivers

What empirically moves SGP instruments (Singapore-specific, beyond generic global push factors):

1. **The S$NEER policy band dominates the FX leg.** SGD moves are *bounded and mean-reverting toward the
   band centre*. A re-centring / slope change (MPS days) is the dominant SGD event — larger than any
   single flow. **Modelling implication:** SGD is a poor "free-float" flow proxy; trade the band, not the
   level. Capital-inflow pressure leaks into **rates and reserves**, not unlimited appreciation.
2. **Interest rates are imported (open-economy UIP).** SIBOR/SORA and SGS yields track US rates + expected
   SGD appreciation. US Treasury moves spill into SGS — but the spillover has **weakened** (2025–26 SGS
   decoupled from UST and rallied on safe-haven demand). Watch the **SGS–UST correlation regime** as a
   state variable.
3. **Bank trio = equity beta.** STI is dominated by DBS/OCBC/UOB; STI is effectively a **NIM / Asian-credit
   / rates** play. Foreign equity appetite for Singapore is largely appetite for the banks + REITs.
4. **S-REITs = a rate-sensitive yield sleeve** with heavy foreign participation; but empirically Singapore
   REIT returns are **less interest-rate-sensitive** than US/AU REITs (cross-country REIT studies), and
   S-REIT volatility receives spillover from SGD-FX and the equity market.
5. **Safe-haven / funding-currency duality.** SGD is **not** a classic safe haven (it tends to be vulnerable
   in high-stress regimes — Botman et al.), but Singapore became an **alternative USD funding source** in the
   GFC dollar squeeze. SGS, by contrast, increasingly behaves as a **regional safe-haven bond**.
6. **Entrepôt / FX-hub distortion.** A large share of measured flows is intermediation, not domestic demand.
   BoP portfolio flows and SGX derivatives turnover overstate "Singapore" exposure — de-noise before use.
7. **Reserve/sterilisation mechanics.** MAS absorbs inflow pressure via FX intervention + MAS Bills (since
   2011); sterilisation cost is low because rates are externally set. Reserve accumulation is a flow sink.

---

## 4. Key papers

1. **Managing Capital Flows: The Case of Singapore** — Hwee Kwan Chow (2008), ADBI Discussion Paper No. 86.
   - Link: https://www.adb.org/sites/default/files/publication/156725/adbi-dp86.pdf  · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1688822
   - OA PDF: **OA** (ADBI PDF above). Relevance **5/5**.
   - Findings: (a) Post-Asian-crisis capital-flow experience was "benign" because of fundamentals + the BBC
     exchange-rate regime, not because of controls; (b) the managed float deterred speculative attacks for
     decades; (c) inflow pressure is absorbed via reserves + flexible band, keeping it from forcing domestic
     overheating.
   - Why it matters: canonical statement that **in Singapore the FX regime intermediates the flow → price
     mapping** — exactly the causal structure Gravity must encode for SGP.

2. **Singapore's Exchange Rate Policy: Some Implementation Issues** — Hwee Kwan Chow (2007/2008),
   *Singapore Economic Review* / SMU SOE; World Scientific.
   - Link: https://ink.library.smu.edu.sg/soe_research/229/ · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1688831
   - OA PDF: likely **OA** via SMU InK repository. Relevance **5/5**.
   - Findings: mechanics of slope/width/level adjustment; how the band is operated; why interest rates are
     endogenous under the BBC system.
   - Why it matters: turns the band into operational state variables — gives Gravity the levers to read
     SGD "policy shocks" from.

3. **Exchange Rate Pass-Through over the Business Cycle in Singapore** — Tan Siang Meng, Joey Chew,
   Sam Ouliaris (2011), IMF Working Paper WP/11/141. (Precursor: **MAS Staff Paper No. 50**, 2009.)
   - Link (IMF WP): https://www.imf.org/external/pubs/ft/wp/2011/wp11141.pdf · MAS SP50:
     https://www.mas.gov.sg/publications/staff-papers/2009/mas-staff-paper-no-50-jun-2009
   - OA PDF: **OA** (IMF WP). Relevance **4/5**.
   - Findings: first-stage ERPT to import prices is near-complete by ~4 quarters; pass-through is
     **asymmetric over the cycle**.
   - Why it matters: quantifies how SGD moves transmit to inflation → why MAS uses FX as the lever → links
     the FX leg to the rate leg in Singapore.

4. **Herding in the Singapore Stock Exchange** — (2020) *Journal of Economics and Business*, vol. 109.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0148619519300712 · RePEc:
     https://ideas.repec.org/a/eee/jebusi/v109y2020ics0148619519300712.html
   - OA PDF: **PAYWALLED (ScienceDirect)**. Relevance **4/5**.
   - Findings: herding on SGX is **time-varying**, intensifies around market stress / sentiment shifts, and
     differs across size-based portfolios; microstructure shapes the herding signature.
   - Why it matters: tells Gravity that SGP price impact is **state-dependent** — flow→return elasticity is
     higher in herding regimes, so the trade is conditional, not constant.

5. **The impact of foreign trades on emerging-market liquidity** — (2016) *Pacific-Basin Finance Journal*,
   vol. 40(PA), pp. 1–16.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X16xxxxx (via RePEc:
     https://ideas.repec.org/a/eee/pacfin/v40y2016ipap1-16.html )
   - OA PDF: **PAYWALLED (ScienceDirect)**. Relevance **4/5** (Pacific-Basin incl. Singapore-region).
   - Findings: foreign trades affect **liquidity** (spreads/depth) in Asian markets; foreign flow is both a
     liquidity provider and, in stress, a liquidity drainer.
   - Why it matters: links foreign-flow intensity to the **execution cost** side of the Gravity trade.

6. **Singapore's Unique Monetary Policy: How Does It Work?** — Eric Parrado (2004), IMF Working Paper
   WP/04/10.
   - Link: https://www.imf.org/external/pubs/ft/wp/2004/wp0410.pdf (ResearchGate mirror:
     https://www.researchgate.net/publication/228288136 )
   - OA PDF: **OA** (IMF WP). Relevance **4/5**.
   - Findings: formal model of the BBC band; shows the SGD band rule is well-identified and the system is
     observationally close to an exchange-rate target with managed flexibility.
   - Why it matters: gives an estimable band-rule Gravity can use to compute SGD "policy-implied fair value"
     and deviations.

7. **An Empirical Analysis of Exchange Rate Pass-Through in Singapore** — Chew, Ouliaris, Tan (2009),
   MAS Staff Paper No. 50.
   - Link: https://www.mas.gov.sg/publications/staff-papers/2009/mas-staff-paper-no-50-jun-2009
   - OA PDF: **OA** (MAS site). Relevance **3/5** (companion to #3).
   - Findings: complete first-stage pass-through; basis for MAS's reliance on the exchange rate channel.
   - Why it matters: same ERPT mechanism, MAS-internal estimates.

8. **Singapore's Exchange Rate Policy** (MAS, Feb 2001 monograph) — Monetary Authority of Singapore.
   - Link (mirror): https://leeds-faculty.colorado.edu/palmerm/Singapore's%20Managed%20Float.pdf
   - OA PDF: **OA**. Relevance **4/5** (primary-source description of the regime).
   - Findings: official statement of the BBC framework, rationale (gross trade > 300% of GDP), and why NEER
     (not interest rate) is the intermediate target.
   - Why it matters: ground-truth for how to model the FX leg; defines the policy object Gravity reads.

9. **Carry funding and safe-haven currencies: A threshold regression approach** — Botman, de Carvalho
   Filho, Lam (2015), *Journal of International Money and Finance*, vol. 59, pp. 185–202.
   - Link: https://ideas.repec.org/a/eee/jimfin/v59y2015icp185-202.html (ScienceDirect):
     https://www.sciencedirect.com/science/article/abs/pii/S0261560615001515
   - OA PDF: **PAYWALLED (ScienceDirect)**; IMF WP/13/228 precursor is **OA**:
     https://www.imf.org/external/pubs/ft/wp/2013/wp13228.pdf
   - Relevance **3/5** (SGD appears as a *vulnerable*, non-safe-haven currency).
   - Findings: in high-stress regimes SGD/KRW/IDR depreciate (vulnerable), unlike JPY/USD/CHF; safe-haven
     status is threshold/regime-dependent.
   - Why it matters: tells Gravity the **sign of SGD's stress beta** — SGD is a risk-on currency, so flow
     reversals hit it; do not treat it as a hedge.

10. **Capital Inflows, Exchange Rate Flexibility, and Credit Booms** (and related ADB/BIS regional work
    covering Singapore) — see **BIS Papers No. 73** "An exchange-rate-centred monetary policy system:
    Singapore's experience".
    - Link: https://www.bis.org/publ/bppdf/bispap73w.pdf
    - OA PDF: **OA**. Relevance **4/5**.
    - Findings: documents the 2010–11 inflow surge (gross inflows peaking ~131% of GDP), MAS's pre-emptive
      April-2010 band re-centring, and low sterilisation cost.
    - Why it matters: a worked example of **inflow → MAS band re-centring** — the exact event Gravity should
      trade around for SGP.

11. **Determinants of Asia-Pacific government bond yields** — BIS Papers No. 102 (chapter), incl. Singapore.
    - Link: https://www.bis.org/publ/bppdf/bispap102_c_rh.pdf
    - OA PDF: **OA**. Relevance **3/5**.
    - Findings: regional govt-bond yields driven by US rates, global risk, and local factors; SGS sensitivity
      to UST is present but partial.
    - Why it matters: parameterises the **SGS rate leg** and its UST spillover for the bond instrument.

12. **Varying interest-rate sensitivity of different property sectors: cross-country evidence from REITs**
    (2021) — includes Singapore S-REITs.
    - Link: https://www.researchgate.net/publication/350174334
    - OA PDF: **PAYWALLED** (RG request). Relevance **3/5**.
    - Findings: REIT–interest-rate link is **negligible in Singapore** (and Thailand) vs strong in US/AU;
      sensitivity is sector-dependent.
    - Why it matters: warns Gravity that the S-REIT sleeve will **not** respond to rate shocks the way a
      naive duration model predicts — country-specific REIT calibration needed.

13. **Interconnected dynamics of REITs and other financial instruments in ASEAN: a comprehensive analysis**
    (2025) — *Cogent Economics & Finance* (Taylor & Francis), covers Singapore.
    - Link: https://www.tandfonline.com/doi/full/10.1080/23322039.2025.2468388
    - OA PDF: **OA** (Cogent is open access). Relevance **3/5**.
    - Findings: volatility spills **from stock and currency markets into S-REITs** in Singapore/Malaysia/
      Thailand — i.e. FX shocks propagate into the REIT sleeve.
    - Why it matters: confirms an SGD-FX → S-REIT transmission channel Gravity can exploit for the
      equity/real-asset leg.

14. **Development of the government bond market and public debt management in Singapore** — BIS Papers No. 67.
    - Link: https://www.bis.org/publ/bppdf/bispap67w.pdf
    - OA PDF: **OA**. Relevance **3/5**.
    - Findings: SGS issued for **market development**, not deficit financing; describes holder base and
      liquidity-building rationale.
    - Why it matters: explains why SGS **supply is policy-driven** (not deficit-driven) — a key structural
      difference Gravity must encode vs EM sovereigns.

15. **Characteristics of the Singapore Bond Market** — ADB AsianBondsOnline / ABMF country bond-market guide.
    - Link: https://asianbondsonline.adb.org/documents/abmg/abmf_sin_bmg2016-chp3.pdf
    - OA PDF: **OA**. Relevance **3/5**.
    - Findings: detailed market-structure reference — settlement, foreign access, tax, investor base for SGS
      and SGD corporates.
    - Why it matters: the practitioner reference for **how a foreign investor actually accesses SGS** (the
      microstructure plumbing of the bond leg).

---

## 5. ScienceDirect / paywalled queue

Papers to pull via institutional/ScienceDirect access (full text not openly available):

1. **Herding in the Singapore Stock Exchange** — *J. of Economics and Business* 109 (2020).
   ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/S0148619519300712
2. **The impact of foreign trades on emerging-market liquidity** — *Pacific-Basin Finance Journal* 40 (2016).
   RePEc abstract: https://ideas.repec.org/a/eee/pacfin/v40y2016ipap1-16.html
3. **Carry funding and safe-haven currencies: a threshold regression approach** — *JIMF* 59 (2015).
   ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/S0261560615001515
   *(OA fallback: IMF WP/13/228 — https://www.imf.org/external/pubs/ft/wp/2013/wp13228.pdf )*
4. **Varying interest-rate sensitivity of different property sectors: cross-country REIT evidence** (2021).
   ResearchGate: https://www.researchgate.net/publication/350174334
5. **Singapore's Exchange Rate Policy: Some Implementation Issues** — *Singapore Economic Review*, World
   Scientific: https://www.worldscientific.com/doi/10.1142/S0217590807002701
   *(OA fallback: SMU InK — https://ink.library.smu.edu.sg/soe_research/229/ )*

> Data-access TODO (not papers): pull the **SGS foreign-holding share** time series from MAS *Bonds & Bills
> Statistics* / MAS Annual Report, and the **SGX institutional-vs-retail weekly net-buy** history — neither
> is a single clean downloadable foreign/non-resident series, so build it from the MAS stats portal + SGX
> data-reports endpoints listed in §2.
