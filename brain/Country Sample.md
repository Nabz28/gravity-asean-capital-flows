# Country Sample

The **30-country sample universe** for Gravity — selected for capital-flow investability, data availability (published foreign flows / liquid FX-bond-equity), and a rich cross-section + connectedness network. **Indonesia is home.** ASEAN-6 is the deployment focus; the full 30 give the cross-sectional model statistical power and the spillover network its nodes.

## The 30 (grouped)

**ASEAN-6 — home + focus**
1. Indonesia 🏠 (IDN) · 2. Malaysia (MYS) · 3. Thailand (THA) · 4. Philippines (PHL) · 5. Vietnam (VNM) · 6. Singapore (SGP, hub)

**Asia ex-ASEAN**
7. China (CHN) · 8. India (IND) · 9. South Korea (KOR) · 10. Taiwan (TWN) · 11. Hong Kong (HKG, hub) · 12. Japan (JPN, DM/funding)

**Latin America**
13. Brazil (BRA) · 14. Mexico (MEX) · 15. Chile (CHL) · 16. Colombia (COL) · 17. Peru (PER)

**EMEA — emerging**
18. South Africa (ZAF) · 19. Turkey (TUR) · 20. Poland (POL) · 21. Hungary (HUN) · 22. Czechia (CZE) · 23. Saudi Arabia (SAU)

**Gulf / MENA**
24. United Arab Emirates (ARE) · 25. Qatar (QAT) · 26. Egypt (EGY)

**DM anchors — the global PUSH source / benchmark**
27. United States (USA, the push) · 28. Euro Area (EUR) · 29. United Kingdom (GBR) · 30. Australia (AUS, commodity-EM-beta)

## Selection notes
- **Dropped from the v1 config-30:** Russia (sanctioned, data discontinued post-2022), Argentina (multiple FX regimes / data breaks), and the individual Italy/France/Germany lines (consolidated into **Euro Area**).
- **Added:** Hungary, Czechia (CEE EM-flow set), UAE, Qatar (Gulf index-inclusion stories), Egypt (frontier), Peru (Andean EM) — all richer flow-target markets than what they replace.
- **Class tags:** ASEAN-home (IDN), ASEAN-focus (MYS/THA/PHL/VNM/SGP), EM-target (most), DM-anchor (USA/EUR/GBR/AUS/JPN — modelled as push-source, lighter treatment).
- **Data-reuse caveat:** v1 CEIC/TradingView data exists for ~26 of these; HUN/CZE/ARE/QAT/EGY/PER need fresh pulls when we get to modelling (not needed for the journal harvest).

## Use
Each country gets a **clean, self-contained dossier** (one file, no cross-country mixing) from the per-country journal harvest → `gravity/research/countries/`. See [[Research Foundation]].

---
Related: [[Gravity Index]] · [[Research Foundation]] · [[ASEAN Flow Masterplan]]
