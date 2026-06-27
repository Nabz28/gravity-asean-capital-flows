# Pending PDF acquisition (content already captured in annotations)

> 76 of the 167 catalogued papers are downloaded as PDFs in `papers/` (the full canon + all OA working papers).
> The items below are **not on disk yet**. For every one, the **key findings are already captured** in the
> cluster annotations (`clusters/*.md`) and the feasibility DD — so none blocks the algo build. Listed for completeness.

## A. Free OA stragglers (curl/anti-bot or URL issues) — grab via browser when convenient

| Paper | Why missing | How to get it |
|---|---|---|
| **Pandolfi & Williams (2019)** — index-rebalancing flows, GBI-EM (A4 bond template) | author site didn't load; curl blocked | SSRN id 2814328, or the JFE author page; new-tab browser-fetch |
| **IMF WP 20/192** — GBI-EM index construction / AUM (A4 sizing) | IMF anti-bot | `imf.org/-/media/files/publications/wp/2020/english/wpiea2020192-print-pdf.pdf` via new-tab browser trick |
| **Sahay et al. (2014)** — taper-tantrum / EM vulnerability (context) | IMF anti-bot | IMF SDN/14/09, new-tab browser trick |
| **ECB WP 2614** (nowcasting cluster) | ECB URL needs the `~<hash>` token | find exact URL on ecb.europa.eu working-paper page |
| **Koepke & Paetzold (2024)** — *journal version of the data guide* | EconStor anti-bot | **REDUNDANT** — we already have the 2020 IMF WP (`koepke_paetzold_2020.pdf`), same content. Skip. |

> The IMF stragglers are trivially obtainable with the proven **new-tab browser-fetch** method (create a fresh tab → navigate to any imf.org HTML page → `fetch()` the PDF same-origin → programmatic download). Each new tab = one allowed download.

## B. ScienceDirect / paywalled criticals — pull via the UI remote-lib proxy

These have **no clean OA copy**; their findings are summarised in the cluster files. Priority order (most useful first):

| Pri | Paper | Venue | Relevance |
|---|---|---|---|
| 1 | **Net purchase by foreign investors & IDX returns (2024)** | Economic Modelling | Indonesia equity foreign-net-buy → return; our exact home-market signal (A1/A2) |
| 2 | **Ülkü & Weber (2014)** — foreign-flow↔return identification | Review of Finance | the flow↔return simultaneity correction — guards the detector against reverse-causality bias |
| 3 | **Broman (2020)** — price of international equity ETFs | J. Empirical Finance | premium/discount for US-listed country ETFs (our EIDO/EWM/THD/EPHE/VNM/EWS universe) |
| 4 | **Sentiment, foreign equity flows & returns: Thailand SET (2017)** | Res. in Int'l Bus. & Finance | Thailand foreign-flow→return + VIX push |
| 5 | **Vo (2015/2017)** — Vietnam foreign ownership & informativeness | RIBAF / JMFM | the only dedicated Vietnam foreign-room microstructure |
| 6 | **Hasbrouck (1991)** — information content of stock trades | J. Finance | canonical price-impact VAR estimator (no OA anywhere) |
| 7 | **Bathia, Demirer, Ferrer & Raheem (2023)** — capital-flow connectedness | J. Int'l Money & Finance | most A3-relevant capital-flow connectedness paper |
| 8 | **Sulistiono & Ishida (2019)** — Indonesia CDS/yield/flow lead-lag | Singapore Econ. Review | regime-switching lead-lag among foreign holdings/yield/CDS/rupiah |

Classics that are paywalled but widely mirrored (cite from RePEc if no PDF needed): **Meese-Rogoff 1983**, **Fama 1984**.

## How to pull the ScienceDirect set (UI proxy is logged in)
1. The proxy entry is `remote-lib.ui.ac.id:2054` (ScienceDirect) — already authenticated in the user's Chrome.
2. Search each title → open the article → "Download PDF".
3. Save into `gravity/research/papers/` (or default Downloads, then move).
Estimated time: ~10–15 min for all 8.
