# United States (USA) — Gravity Country Dossier

> **Role in the Gravity system:** The United States is the **developed-market anchor and the global PUSH source**, not a destination we trade for inflow-driven appreciation. The dollar is the world funding/reserve currency, the 10y Treasury is the global risk-free benchmark, and US monetary policy + the VIX *are* the global financial cycle that drives flows into every other country in this book. This file therefore documents (a) the world's deepest open capital market as seen by a foreign investor, (b) the canonical foreign-flow data sources (TIC), and (c) the US-specific empirical literature on how foreign demand prices US Treasuries, the dollar, and equities. Lighter treatment than EM destinations, but the US is the *X-side regressor* for the entire engine: when US rates rise / VIX spikes / DXY rallies, capital leaves the rest of the book.

---

## 1. Market structure (foreigner view)

**FX convertibility & regime.** Fully convertible, free-floating USD. No capital controls, no onshore/offshore split, no NDF market (the dollar *is* the deliverable global currency; NDFs exist for *other* currencies vs USD, not for USD itself). The USD is the world's dominant reserve currency (~58–59% of allocated FX reserves), invoicing currency, and the denominator of the global financial cycle. This is the one market in the book where "foreign access" is essentially unconstrained — frictions are the *funding* side (cross-currency basis, CIP deviations), not entry permission.

**Equity market.** No foreign-ownership limits in general (sector exceptions: airlines, broadcasting, defense, via CFIUS national-security review, not portfolio caps). The deepest equity market on earth: NYSE + Nasdaq total US market cap ≈ **USD 55–60 trillion** (well over 40% of world equity cap). Main indices: **S&P 500** (large-cap benchmark), **Nasdaq-100** (tech), **Dow Jones Industrial Average**, **Russell 2000** (small-cap). Foreign investors access directly via global custodians; no QFII-style quota. There is no single-country "US iShares" ETF for foreigners to proxy — instead the *world* uses **SPY / IVV / VOO (S&P 500)** and **QQQ (Nasdaq-100)** as the de facto US-exposure instruments. From the Gravity perspective the US ETF tickers are the *benchmark legs*, not a flow proxy.

**Government-bond market & foreign access.** US Treasuries: ~USD 28–29 trillion marketable debt, the single largest and most liquid sovereign market. Fully open to foreign official and private buyers; no registration friction. **Index membership is the inverse of EM:** Treasuries are *the* benchmark — they anchor the **Bloomberg Global Aggregate** and **FTSE WGBI** (largest weight), and US yields are the discount rate behind JPM EMBI/GBI-EM spreads. **Foreign holding share of Treasuries ≈ 30% of marketable debt** (roughly USD 8–9tn), split between **foreign official** (central banks / reserve managers — Japan and China the two largest holders) and **foreign private**. This foreign-official share is the key Gravity variable: it is "sticky reserve-recycling" demand whose ebb/flow moves the long end (the Warnock & Warnock / Bernanke "savings glut" / "conundrum" channel).

**Why it matters for the algo.** The US is the funding currency and the benchmark yield. We do not expect to capture a "foreigners-buy-→-USD-appreciates" microstructure trade the way we do in an EM. Instead the US block enters our X-matrix: Fed policy rate, 2s/10s, real 10y (TIPS), DXY, VIX, MOVE index, and the cross-currency basis. A *negative* US convenience-yield / supply shock (ballooning debt issuance) is itself a push event for the rest of the book.

---

## 2. Foreign-flow data sources

The US has the gold-standard portfolio-flow dataset in the world — **Treasury International Capital (TIC)**, the template every EM debt office imitates.

- **Treasury International Capital (TIC) System** — U.S. Department of the Treasury. The canonical source. Monthly + annual.
  - Home: https://home.treasury.gov/data/treasury-international-capital-tic-system
  - **Major Foreign Holders of Treasury Securities (MFH)** — monthly, country-by-country Treasury holdings (Japan, China, UK, etc.). This is the headline series for tracking foreign-official Treasury demand.
  - **TIC monthly long-term securities transactions** (S-form): net foreign purchases of US Treasuries, agencies, corporate bonds, and equities, by counterparty country. This is the closest US analogue to an EM exchange's "foreign net-buy" series — but custodial, so subject to financial-center attribution bias (Belgium/Cayman/UK distortions).
  - **TIC Form SLT** (Aggregate Holdings of Long-Term Securities) and the **annual benchmark survey** (foreign holdings of US securities) reconcile custodial monthly data to true holdings.
