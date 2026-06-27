# Gravity Thesis

**Gravity** detects cross-border capital flow into countries and trades the price it pushes.

The metaphor: capital is *attracted* to economies whose macro state implies higher risk-adjusted return + lower risk. We don't pre-assume which parameters matter — we measure flows and let the data decide.

## The frame
- **Y (what we trade):** asset-class moves that reveal/are-pushed-by flow — FX, sovereign-bond yields, equity. From TradingView + measured flow data.
- **X (drivers):** wide leading/coincident macro panel + global push factors. From CEIC + central banks.

## The pivot that makes it work
Forecasting future flow from macro is **impossible** (see [[Feasibility Verdict]]). So the dependent variable flips:
> ❌ predict next month's flow → ✅ **detect flow now, trade its persistent price consequence**

Flows have gradual, persistent price impact and herding (Evans-Lyons; Gabaix-Koijen ~5×; Richards 2005). We're not smarter on macro — we're faster on flow and we trade the consequence. See [[Alpha Engine]].

## Scope
- **Sample:** 30 countries ([[Country Sample]]), Indonesia = home.
- **Focus / deployment:** ASEAN-6 (IDN, MYS, THA, PHL, VNM, SGP).
- **Instruments:** FX, Equity, Bonds — modelled separately ("see the flow on each").

---
Related: [[Gravity Index]] · [[Feasibility Verdict]] · [[Alpha Engine]] · [[ASEAN Flow Masterplan]]
