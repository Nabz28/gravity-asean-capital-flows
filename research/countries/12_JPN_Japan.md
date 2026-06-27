# Japan (JPN) — Gravity Country Dossier

> Role in Gravity: **developed-market anchor / global PUSH source**, not a typical inward-flow EM. Japan matters to the algo mainly as (a) the world's premier **funding currency** (yen carry), (b) a **safe-haven currency** that appreciates in risk-off, and (c) a deep, fully-open market whose *foreign equity net-buy series is one of the cleanest, longest, highest-frequency foreign-flow tapes on earth* — useful as a global risk-appetite/flow factor that drives flows into EM peers. Treat JGB foreign-flow as secondary. Lighter treatment per brief, but the microstructure here is unusually well-measured.

---

## 1. Market structure (foreigner view)

**FX — JPY.** Fully convertible, freely floating, no capital controls, no onshore/offshore split, **no NDF market** (JPY is deliverable everywhere; offshore = onshore). USD/JPY is the world's 2nd–3rd most-traded FX pair. The yen is a **funding currency** (structurally low/negative policy rate for ~25 yrs; BOJ policy rate only lifted off ZIRP/NIRP in 2024, ~0.5–0.75% by 2026 vs Fed ~3.5–3.75%) and simultaneously a **safe-haven currency** (it appreciates during global risk-off). MOF/BOJ intervene occasionally and unilaterally (notably yen-*buying* intervention in 1997–98 and again Sep–Oct 2022 and 2024 to defend a weak yen) — intervention is a first-order regime fact for any JPY signal. Deep, liquid forward/swap market; **cross-currency basis (JPY basis)** is itself a global funding-stress gauge.