- **U.S. Bureau of Economic Analysis (BEA)** — quarterly Balance of Payments / International Investment Position (IIP). Portfolio investment liabilities (inflows) and the US net IIP. https://www.bea.gov
- **Federal Reserve Financial Accounts (Z.1, "Flow of Funds")** — "Rest of the World" sector (table L.133 / F.133) holdings of US Treasuries, agencies, corporate bonds, equities. https://www.federalreserve.gov/releases/z1/
- **Federal Reserve H.4.1 / custody holdings** — foreign official Treasury & agency securities held in custody at the NY Fed (a high-frequency, weekly proxy for reserve-manager Treasury flows). https://www.federalreserve.gov/releases/h41/
- **EPFR Global** (commercial) — fund-level US equity/bond flows at weekly/daily frequency; widely used to nowcast TIC.
- **Adjusted/benchmark-consistent foreign holdings estimates:** Dallas Fed working paper (Bertaut–Judson style) reconciles TIC S-form + SLT + survey into monthly foreign official vs private Treasury holdings — useful for cleaning the custodial bias. https://www.dallasfed.org/~/media/documents/research/international/wpapers/2024/0430.pdf

**Single-country ETF note:** there is no foreign-investor "US iShares MSCI" proxy of the kind used for EMs; the US-exposure instruments are **SPY/IVV/VOO** (S&P 500), **QQQ** (Nasdaq-100), and for Treasuries **TLT/IEF/SHY (iShares 20+/7–10/1–3yr)** and **GOVT**. Treat these as the benchmark legs, not a flow signal.

---

## 3. Country-specific drivers

What empirically moves US foreign flows, the dollar, and Treasury yields — and how the US in turn pushes the rest of the book:

1. **Safe-asset / reserve demand ("global savings glut").** Foreign official reserve accumulation (esp. Asia + oil exporters) recycles into Treasuries, compressing the long-end term premium. Warnock & Warnock: foreign official flows had pushed the 10y ~90bp *below* where it would otherwise be (the Greenspan "conundrum"). When this demand reverses (China/Japan selling), the long end backs up.
2. **Convenience yield on the dollar & Treasuries.** Foreigners pay a premium (accept a lower yield) to hold safe, liquid USD assets. Du–Im–Schreger show this "US Treasury premium" was ~21bp pre-GFC; post-GFC it shrank/turned negative as US debt supply ballooned (1pp higher debt/GDP → ~0.4–0.9bp lower Treasury convenience). The *dollar's* convenience persists even as the *Treasury's* fades — a structural Gravity signal.
3. **Fed monetary policy & the global financial cycle.** Fed funds, QE/QT, and forward guidance set the global discount rate. Tightening + USD strength + VIX spikes = capital *out* of the rest of the book (Rey's global financial cycle). The US is the source variable.
4. **Risk-off "exorbitant duty" flight-to-quality.** In global stress, capital floods *into* Treasuries and USD even when the shock originates in the US (2008, COVID-March-2020 dash-for-cash). The dollar appreciates and Treasury yields fall — the US is the world's hedge. (Gourinchas–Rey–Govillot.)
5. **Treasury supply / fiscal path.** Net issuance and debt/GDP trajectory move the term premium and erode the Treasury convenience yield independent of the Fed (Kansas City Fed: foreign Treasury sales + rising supply raise yields).
6. **Cross-currency basis / CIP deviations.** Post-GFC, the cost for foreign investors to hedge USD assets (the basis) shapes *net-of-hedging* demand; a wide negative basis = expensive dollars = a funding-stress push signal for EM.
7. **Currency composition / international-currency bias.** Maggiori–Neiman–Schreger: global portfolios shifted sharply toward USD bonds after 2008, cementing the dollar's role — even small US firms borrow from abroad in dollars.

---

## 4. Key papers

1. **International Capital Flows and U.S. Interest Rates** — Francis E. Warnock & Veronica Cacdac Warnock — 2009, *Journal of International Money and Finance* 28(6) (NBER WP 12560, 2006).
   - Link: https://www.nber.org/papers/w12560 · OA PDF: https://www.nber.org/system/files/working_papers/w12560/w12560.pdf · Journal: PAYWALLED (ScienceDirect) https://www.sciencedirect.com/science/article/abs/pii/S0261560609000461
   - Relevance: 5/5
   - Findings: (a) Foreign official + private inflows into US Treasuries/agencies are economically large and statistically significant for long yields. (b) Absent foreign official flows, the 10y would have been ~90bp higher. (c) Resolves much of the Greenspan "conundrum."
   - Why it matters: This is *the* canonical estimate of how foreign-flow demand prices the US long end — the price-impact elasticity we port (with sign flipped) onto EM destinations.

2. **The U.S. Treasury Premium** — Wenxin Du, Joanne Im & Jesse Schreger — 2018, *Journal of International Economics* 112 (NBER WP 23759, 2017).
   - Link: https://www.nber.org/papers/w23759 · OA PDF: https://www.nber.org/system/files/working_papers/w23759/w23759.pdf · Journal: PAYWALLED (ScienceDirect) https://www.sciencedirect.com/science/article/pii/S0022199618300011
   - Relevance: 5/5
   - Findings: (a) FX-swap-implied measure of the convenience yield on Treasuries vs other near-default-free sovereigns: ~21bp (5y) pre-GFC, up to 90bp in crisis, ~-8bp post-GFC. (b) In G10, it's a convenience yield + CIP-deviation phenomenon, not credit risk. (c) Treasury convenience falls as US debt supply rises.
   - Why it matters: Gives a tradeable, high-frequency measure of dollar/Treasury safe-asset demand — a direct Gravity X-variable for global risk appetite and a leading indicator of EM pressure.

3. **U.S. External Adjustment and the Exorbitant Privilege** (and "Exorbitant Privilege and Exorbitant Duty") — Pierre-Olivier Gourinchas & Hélène Rey (with Nicolas Govillot, 2017) — 2007 NBER volume / 2017 WP.
   - Link: https://www.nber.org/chapters/c0121 · OA PDF: https://www.nber.org/system/files/chapters/c0121.pdf · Duty paper OA PDF: http://helenerey.eu/content/_documents/duty_23_10_2017.pdf
   - Relevance: 5/5
   - Findings: (a) US earns ~2.4–2.6%/yr excess return on external assets vs liabilities ("exorbitant privilege"). (b) Asymmetric balance sheet: US is short safe/liquid liabilities, long risky/illiquid assets — a global insurer. (c) In crises the US pays out ("exorbitant duty"): USD + Treasuries rally on risk-off.
   - Why it matters: Explains the flight-to-quality sign on USD/Treasuries in global stress — the mechanical "risk-off → money leaves EM, into US" leg our cross-border engine must encode.

4. **International Currencies and Capital Allocation** — Matteo Maggiori, Brent Neiman & Jesse Schreger — 2020, *Journal of Political Economy* 128(6) (NBER WP 24673, 2018).
   - Link: https://www.nber.org/papers/w24673 · OA PDF: https://www.nber.org/system/files/working_papers/w24673/w24673.pdf · Journal: PAYWALLED https://www.journals.uchicago.edu/doi/abs/10.1086/705688
   - Relevance: 4/5
   - Findings: (a) Security-level data: investors are heavily home-currency-biased — except the US. (b) Foreigners hold large shares of USD bonds; even small US firms borrow abroad in dollars. (c) Post-2008 global portfolios shifted sharply euro→dollar.
   - Why it matters: Documents the structural USD demand bias — why dollar assets attract inflows others can't, and why USD strength is the dominant global push factor.

5. **Foreign Holdings of U.S. Treasuries and U.S. Treasury Yields** — Daniel O. Beltran, Maxwell Kretchmer, Jaime Marquez & Charles P. Thomas — 2013, *Journal of International Money and Finance* 32 (Fed IFDP 1041, 2012).
   - Link: https://www.federalreserve.gov/pubs/ifdp/2012/1041/ifdp1041.htm · OA PDF: https://www.federalreserve.gov/pubs/ifdp/2012/1041/ifdp1041.pdf · Journal: PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Findings: (a) An increase in foreign holdings of Treasuries lowers the 5y yield; a US$100bn foreign inflow lowers the term premium by ~20bp. (b) Foreign *official* flows have a larger impact than foreign private. (c) Confirms Warnock & Warnock with disaggregated TIC data.
   - Why it matters: The cleanest published price-impact-of-foreign-flow elasticity using the exact TIC data we'd use; quantifies the bp-per-$bn coefficient.

6. **Dollar Reserves and U.S. Yields: Identifying the Price Impact of Official Flows** — Rashad Ahmed & Alessandro Rebucci — 2022/2024 (NBER WP 30476).
   - Link: https://www.nber.org/papers/w30476 · OA PDF: https://www.nber.org/system/files/working_papers/w30476/w30476.pdf
   - Relevance: 5/5
   - Findings: (a) Identifies the causal price impact of foreign *official* (reserve) flows on US yields using high-frequency/IV methods. (b) Official sales push yields up materially; effects concentrated at the long end. (c) Reserve-manager behaviour is a first-order Treasury-yield driver.
   - Why it matters: Modern causal identification of the reserve-recycling channel — the supply/demand mechanism behind the global term premium our model conditions on.

7. **The Global Financial Cycle** — Silvia Miranda-Agrippino & Hélène Rey — 2022, *Handbook of International Economics* Vol. 6 (NBER WP 29327, 2021).
   - Link: https://www.nber.org/papers/w29327 · OA PDF: https://www.nber.org/system/files/working_papers/w29327/w29327.pdf · Author copy: http://www.helenerey.eu/Content/_Documents/MirandaAgrippino_Rey_Handbook.pdf · Journal: PAYWALLED (ScienceDirect) https://www.sciencedirect.com/science/article/abs/pii/S1573440422000089
   - Relevance: 4/5 (US-as-source angle)
   - Findings: (a) One global factor (≈ VIX-correlated) explains ~¼ of risky-asset price variation worldwide. (b) US Fed policy is the dominant driver of the global financial cycle. (c) Capital flows are negatively correlated with the VIX, more so conditioning on US rates/growth.
   - Why it matters: Establishes the US (Fed + VIX) as *the* push factor — the global state variable that, when it tightens, drains the rest of the Gravity book.

8. **The Contribution of Foreign Holdings of U.S. Treasury Securities** / benchmark-consistent foreign holdings — Carol Bertaut & Ruth Judson (style) — Dallas Fed WP, 2024.
   - Link / OA PDF: https://www.dallasfed.org/~/media/documents/research/international/wpapers/2024/0430.pdf
   - Relevance: 4/5
   - Findings: (a) Reconciles raw TIC custodial data into benchmark-consistent monthly foreign official vs private Treasury holdings. (b) Corrects financial-center attribution bias (Belgium/Cayman/UK). (c) Provides a cleaner monthly foreign-holdings series.
   - Why it matters: Methodology for cleaning the custodial-bias problem in TIC before using it as a flow regressor — directly relevant to our data-quality layer.

**Honest link caveats:** NBER, Fed IFDP, Dallas Fed, and author-hosted (helenerey.eu, Columbia GSB) PDFs are confirmed open-access landing pages and are the safest direct downloads. Journal-of-record versions (JIMF, JIE, JPE) are paywalled on ScienceDirect / journals.uchicago.edu — use the NBER/Fed working-paper PDFs as the OA substitute. Exact page numbers/issue numbers are from memory and should be spot-checked against the landing page before citation.

---

## 5. ScienceDirect / paywalled queue

These have an open-access working-paper substitute (use the WP); the journal version is paywalled:

- Warnock & Warnock (2009), *J. Int. Money & Finance* 28(6) — https://www.sciencedirect.com/science/article/abs/pii/S0261560609000461 → use NBER WP 12560 PDF.
- Du, Im & Schreger (2018), *J. Int. Economics* 112 — https://www.sciencedirect.com/science/article/pii/S0022199618300011 → use NBER WP 23759 PDF.
- Beltran, Kretchmer, Marquez & Thomas (2013), *J. Int. Money & Finance* 32 — journal PAYWALLED → use Fed IFDP 1041 PDF.
- Maggiori, Neiman & Schreger (2020), *J. Political Economy* 128(6) — https://www.journals.uchicago.edu/doi/abs/10.1086/705688 → use NBER WP 24673 PDF.
- Miranda-Agrippino & Rey (2022), *Handbook of Int. Economics* Vol. 6 — https://www.sciencedirect.com/science/article/abs/pii/S1573440422000089 → use NBER WP 29327 / author PDF.
- Gourinchas, Rey & Govillot (2017), "Exorbitant Privilege and Exorbitant Duty" — working paper only (no paywalled journal version); use helenerey.eu PDF.