**Equity.** Main exchange = **Japan Exchange Group (JPX) / Tokyo Stock Exchange**, segmented (2022 reform) into **Prime / Standard / Growth**. Total market cap ≈ **USD 6+ trillion** (3rd-largest equity market globally; TOPIX constituents ≈ ¥400–450tn). Two headline indices: **TOPIX** (free-float cap-weighted, broad) and **Nikkei 225** (price-weighted, 225 names). **No foreign-ownership limits** for portfolio investors (a few strategic-sector screening rules under FEFTA exist but don't bind portfolio flows). Foreigners own roughly **30–32% of the free-float market cap** and — critically for us — account for **~60–70% of trading value** on the TSE. That outsized turnover share is why the weekly foreign net-buy print *is* the market's marginal-flow indicator.

**Government bonds (JGB).** Market is enormous (>¥1,000tn outstanding) but **domestically owned**: the **Bank of Japan holds ~45–53%**, domestic banks/lifers/pensions/GPIF most of the rest, and **foreign investors hold only ~7% of long-term JGBs / ~12–14% of the *total* incl. T-bills** (foreigners are concentrated in short-dated **T-bills**, often as the cash leg of FX-hedged/basis trades, not as a yield play). JGBs are in **FTSE WGBI** (large weight, developed index — *not* GBI-EM, not WGBI-EM; Japan is a DM benchmark country). Foreign JGB flow is therefore mostly a *funding/hedging* signal, not a yield-chasing portfolio signal — interpret accordingly.

> ⚠️ Data caution: some aggregators report "foreigners hold ~42% of JGBs" — that conflates the **BOJ + foreign** or mislabels the holder table. The correct foreign share of *long-term* JGBs is **single-digit (~7%)**; total incl. T-bills is low-teens. Use the MOF holder-breakdown PDFs (below) as ground truth.

---

## 2. Foreign-flow data sources

| Series | Publisher | Frequency | Where |
|---|---|---|---|
| **Trading by Type of Investors** (foreign net buy/sell of cash equities — *the* foreign-flow tape) | **JPX / TSE** | **Weekly** (released 4th business day) + monthly | https://www.jpx.co.jp/english/markets/statistics-equities/investor-type/index.html |
| Trading by type of investors — **derivatives** (TOPIX/Nikkei futures foreign positioning) | JPX | Weekly | https://www.jpx.co.jp/english/markets/statistics-derivatives/sector/index.html |
| **International Transactions in Securities** (cross-border portfolio in/out, by instrument & region — equities AND bonds, both directions) | **MOF Japan** | **Weekly + monthly** | https://www.mof.go.jp/english/policy/international_policy/reference/itn_transactions_in_securities/ |
| **JGB holder breakdown** (incl. foreign share) | **MOF JGB Division** | Quarterly | https://www.mof.go.jp/english/policy/jgbs/reference/Others/holdings01.pdf |
| **JGB holdings by foreign investors** (region split) | MOF | Quarterly | https://www.mof.go.jp/english/policy/jgbs/reference/Others/holdings02.pdf |
| **Flow of Funds Accounts** (sectoral holdings incl. rest-of-world) | **Bank of Japan** | Quarterly | https://www.boj.or.jp/en/statistics/sj/index.htm |
| **FX intervention history** (official daily ¥ amounts, 1991→) | **MOF** | As-occurs / monthly | https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.htm |
| **Shareownership Survey** (foreign % of holdings, annual) | JPX/TSE | Annual | https://www.jpx.co.jp/english/markets/statistics-equities/examination/01.html |
| Convenient redistributor of the weekly foreign equity flow | Toyo Keizai / TradingEconomics / CEIC / MacroMicro | Weekly | (mirror of JPX/MOF data) |

**US-listed single-country ETF:** **EWJ** — iShares MSCI Japan ETF (NYSE Arca), the oldest and largest Japan single-country fund, AUM ≈ **USD 20bn+** (2026). Companions: **DXJ** (WisdomTree Japan Hedged Equity, USD-hedged — useful because its flows isolate *yen view* vs *equity view*), **BBJP** (JPMorgan BetaBuilders Japan), **HEWJ** (iShares hedged). EWJ/DXJ creation-redemption and the EWJ–TOPIX premium are a clean *foreign-demand* proxy at daily frequency.

---

## 3. Country-specific drivers

What empirically moves Japanese flows / FX / yields / equities (Japan's own idiosyncrasies, not generic push-pull):

- **The rate differential (Fed/ECB minus BOJ) is the master variable for USD/JPY and yen carry.** A widening differential → yen depreciation + outward carry flow; a narrowing/inverting differential (e.g., BOJ hiking off NIRP, or Fed cutting) → **carry unwind**, sharp yen appreciation, and synchronized risk-off across EM peers. This is the single most important Japan→Gravity linkage.
- **Risk-off / VIX spikes → yen appreciates (safe haven).** Counterintuitively this often happens *without* net capital inflow — it is driven by **derivatives/forward hedging and short-yen-position covering** (see Botman et al.). The yen is thus a *risk-appetite barometer*: yen-up = global de-risking = EM-outflow regime.
- **Foreign investors are the marginal, momentum/positive-feedback equity buyers** and trade at an *information advantage*; domestic institutions (banks, insurers, pension) are **contrarian/value** rebalancers. So the weekly JPX foreign net-buy is a momentum/risk-on signal, while domestic flow is mean-reverting. Foreign flow correlates with global equity beta and the yen.
- **Outward portfolio flow from Japanese lifers/GPIF/retail** (the "Mrs. Watanabe" + institutional reach-for-yield) is a structural PUSH into foreign bonds/equities; its **FX-hedge ratio** is the swing factor — when domestic JGB yields rise (2025–26), lifers cut *unhedged* foreign bonds and repatriate, strengthening the yen and draining a global liquidity source.
- **MOF/BOJ FX intervention** is a discrete, large, regime-shifting event for USD/JPY (yen-buying ops in 2022/2024). Intervention risk caps yen depreciation and can trigger fast reversals.
- **BOJ policy surprises** (YCC tweaks 2022–23, NIRP exit Mar-2024, subsequent hikes) move JGB yields and ricochet through global bond markets and the carry complex.
- **Cross-currency basis (JPY basis) / USD funding stress** widens in crises, raising the cost of hedged JGB/foreign-bond trades and flipping foreign demand for short-dated JGBs.

---

## 4. Key papers

1. **The Curious Case of the Yen as a Safe Haven Currency: A Forensic Analysis** — Botman, de Carvalho Filho & Lam (2013), IMF Working Paper WP/13/228.
   - Link: https://www.imf.org/external/pubs/ft/wp/2013/wp13228.pdf · OA-PDF: https://www.imf.org/external/pubs/ft/wp/2013/wp13228.pdf
   - Relevance **5/5**. Findings: (a) yen and CHF are the *only* two currencies that on average appreciate vs USD during risk-off episodes; (b) the appreciation is **not** explained by capital inflows or monetary-policy expectations — it is driven by **derivatives/forward hedging and unwinding of net-short-yen positions**; (c) risk-off coincides with a build-up of net-long-yen positions. Why it matters: tells us the yen is a *price* signal of global de-risking that can move **without observable capital flow** — so for Japan we must read positioning/FX, not just the balance-of-payments tape.

2. **The changing role of foreign investors in Tokyo stock price formation** — Iwatsubo & Watkins (2021), *Pacific-Basin Finance Journal* 67, 100548.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X2100055X · SSRN OA-PDF: https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID3787804_code1158019.pdf?abstractid=3787804 · JSDA mirror: https://www.jsda.or.jp/about/kaigi/chousa/JCMF/iwatsubo_pbfj.pdf
   - Relevance **5/5**. Findings: foreign investors trade at an **information advantage** over domestics that has grown since ~2000; their trades embed **global equity + FX information**; foreign trading improves price efficiency even after controlling for global information. Why it matters: validates using the JPX weekly foreign net-buy as a *global-information / risk-appetite* signal rather than local-idiosyncratic noise.

3. **Investment patterns and performance of investor groups in Japan** — Kamesaka, Nofsinger & Kawakita (2003), *Pacific-Basin Finance Journal* 11(1), 1–22.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X02000951 · RePEc: https://ideas.repec.org/a/eee/pacfin/v11y2003i1p1-22.html · PAYWALLED (ScienceDirect)
   - Relevance **5/5**. Findings: foreign investors follow **positive-feedback (momentum)** strategies and **earn superior returns**; Japanese **institutions are contrarian**; individuals underperform. Why it matters: gives the sign/behavioral model for each investor class in the JPX type-of-investor tape — foreign = momentum/smart-money, domestic-institution = mean-reverting absorber.

4. **Interaction of investor trades and market volatility: Evidence from the Tokyo Stock Exchange** — Kamesaka & Wang (2007), *Pacific-Basin Finance Journal* 15(5).
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X07000650 · PAYWALLED (ScienceDirect)
   - Relevance **4/5**. Findings: links foreign vs domestic trade imbalances to TSE volatility; foreign buying/selling pressure interacts with realized volatility dynamics. Why it matters: helps map foreign-flow surprises → volatility regime, useful for sizing the price-impact leg of the trade.

5. **Effectiveness of official daily foreign exchange market intervention operations in Japan** — Fatum & Hutchison (2006), *Journal of International Money and Finance* 25(2), 199–219.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560605001257 · OA-PDF (author): https://people.ucsc.edu/~hutch/JIMF-D-08-00024-1.pdf · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=560704
   - Relevance **4/5**. Findings: using daily official intervention data + event-study/sign tests, sterilized BOJ intervention **systematically moves USD/JPY in the short run (<1 month)**; large (>$1bn) and US-coordinated ops have the highest success; pre-1995 frequent ops were ineffective, post-1995 infrequent ops effective. Why it matters: intervention is a tradable, discrete regime shift in USD/JPY — the algo must treat MOF intervention as a stop/reversal risk on yen positions.

6. **The lasting effect of yen-buying interventions: Two cases of Japanese FX interventions in 1997–98 and 2022** — (2025), *Journal of International Money and Finance*.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560625001809 · PAYWALLED (ScienceDirect)
   - Relevance **4/5**. Findings: yen-*buying* interventions (defending a weak yen) had **persistent** effects in 1997–98 and 2022, unlike the more transient yen-selling ops of the 2000s. Why it matters: directly relevant to the modern (2022/2024) intervention regime the algo operates in — yen-buying ops can durably cap USD/JPY.

7. **Foreign investments of Japanese life insurance companies** — (2024), *Economics Letters* 240.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0165176524002581 · RePEc: https://ideas.repec.org/a/eee/ecolet/v240y2024ics0165176524002581.html · PAYWALLED (ScienceDirect)
   - Relevance **4/5**. Findings: Japanese lifers' foreign-investment share and **currency-hedge ratio** are discretionary and return-driven — hedging helps under carry scenarios, hurts otherwise; foreign-investment share is positively related to returns. Why it matters: lifers are a structural PUSH source into global bonds; their hedge-ratio swings drive yen repatriation flows that the algo can read as a global-liquidity tap turning on/off.

8. **The Curious Case continued / Risk-off shocks and spillovers in safe havens** — (2023), *Pacific-Basin Finance Journal* 81.
   - Link: https://www.sciencedirect.com/science/article/pii/S0927538X23001737 · OA on ScienceDirect (open access)
   - Relevance **4/5**. Findings: quantifies risk-off shock transmission *into* and *across* safe havens (yen, CHF, USD, gold); spillover intensity is state-dependent. Why it matters: gives the cross-asset spillover structure for using the yen as a regime gauge that predicts EM-peer outflows.

9. **Foreign exchange intervention and monetary policy in Japan, 1991–2004** — Fatum & Hutchison (2005), *International Economics and Economic Policy*.
   - Link / OA-PDF: https://people.ucsc.edu/~hutch/IEEP2005.pdf
   - Relevance **3/5**. Findings: characterizes BOJ intervention reaction function and its (limited) interaction with monetary policy; ops cluster around yen-strength episodes. Why it matters: background reaction-function model for predicting *when* MOF/BOJ steps in on USD/JPY.

---

## 5. ScienceDirect / paywalled queue

- Kamesaka, Nofsinger & Kawakita (2003), *Pac-Basin Fin J* — https://www.sciencedirect.com/science/article/abs/pii/S0927538X02000951
- Kamesaka & Wang (2007), *Pac-Basin Fin J* — https://www.sciencedirect.com/science/article/abs/pii/S0927538X07000650
- Fatum & Hutchison (2006), *JIMF* (author OA exists, but publisher copy paywalled) — https://www.sciencedirect.com/science/article/abs/pii/S0261560605001257
- "The lasting effect of yen-buying interventions" (2025), *JIMF* — https://www.sciencedirect.com/science/article/abs/pii/S0261560625001809
- "Foreign investments of Japanese life insurance companies" (2024), *Economics Letters* — https://www.sciencedirect.com/science/article/abs/pii/S0165176524002581
- Iwatsubo & Watkins (2021), *Pac-Basin Fin J* (publisher paywalled; SSRN + JSDA OA copies exist) — https://www.sciencedirect.com/science/article/abs/pii/S0927538X2100055X
- "Secrecy of Bank of Japan's Yen intervention: intra-daily data" — https://www.sciencedirect.com/science/article/abs/pii/S0889158310000080
- "Risk-off shocks and spillovers in safe havens" (2023), *Pac-Basin Fin J* (appears OA) — https://www.sciencedirect.com/science/article/pii/S0927538X23001737
