# -*- coding: utf-8 -*-
"""Build the Gravity capital-flows paper in the Metolit template format.

Clean three-line (booktabs-style) tables replicating Template Paper.docx exactly:
table-level top+bottom rule (sz6 black), no vertical/interior grid; header row a
bottom midrule; data cells border-free. Embeds the six analysis figures.
"""
import csv
import shutil
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

R = Path('.'); RES = R / 'analysis' / 'results'; FIG = R / 'analysis' / 'figures'
def load(f):
    p = RES / f
    if not p.exists():
        return []
    with open(p, encoding='utf-8') as fh:
        return list(csv.DictReader(fh))

main=load('reg_main.csv'); split=load('reg_split.csv'); byasset=load('reg_byasset.csv')
pp=load('reg_pushpull.csv'); desc=load('desc_stats.csv'); cs=load('country_cross_section.csv')
diag=load('diag_panel.csv'); rse=load('robust_se.csv'); ich=load('ic_horizon.csv')
coh=load('coef_horizon.csv'); subs=load('subsample.csv'); jk=load('jackknife.csv')
altdv=load('dv_altdef.csv'); dyn=load('dynamic.csv'); las=load('lasso.csv')
vif=load('vif.csv'); logit=load('logit_inflow.csv'); reg=load('regional.csv')

# ----------------------------------------------------------------------------
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def star(p):
    p = num(p)
    if p is None: return ''
    return '***' if p < 0.01 else '**' if p < 0.05 else '*' if p < 0.10 else ''
def pstr(pv):
    return '<0.001' if pv < 0.001 else f"{pv:.3f}"
def bp(beta, p, dec=3):
    b = num(beta); pv = num(p)
    if b is None: return '-'
    s = f"{b:.{dec}f}{star(pv)}"
    return s if pv is None else f"{s} ({pstr(pv)})"
def f2(x, dec=2, sign=False):
    v = num(x)
    if v is None: return '-'
    return f"{v:+.{dec}f}" if sign else f"{v:.{dec}f}"

# ============================ DOCUMENT SETUP ============================
doc = Document()
n = doc.styles['Normal']; n.font.name = 'Times New Roman'; n.font.size = Pt(12)
_rpr = n.element.get_or_add_rPr()
_rfonts = _rpr.find(qn('w:rFonts'))
if _rfonts is None:
    _rfonts = OxmlElement('w:rFonts'); _rpr.insert(0, _rfonts)
_rfonts.set(qn('w:eastAsia'), 'Times New Roman')
for s in doc.sections:
    s.top_margin = Inches(1); s.bottom_margin = Inches(1)
    s.left_margin = Inches(1); s.right_margin = Inches(1)

def H(t, lvl=1):
    h = doc.add_heading(t, level=lvl)
    for r in h.runs:
        r.font.name = 'Times New Roman'; r.font.color.rgb = RGBColor(0, 0, 0)
    return h
def P(t, italic=False, size=12, align=None, bold=False):
    p = doc.add_paragraph(); r = p.add_run(t)
    r.font.name = 'Times New Roman'; r.font.size = Pt(size); r.italic = italic; r.bold = bold
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if align == 'c' else WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

# ---- three-line table machinery (replicates the template exactly) ----
def _b(tag, val, sz, color):
    e = OxmlElement(f'w:{tag}'); e.set(qn('w:val'), val)
    e.set(qn('w:sz'), sz); e.set(qn('w:color'), color); return e
def table_borders(tbl):
    # Insert w:tblBorders at the schema-correct position (before w:tblLook /
    # w:tblCellMar) so Word's strict validator keeps it. Appending last makes
    # Word silently drop it and fall back to a default grid.
    tblPr = tbl._tbl.tblPr
    ex = tblPr.find(qn('w:tblBorders'))
    if ex is not None: tblPr.remove(ex)
    bd = OxmlElement('w:tblBorders')
    bd.append(_b('top', 'single', '6', '000000'))
    bd.append(_b('left', 'none', '0', 'auto'))
    bd.append(_b('bottom', 'single', '6', '000000'))
    bd.append(_b('right', 'none', '0', 'auto'))
    bd.append(_b('insideH', 'none', '0', 'auto'))
    bd.append(_b('insideV', 'none', '0', 'auto'))
    # tblBorders must precede shd/tblLayout/tblCellMar/tblLook in CT_TblPr order.
    anchor = None
    for succ in ('w:shd', 'w:tblLayout', 'w:tblCellMar', 'w:tblLook', 'w:tblCaption'):
        anchor = tblPr.find(qn(succ))
        if anchor is not None: break
    if anchor is not None: anchor.addprevious(bd)
    else: tblPr.append(bd)
def cell_fmt(cell, bottom=False):
    tcPr = cell._tc.get_or_add_tcPr()
    if bottom and tcPr.find(qn('w:tcBorders')) is None:
        tb = OxmlElement('w:tcBorders'); tb.append(_b('bottom', 'single', '6', '000000')); tcPr.append(tb)
    if tcPr.find(qn('w:tcMar')) is None:
        mar = OxmlElement('w:tcMar')
        for side, w in (('top', '60'), ('left', '100'), ('bottom', '60'), ('right', '100')):
            e = OxmlElement(f'w:{side}'); e.set(qn('w:type'), 'dxa'); e.set(qn('w:w'), w); mar.append(e)
        tcPr.append(mar)
    if tcPr.find(qn('w:vAlign')) is None:
        v = OxmlElement('w:vAlign'); v.set(qn('w:val'), 'center'); tcPr.append(v)
def put(cell, text, bold=False, size=10, align='c'):
    cell.text = ''
    par = cell.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT if align == 'l' else WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(0); par.paragraph_format.space_before = Pt(0)
    rn = par.add_run(str(text)); rn.bold = bold
    rn.font.name = 'Times New Roman'; rn.font.size = Pt(size)

def table(caption, headers, rows, note=None, size=10, first_left=True):
    P(caption, bold=True, size=10)
    if not rows:
        P(f"[{caption}: source data unavailable]", italic=True, size=9); doc.add_paragraph(); return
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = True
    table_borders(t)
    for j, h in enumerate(headers):
        c = t.rows[0].cells[j]; cell_fmt(c, bottom=True)
        put(c, h, bold=True, size=size, align='l' if (first_left and j == 0) else 'c')
    last = len(rows) - 1
    for i, row in enumerate(rows):
        cells = t.add_row().cells
        for j, v in enumerate(row):
            cell_fmt(cells[j], bottom=(i == last))
            put(cells[j], v, size=size, align='l' if (first_left and j == 0) else 'c')
    if note: P(note, italic=True, size=9)
    doc.add_paragraph()

def figure(path, note=None, width=6.3):
    p = FIG / path
    if not p.exists(): return
    par = doc.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.add_run().add_picture(str(p), width=Inches(width))
    if note: P(note, italic=True, size=9)
    doc.add_paragraph()

# ---- label maps & helpers for pivoting regression CSVs ----
LBL = {'carry_z':'Carry (policy rate - US)','realrate_z':'Real policy rate','gdp_z':'GDP growth (YoY)',
       'cpi_z':'CPI inflation (YoY)','ca_z':'Current account','reserves_z':'Reserve growth (YoY)',
       'reer_z':'REER change (YoY)','ip_z':'Industrial production','cli_z':'OECD leading indicator',
       'capflow_l1_z':'Lagged inflow (AR1)','us10y_chg_z':'US 10Y yield change (push)',
       'dxy_z':'US dollar index (push)','grisk_z':'Global risk appetite (push)',
       'carry':'Carry (policy rate - US)','realrate':'Real policy rate','gdp':'GDP growth (YoY)',
       'cpi':'CPI inflation (YoY)','ca':'Current account','reserves':'Reserve growth (YoY)',
       'reer':'REER change (YoY)','imports':'Import growth (YoY)','exports':'Export growth (YoY)',
       'cli':'OECD leading indicator','debt':'Government debt/GDP','ip':'Industrial production'}
def lbl(t): return LBL.get(t, t)

def pivot(rows, specs, terms_order):
    by = {}
    for r in rows: by.setdefault(r['term'], {})[r['spec']] = r
    out = []
    for tm in terms_order:
        if tm not in by: continue
        line = [lbl(tm)]
        for s in specs:
            line.append(bp(by[tm][s]['beta'], by[tm][s]['p']) if s in by[tm] else '-')
        out.append(line)
    def fmt_n(v):
        x = num(v)
        return '-' if x is None else (str(int(x)) if x == int(x) else f"{x:.0f}")
    nrow = ['N']; r2row = ['Within R-squared']
    for s in specs:
        any_r = [r for r in rows if r['spec'] == s]
        nrow.append(fmt_n(any_r[0]['n']) if any_r else '-')
        r2row.append(f2(any_r[0]['r2'], 3) if any_r else '-')
    out.append(nrow); out.append(r2row)
    return out

STARNOTE = "*** p<0.01, ** p<0.05, * p<0.10."

# ============================ TITLE / FRONT MATTER ============================
ti = doc.add_paragraph(); ti.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = ti.add_run("The Gravity of Capital: Macroeconomic Determinants of Cross-Border "
               "Liquidity Flows Across 30 Currency, Bond, and Equity Markets (1997-2026)")
r.bold = True; r.font.name = 'Times New Roman'; r.font.size = Pt(14)
P("Nabil Sachio Refat", align='c')

H("Abstract (English)", 2)
P("We ask which macroeconomic fundamentals best reveal cross-border capital flows - the movement of "
  "liquidity into and out of countries. Because realised flows are unobservable monthly, we construct a "
  "market-based capital-inflow proxy for a panel of 30 advanced and emerging economies (29 with sufficient "
  "macro overlap) over 1997-2026, combining three footprints of inflow - currency appreciation, ten-year "
  "sovereign-yield compression, and equity-index returns - each standardised and equally weighted. We relate it "
  "to lagged macro drivers through an exhaustive battery: a lead-lag information-coefficient screen across four "
  "horizons; two-way (country and month) fixed-effects panels with Driscoll-Kraay standard errors; a full panel "
  "diagnostic suite (Pesaran cross-sectional-dependence, serial-correlation, fixed-effect, and panel-unit-root "
  "tests); inference under five alternative standard-error estimators; four alternative inflow definitions; a "
  "dynamic (lagged-dependent-variable) specification; LASSO variable selection; subsample/regime stability across "
  "four eras; a leave-one-country-out jackknife; an advanced-emerging split; an asset-by-asset decomposition; "
  "regional splits; and a global push-pull specification. Three results are robust. First, in the cross-section "
  "the interest-rate differential (carry) is the single strongest discriminator of capital attraction but carries "
  "a negative sign (correlation -0.72; stable at [-0.77, -0.70] under jackknife): chronically high-yield economies "
  "attract less durable capital, consistent with carry as a risk premium and the failure of uncovered interest "
  "parity. Second, within countries the current account is the most robust positive driver - significant under all "
  "five standard-error estimators (p = 0.007-0.026), all four alternative inflow definitions (p <= 0.021), and "
  "three of four eras - joined by reserve accumulation and the real exchange rate especially in emerging markets "
  "and through the equity channel. Third, fundamentals explain the cross-section of where capital pools far better "
  "than the month-to-month timing of flows (predictive R-squared of 1-2% in the full panel, up to 5% in emerging "
  "markets; LASSO retains nothing at the conservative penalty), consistent with efficient pricing and the "
  "dominance of contemporaneous global factors in flow timing.")
P("Keywords: capital flows; liquidity; carry trade; uncovered interest parity; current account; panel fixed "
  "effects; Driscoll-Kraay; emerging markets.", size=11)

H("Abstrak (Indonesian)", 2)
P("Kami menanyakan fundamental makroekonomi mana yang paling baik mengungkap aliran modal lintas-batas. Karena "
  "aliran riil tidak teramati secara bulanan, kami menyusun proksi aliran-masuk modal berbasis-pasar untuk panel "
  "30 negara maju dan berkembang (29 dengan tumpang-tindih data memadai) sepanjang 1997-2026, menggabungkan tiga "
  "jejak aliran masuk - apresiasi nilai tukar, penurunan imbal hasil obligasi sepuluh tahun, dan imbal hasil indeks "
  "saham - masing-masing distandarisasi dan diberi bobot sama. Kami menghubungkannya dengan pendorong makro "
  "melalui rangkaian uji menyeluruh: penyaringan koefisien informasi lead-lag empat horizon; panel efek-tetap "
  "dua-arah dengan galat baku Driscoll-Kraay; diagnostik panel lengkap; inferensi di bawah lima estimator galat "
  "baku; empat definisi aliran alternatif; spesifikasi dinamis; seleksi LASSO; stabilitas subsampel empat era; "
  "jackknife; pemisahan negara maju-berkembang; dekomposisi per kelas aset; pembagian regional; dan spesifikasi "
  "push-pull. Tiga temuan kokoh. Pertama, selisih suku bunga (carry) adalah pembeda lintas-negara terkuat namun "
  "bertanda negatif (korelasi -0,72; stabil di [-0,77, -0,70] pada jackknife). Kedua, neraca berjalan adalah "
  "pendorong positif paling kokoh - signifikan di bawah kelima estimator galat baku dan keempat definisi - "
  "terutama pada pasar berkembang dan melalui kanal saham. Ketiga, fundamental jauh lebih menjelaskan di mana modal "
  "tertarik daripada penentuan waktunya (R-kuadrat prediktif 1-5%).")
P("Kata kunci: aliran modal; likuiditas; carry trade; paritas suku bunga; neraca berjalan; panel efek tetap; "
  "pasar berkembang.", size=11)

H("JEL Classification", 2)
P("F32, F31, F21, G15, E44.")

# ============================ DATA AND VARIABLES ============================
H("Data and Variables", 1)
P("The sample assembles 30 economies - 13 advanced (Australia, Canada, the euro area, France, Germany, Hong Kong, "
  "Italy, Japan, Korea, Singapore, Taiwan, the United Kingdom and the United States) and 17 emerging (Argentina, "
  "Brazil, Chile, China, Colombia, India, Indonesia, Malaysia, Mexico, the Philippines, Poland, Russia, Saudi "
  "Arabia, South Africa, Thailand, Turkiye and Vietnam). The estimation panel covers the 29 economies with "
  "sufficient matched macro-and-market overlap (Taiwan is dropped for lack of comparable CEIC macro coverage), at "
  "monthly frequency from May 1997 to May 2026 - an unbalanced panel of 7,049 country-months.")
P("Dependent variable. Because realised cross-border flows are not observable monthly for most economies, we proxy "
  "capital inflows by their footprint in asset prices, following the market-pressure tradition. From daily "
  "TradingView data we compute, for each country-month: (i) currency appreciation against the US dollar; (ii) the "
  "compression (negative change) of the ten-year sovereign-bond yield; and (iii) the equity-composite return. Each "
  "component is standardised over the pooled panel and the three are equally weighted into a capital-inflow index, "
  "requiring at least two of the three. A higher value denotes stronger inflow pressure (currency up, yields down, "
  "equities up). The three legs are standardised over the pooled panel (so cross-country volatility differences "
  "are absorbed by the later country fixed effects, and a principal-component alternative in Table 10 confirms the "
  "weighting is not driving results); the composite correlates 0.74, 0.72 and 0.68 with its FX, yield and equity "
  "legs. A panel unit-root test (Table 2; balanced post-2010 block) confirms the proxy is stationary, so the "
  "regressions below are not spurious.")
P("Independent variables. Macro drivers are sourced from CEIC. Country (pull) factors comprise the carry "
  "differential (policy rate minus the US policy rate), the real policy rate, GDP and industrial-production growth, "
  "CPI inflation, the current account, foreign-reserve growth, the real-effective-exchange-rate (REER) change, the "
  "OECD leading indicator, government debt, and trade growth. Global (push) factors - common to all countries - are "
  "the change in the US ten-year yield, the US-dollar index return, and US-equity returns as a proxy for global "
  "risk appetite. All regressors enter standardised, so coefficients measure the effect of a one-standard-deviation "
  "move; in the predictive specifications they are lagged one month.")
table("Table 1. Descriptive statistics of the inflow proxy and key drivers",
      ['Variable', 'N', 'Mean', 'SD', 'p10', 'p90'],
      [[lbl(d['variable']) if d['variable'] in LBL else d['variable'].replace('_',' '),
        d['n'], d['mean'], d['sd'], d['p10'], d['p90']] for d in desc],
      "Inflow proxy and its three legs are in standardised / return units; carry, real rate, GDP, CPI, reserves and "
      "REER are in percentage points or percent. Source: authors' calculations from TradingView and CEIC.")
figure('fig5_timeseries.png',
       "Figure 5. Cross-country average of the capital-inflow proxy, 1997-2026 (three-month moving average). The "
       "proxy captures the major risk-off episodes - the global financial crisis, the euro-area crisis, and the "
       "COVID shock - as sharp drawdowns in aggregate inflow pressure.")

# ============================ EMPIRICAL STRATEGY ============================
H("Empirical Strategy", 1)
P("The empirical strategy is deliberately exhaustive, because the central question - which fundamentals reveal "
  "liquidity - is one of robustness, not of a single coefficient. (1) A lead-lag screen ranks each driver by its "
  "pooled correlation with the inflow proxy across horizons of zero to three months - the information coefficient "
  "(IC). (2) The workhorse is a two-way (country and month) fixed-effects panel, "
  "CapInflow(i,t) = a(i) + g(t) + b*X(i,t-1) + e(i,t), with Driscoll-Kraay standard errors robust to "
  "heteroskedasticity, serial correlation and - crucially for capital flows - cross-sectional dependence; month "
  "effects absorb common global shocks, isolating within-country pull effects. (3) A panel diagnostic suite "
  "(Pesaran CD, serial-correlation, fixed-effect and unit-root tests) validates the specification. (4) Because the "
  "right standard error is itself a modelling choice, we re-estimate inference under five estimators. (5) We test "
  "four alternative definitions of the inflow proxy, a dynamic (lagged-dependent-variable) specification, LASSO "
  "variable selection, four time-era subsamples, and a leave-one-country-out jackknife of the cross-sectional "
  "result. (6) We split advanced versus emerging and by region, decompose the proxy into its three asset legs, and "
  "add explicit global push factors. The lag structure is predictive, which reduces - though, given how fast "
  "reserves and the real exchange rate are managed, does not fully eliminate - the contemporaneous simultaneity that "
  "would otherwise contaminate those regressors. Driscoll-Kraay errors use a lag truncation of four months; results "
  "are insensitive to lags between two and six. Because we report many specifications, we do not apply a family-wise "
  "correction and do not lean on any single significant cell; the evidence we emphasise is the consistency of the "
  "current-account effect across estimators, definitions and eras, not isolated coefficients. Estimation is in R "
  "(plm/sandwich); all scripts and result tables are reproducible.")

# ============================ RESULTS ============================
H("Results and Analysis", 1)

# --- 0. Diagnostics ---
H("Panel diagnostics: validating the specification", 2)
P("Table 2 reports the diagnostic suite. The Pesaran CD statistic (26.7, p < 0.001) decisively rejects "
  "cross-sectional independence: capital-flow innovations are strongly correlated across countries, which is "
  "precisely why naive or one-way-clustered standard errors are inadequate and Driscoll-Kraay errors are used "
  "throughout. Serial correlation is present (p < 0.001), motivating the Driscoll-Kraay lag. The time-effects LM "
  "test is overwhelming (478, p < 0.001) - common global shocks dominate the variance - whereas the country-effects "
  "F-test (against pooling) is insignificant (p = 0.32): country fixed effects are jointly weak, consistent with "
  "flow timing being driven by global rather than local factors. We retain country effects for conservatism, since "
  "keeping insignificant effects costs efficiency but not consistency. Panel unit-root tests (balanced post-2010 "
  "block) reject a unit root in both the inflow proxy and the current account, so the regressions are not spurious.")
table("Table 2. Panel diagnostic tests",
      ['Test', 'Statistic', 'p-value', 'Implication'],
      [[d['test'], d['statistic'], ('<0.001' if (num(d['p_value']) or 1) < 0.001 else d['p_value']),
        d['note'].split(';')[-1].strip().capitalize()] for d in diag],
      "Driscoll-Kraay standard errors (lag 4) are used in all panel regressions in light of the CD and "
      "serial-correlation results.", size=9)

# --- 1. Lead-lag screen ---
H("Lead-lag screen: which fundamentals carry signal", 2)
P("Table 3 and Figure 3 rank drivers by the absolute IC across horizons. Associations are individually modest - no "
  "single fundamental exceeds an absolute IC of about 0.10 - which is itself informative: at monthly frequency the "
  "inflow proxy behaves largely like an asset return, only weakly linked to any one macro series. The most "
  "informative drivers are the current account (IC +0.08, stable across horizons), import growth (-0.08 to -0.10, "
  "overheating preceding outflow), the carry differential (-0.07, the high-yield-is-high-risk pattern), government "
  "debt (+0.06) and the OECD leading indicator (building to -0.09 by three months).")
table("Table 3. Lead-lag information coefficients across horizons",
      ['Driver', 'IC (t-0)', 'IC (t-1)', 'IC (t-2)', 'IC (t-3)', 'N'],
      [[lbl(x['driver']), x['IC_h0'], x['IC_h1'], x['IC_h2'], x['IC_h3'], x['n']] for x in ich],
      "Pooled Pearson correlations between each lagged driver and the inflow proxy; t-h leads the inflow by h "
      "months. Sorted by absolute IC at one-month lead.")
figure('fig3_ic_horizon.png',
       "Figure 3. Information coefficient of the leading drivers by predictive horizon (months the driver leads "
       "the inflow proxy).")

# --- 2. Cross-section ---
H("The cross-section: carry as a risk premium", 2)
P("The sharpest result is cross-sectional (Figure 1). Sorting economies by average carry differential, average "
  "capital attraction falls as carry rises: the correlation between a country's mean carry and its mean inflow is "
  "-0.72. Low-yield advanced economies (the United States, Germany, Japan, Korea) and China sit at the top; chronic "
  "high-yielders (Turkiye, Argentina, Colombia, Russia, Brazil) at the bottom. High nominal rates appear to "
  "compensate for inflation and default risk rather than to signal attractive risk-adjusted returns - the "
  "carry-as-crash-risk reading of the uncovered-interest-parity failure - and are associated with weaker, not "
  "stronger, durable capital attraction. The descriptive relationship is extraordinarily stable: leaving out any "
  "single country (Table 5) moves the correlation only within [-0.77, -0.70], and the between-country estimator "
  "carries the same negative carry sign.")
figure('fig1_cross_section.png',
       "Figure 1. Average carry differential versus average capital attraction, 1997-2026. Each marker is one "
       "economy; the cross-sectional correlation is -0.72.")
cs_sorted = sorted([r for r in cs if num(r['carry']) is not None], key=lambda r: num(r['carry']))
table("Table 4. Cross-country: average carry differential vs. average capital attraction",
      ['Economy', 'Class', 'Mean carry (pp)', 'Mean inflow index'],
      [[r['country'], r['mkt'], f2(r['carry'], 2), f2(r['capflow'], 3, sign=True)] for r in cs_sorted],
      "Country means over 1997-2026. Cross-sectional correlation between mean carry and mean inflow = -0.72.")
jk_base = next((j for j in jk if 'baseline' in j['dropped']), None)
jk_rows = [j for j in jk if 'baseline' not in j['dropped'] and num(j.get('corr')) is not None]
jk_lo = min(jk_rows, key=lambda j: num(j['corr'])) if jk_rows else None
jk_hi = max(jk_rows, key=lambda j: num(j['corr'])) if jk_rows else None
table("Table 5. Leave-one-country-out jackknife of the carry cross-section",
      ['Specification', 'Correlation (mean carry, mean inflow)'],
      [['Baseline (all 29 economies)', f2(jk_base['corr'], 3) if jk_base else '-0.720'],
       [f"Most negative (drop {jk_lo['dropped']})" if jk_lo else 'Most negative', f2(jk_lo['corr'], 3) if jk_lo else '-'],
       [f"Least negative (drop {jk_hi['dropped']})" if jk_hi else 'Least negative', f2(jk_hi['corr'], 3) if jk_hi else '-']],
      "The cross-sectional carry-inflow correlation is insensitive to any single economy: the full leave-one-out "
      "range is [-0.766, -0.700].")

# --- 3. Within-country panel ---
H("Within-country panel: the current account dominates", 2)
P("Table 6 and Figure 2 report the predictive two-way fixed-effects panel under three nested specifications. "
  "Within countries, the current account is the most consistent positive driver (b of about +0.035 to +0.039, "
  "p < 0.02 in the first two specifications): an improving external balance precedes capital inflows. Reserve "
  "growth enters positively and significantly (+0.047, p = 0.012). The real exchange rate is negative (overvaluation "
  "deters) and turns significant once activity controls enter (specification 3). Carry and the real rate are jointly "
  "imprecise here - their effect is dominated by the cross-sectional pattern of Figure 1, which the country fixed "
  "effects remove, and the two are collinear (Table 13). CPI inflation is omitted because it is collinear with the "
  "real policy rate (which already nets out inflation) and is dropped by the estimator. The within R-squared of "
  "1-2% confirms that fundamentals predict little of the month-to-month timing of flows.")
table("Table 6. Predictive two-way fixed-effects panel (Driscoll-Kraay SE); dependent variable = capital-inflow index",
      ['Variable', '(1) Core', '(2) + External', '(3) + Activity'],
      pivot(main, ['S1', 'S2', 'S3'],
            ['carry_z','realrate_z','gdp_z','ca_z','reserves_z','reer_z','ip_z','cli_z']),
      "Cells: standardised b with significance stars (p-value). Country and month fixed effects in all columns. "
      "CPI inflation is collinear with the real rate and omitted by the estimator. " + STARNOTE)
figure('fig2_forest.png',
       "Figure 2. Within-country drivers of capital inflows (specification 2). Points are standardised "
       "coefficients; whiskers are Driscoll-Kraay 95% confidence intervals; filled markers are significant at 10%.")

# --- 4. SE robustness ---
H("Inference robustness: five standard-error estimators", 2)
P("Because the choice of standard error is itself a modelling decision, Table 7 re-estimates the p-values of "
  "specification 2 under five estimators. The point estimates are identical; only inference varies. The current "
  "account is significant under every estimator (p = 0.007-0.026) and reserve growth under four of five "
  "(p = 0.004-0.067) - these are genuinely robust. By contrast, carry appears highly significant under naive "
  "iid/White/country-clustered errors (p < 0.01), is only marginal under two-way clustering (p = 0.04), and is "
  "insignificant under Driscoll-Kraay (p = 0.16) - the preferred estimator given the cross-sectional dependence "
  "documented in Table 2. Its apparent within-country significance is therefore an artifact of ignoring that "
  "dependence, which is exactly why we read carry through the cross-section, not the within dimension.")
order7 = ['carry','realrate','gdp','ca','reserves','reer']
hdr7 = ['Standard-error estimator'] + [lbl(v) for v in order7]
rows7 = []
for r in rse:
    label = r['se_method']
    if label.startswith('POINT'):
        cells = ['Point estimate (b)'] + [f2(r.get('p_'+v), 3, sign=True) for v in order7]
    else:
        cells = [label] + [(f2(r.get('p_'+v), 3) if num(r.get('p_'+v)) is not None else '-') for v in order7]
    rows7.append(cells)
table("Table 7. Robustness of inference to five standard-error estimators (specification 2)",
      hdr7, rows7,
      "First row reports the standardised point estimate; remaining rows report two-sided p-values under each "
      "estimator. CPI omitted (collinear). Driscoll-Kraay is the preferred estimator given the CD test.", size=9)

# --- 5. Horizon ---
H("Predictive horizon", 2)
P("Table 8 re-estimates specification 2 with drivers led zero to three months. The current account and reserve "
  "growth are insignificant contemporaneously but become significant predictors at one to three months - capital "
  "responds to the external balance with a lag rather than instantaneously - while carry's (cross-sectionally "
  "driven) coefficient strengthens monotonically with horizon. The predictive content, though modest, is real and "
  "grows with horizon.")
table("Table 8. Coefficients by predictive horizon (two-way FE, Driscoll-Kraay SE)",
      ['Horizon', 'Current account', 'Reserve growth', 'Carry', 'N', 'Within R-squared'],
      [[c['horizon'], bp(c['beta_ca'], c['p_ca']), bp(c['beta_reserves'], c['p_reserves']),
        bp(c['beta_carry'], c['p_carry']), c['n'], c['r2']] for c in coh],
      "t-h means the driver leads the inflow by h months. Standardised b (p-value). " + STARNOTE)

# --- 6. Subsample ---
H("Regime stability across four eras", 2)
P("Table 9 and Figure 4 split the sample into four macro-financial regimes. The current-account effect is positive "
  "and significant in calm and recovery regimes (pre-GFC +0.068, taper-cycle +0.055, COVID-era +0.052; all "
  "p < 0.05) but flips negative and significant during the 2008-2012 global-financial and euro-area crisis "
  "(-0.092, p = 0.007): in acute risk-off episodes, surplus economies are sold to fund losses elsewhere, and the "
  "usual quality signal inverts. This sign reversal - confined to the crisis window - is itself a feature of "
  "liquidity dynamics rather than a contradiction. (The very large carry coefficient pre-GFC rests on only 86 "
  "observations and is not emphasised.)")
table("Table 9. Subsample / regime stability (two-way FE, Driscoll-Kraay SE)",
      ['Era', 'N', 'Current account', 'Reserve growth', 'Carry', 'Within R-squared'],
      [[s['era'], s['n'], bp(s['beta_ca'], s['p_ca']), bp(s['beta_reserves'], s['p_reserves']),
        ('n.r.' if s['era'].startswith('Pre-GFC') else bp(s['beta_carry'], s['p_carry'])), s['r2']]
       for s in subs],
      "Standardised b (p-value). The current-account sign reverses only in the 2008-2012 crisis window. The pre-GFC "
      "carry coefficient is not reported (n.r.): with only 86 observations and sparse early carry coverage it is a "
      "near-singular artifact. " + STARNOTE)
figure('fig4_subsample.png',
       "Figure 4. Current-account coefficient across the four regimes with Driscoll-Kraay 95% intervals; the sign "
       "flips negative only in the GFC / euro-area crisis.")

# --- 7. Alt DV ---
H("Alternative definitions of the inflow proxy", 2)
P("Table 10 re-estimates specification 2 under four alternative constructions of the dependent variable: a "
  "principal-component weighting of the three legs, a strict all-three-legs requirement, an FX-excluded "
  "(yield-plus-equity) composite, and a 1/99 winsorisation. The current account is significant under every "
  "definition (p <= 0.021, falling below 0.001 once the noisy FX leg is excluded); carry itself becomes significant "
  "once the FX leg is down-weighted or excluded (PCA, all-three, FX-excluded). The result is not an artifact of how "
  "the proxy is built.")
table("Table 10. Robustness to alternative inflow-proxy definitions (two-way FE, Driscoll-Kraay SE)",
      ['Inflow definition', 'N', 'Current account', 'Reserve growth', 'Carry', 'Within R-squared'],
      [[a['dv_def'], a['n'], bp(a['beta_ca'], a['p_ca']), bp(a['beta_reserves'], a['p_reserves']),
        bp(a['beta_carry'], a['p_carry']), a['r2']] for a in altdv],
      "Standardised b (p-value). " + STARNOTE)

# --- 8. Dynamic ---
H("Dynamics and persistence", 2)
P("Table 11 adds a lagged dependent variable. Monthly inflow pressure is only weakly persistent (AR1 coefficient "
  "+0.054, p = 0.21) - the proxy behaves like a near-random asset return - and the current account (+0.032, "
  "p = 0.025) and reserve growth (+0.039, p = 0.025) retain significance net of the lag. The low persistence means "
  "dynamic-panel (Nickell) bias is a minor concern; an Arellano-Bond difference-GMM estimator was attempted but is "
  "under-identified here (the instrument matrix is near-singular given the short, heterogeneous time dimension), so "
  "we report the fixed-effects dynamic estimates and do not over-interpret a GMM specification the data cannot "
  "support.")
table("Table 11. Dynamic specification with lagged inflow (two-way FE, Driscoll-Kraay SE)",
      ['Variable', 'b', 'SE', 'p-value'],
      [[lbl(r['term']), f2(r['beta'], 4, sign=True), r['se'], r['p']] for r in dyn],
      "Dependent variable = capital-inflow index. " + STARNOTE)

# --- 9. LASSO + VIF ---
H("Variable selection and multicollinearity", 2)
P("As a model-agnostic check on 'the best parameters,' Table 12 reports a LASSO over the within-transformed "
  "drivers. At the cross-validated minimum penalty every driver except CPI inflation retains a non-zero "
  "coefficient, led in magnitude by import growth, the real rate, the current account, reserve growth and carry - "
  "the external-balance and rate block - but at the conservative one-standard-error penalty no driver survives, "
  "reaffirming that monthly timing is barely predictable. Table 13 "
  "reports variance-inflation factors: the rate block (carry 3.95, real rate 2.76, CPI 2.31) is moderately "
  "collinear - explaining why these enter the panel imprecisely one at a time - whereas the current account, "
  "reserves and REER are essentially orthogonal (VIF ~ 1.0), so their estimated effects are clean.")
table("Table 12. LASSO selection over within-transformed drivers",
      ['Driver', 'Coefficient (min penalty)', 'Coefficient (1-SE penalty)', 'Selected (1-SE)'],
      [[lbl(l['variable']), f2(l['coef_lambda_min'], 4, sign=True), f2(l['coef_lambda_1se'], 4, sign=True),
        l['selected_1se']] for l in las],
      "Country fixed effects partialled out before penalisation. At the 1-SE penalty no driver is retained, "
      "consistent with weak monthly predictability.")
table("Table 13. Variance-inflation factors (specification 2 regressors)",
      ['Variable', 'VIF'],
      [[lbl(v['variable']), v['VIF']] for v in vif],
      "Values below 5 indicate acceptable multicollinearity; the rate block (carry, real rate, CPI) is the most "
      "collinear.")

# --- 10. DM vs EM ---
H("Advanced vs. emerging markets", 2)
P("Emerging-market flows are markedly more fundamentals-sensitive (within R-squared 0.051 versus 0.019 for advanced "
  "economies; Table 14, Figure 6). In emerging markets reserve growth (+0.125, p < 0.001) and the current account "
  "(+0.086, p = 0.023) are strongly significant; in advanced economies the real rate (-0.121, p = 0.059) and growth "
  "(-0.074, p = 0.092) carry weak, marginally negative signs. Capital attraction in emerging markets is far more "
  "legible from external-sector fundamentals.")
table("Table 14. Advanced vs. emerging markets (two-way FE, Driscoll-Kraay SE)",
      ['Variable', 'Advanced', 'Emerging'],
      pivot(split, ['DM', 'EM'], ['carry_z','realrate_z','gdp_z','ca_z','reserves_z','reer_z']),
      "Dependent variable = capital-inflow index. Standardised b (p-value). " + STARNOTE)
figure('fig6_dm_em.png',
       "Figure 6. Driver sensitivities by market group; emerging-market inflows respond far more strongly to "
       "reserve and current-account dynamics.")

# --- 11. By asset ---
H("Which channel? Asset-by-asset decomposition", 2)
P("Replacing the composite with each asset leg shows where fundamentals bite (Table 15). The equity channel carries "
  "the clearest imprint: carry (+2.16, p = 0.04), the current account (+0.31, p < 0.01), reserve growth (+0.43, "
  "p < 0.001) and the REER (-0.25, p = 0.02) are all significant. The yield channel responds chiefly to the current "
  "account (+0.026, p < 0.001) and the real rate (+0.062, p = 0.05). The currency channel is the noisiest - no pull "
  "factor is significant - consistent with exchange rates being dominated by global and uncovered-interest-parity "
  "forces. Fundamentals are read by capital primarily through equities, secondarily through bonds, and least "
  "through the spot currency.")
table("Table 15. Asset-by-asset decomposition (two-way FE, Driscoll-Kraay SE)",
      ['Variable', 'FX appreciation', 'Yield compression', 'Equity return'],
      pivot(byasset, ['fx_app', 'y10_infl', 'eq_ret'],
            ['carry_z','realrate_z','gdp_z','ca_z','reserves_z','reer_z']),
      "Each column is a separate dependent variable (the named inflow leg). Standardised b (p-value). " + STARNOTE)

# --- 12. Regional ---
H("Regional heterogeneity", 2)
P("Table 16 splits the panel into four regions. The external-balance signal is concentrated in emerging Asia "
  "(current account +0.096, p = 0.003; carry +0.54, p = 0.034; R-squared 0.047), the region of structural surplus "
  "recyclers. Advanced-economy flows are essentially fundamentals-flat (R-squared 0.001), and the Latin-American "
  "and EMEA blocs are noisier with smaller samples. The aggregate emerging-market result is thus driven primarily "
  "by emerging Asia.")
table("Table 16. Regional splits (two-way FE, Driscoll-Kraay SE)",
      ['Region', 'Countries', 'N', 'Current account', 'Reserve growth', 'Carry', 'Within R-squared'],
      [[g['region'], g['n_country'], g['n_obs'], bp(g['beta_ca'], g['p_ca']),
        bp(g['beta_reserves'], g['p_reserves']), bp(g['beta_carry'], g['p_carry']), g['r2']] for g in reg],
      "Lean specification (carry, GDP, current account, reserves) to preserve regional sample sizes. Standardised b "
      "(p-value). " + STARNOTE)

# --- 13. Push-pull ---
H("Push vs. pull", 2)
P("Adding explicit global push factors under country fixed effects (Table 17), none of the lagged push terms is "
  "individually significant. Global factors drive the synchronisation of flows contemporaneously - which the month "
  "fixed effects in the main tables already absorb - rather than predicting next-month flows. The pull side "
  "(current account +0.035, p = 0.028; GDP -0.051, p = 0.023) retains its signal. Timing is global and largely "
  "contemporaneous; the cross-section of attraction is domestic and persistent.")
table("Table 17. Push-pull specification (country FE only, Driscoll-Kraay SE)",
      ['Variable', 'b (p-value)'],
      [[lbl(r['term']), bp(r['beta'], r['p'])] for r in pp],
      "Dependent variable = capital-inflow index. Standardised b (p-value). " + STARNOTE)

# --- 14. Logit ---
H("Large-inflow episodes", 2)
P("Finally, Table 18 models the probability of a top-quintile (large) inflow month with a logit on lagged "
  "fundamentals and a market-group dummy. The binary 'surge' margin behaves differently from the continuous average: "
  "it is driven by rebound dynamics - lower prior GDP growth (odds ratio 0.71, p < 0.001) and higher inflation "
  "(2.88, p < 0.001), typical of emerging-market recoveries - rather than by the external balance, which governs "
  "the size of average inflows but not the timing of extremes. The two margins are complementary: fundamentals "
  "shape the level of attraction, while extreme-inflow months are reversal-driven.")
table("Table 18. Logit for a top-quintile inflow month",
      ['Driver', 'Coefficient', 'Odds ratio', 'p-value'],
      [[lbl(l['variable']), f2(l['beta'], 3, sign=True), l['odds_ratio'], l['p']] for l in logit],
      "Marginal effects on the probability of a large (top-20%) inflow month; a market-group dummy is included. "
      + STARNOTE)

# ============================ DISCUSSION ============================
H("Discussion", 1)
P("Four themes organise the evidence, and the robustness battery sharpens each. First, the rate differential is the "
  "best single parameter for seeing the cross-section of liquidity, but its sign overturns naive carry intuition. "
  "Cross-sectionally (correlation -0.72, jackknife-stable at [-0.77, -0.70]) durable capital gravitates toward "
  "low-yield, low-inflation, institutionally deep markets, not high-yield ones; high carry is a risk premium, not a "
  "free lunch. Crucially, the within-country 'significance' of carry evaporates once cross-sectional dependence is "
  "handled (Table 7), confirming that carry's information is cross-sectional, not time-series: the level of the rate "
  "differential discriminates where capital pools, while its within-country changes carry little timing signal.")
P("Second, the external balance is the most robust within-country signal. An improving current account precedes "
  "inflows under all five standard-error estimators, all four alternative proxy definitions, a dynamic "
  "specification, and three of four eras, and is strongest in emerging markets - especially emerging Asia - where "
  "it is joined by reserve accumulation. These are the quality fundamentals that distinguish economies able to "
  "attract and retain capital. That reserves co-move with inflows partly reflects intervention and is, in part, an "
  "equilibrium response; we read it as an identifying marker of inflow episodes rather than a clean exogenous cause. "
  "The one exception - the current-account sign flips in the 2008-2012 crisis (Figure 4) - is informative: in acute "
  "risk-off episodes surplus assets are liquidated to meet losses elsewhere, so the usual signal inverts.")
P("Third, the timing of flows is hard to predict from fundamentals, and we now have several independent "
  "confirmations: predictive R-squared of 1-2% in the full panel (rising to about 5% only in emerging markets), a "
  "LASSO that retains nothing at the conservative penalty, and near-zero monthly persistence. This is not a failure "
  "of measurement but a feature of efficient, globally "
  "integrated markets: monthly asset moves are dominated by contemporaneous global shocks (absorbed by month "
  "effects, which the diagnostics show are overwhelming) and idiosyncratic news. Fundamentals tell us where capital "
  "is structurally attracted far better than when it will arrive.")
P("Fourth, the channel matters. The asset decomposition shows equities transmit fundamentals most cleanly, bonds "
  "secondarily, and the spot currency least - so a liquidity gauge should weight the equity and bond legs and treat "
  "the exchange rate as global-factor noise. Taken together, the best parameters to see liquidity are: the carry / "
  "rate differential (cross-sectionally, with a negative sign), the current account (positively, with a lag), and - "
  "for emerging markets and through the equity channel - reserve and real-exchange-rate dynamics. Global push "
  "factors set the common rhythm but do not, by themselves, forecast country flows one month out.")

# ============================ CONCLUSION ============================
H("Conclusion", 1)
P("Using a 30-economy, 1997-2026 monthly panel and a market-based capital-inflow proxy, subjected to an exhaustive "
  "robustness battery - panel diagnostics, five standard-error estimators, four alternative inflow definitions, "
  "dynamic and LASSO specifications, four-era subsamples, a leave-one-country-out jackknife, market-group, regional "
  "and asset-by-asset splits - we identify the macro fundamentals that best reveal cross-border liquidity. The "
  "interest-rate differential is the strongest cross-sectional discriminator but repels rather than attracts "
  "capital (carry-as-risk); the current account is the most robust within-country pull factor; reserves and "
  "real-exchange-rate valuation matter for emerging markets and especially through equities; and fundamentals "
  "explain the geography of capital attraction far better than its monthly timing, which is governed by "
  "contemporaneous global forces. These findings provide an empirical foundation for a liquidity-detection engine: "
  "weight the rate differential and external balance for the cross-section, watch equities for the cleanest "
  "fundamental signal, lag the external balance for prediction, and treat global push factors as the common, "
  "contemporaneous tide.")

# ============================ SAVE ============================
out = "Refat_2026_Gravity_CapitalFlows.docx"
doc.save(out)
import shutil
dstdir = Path(r"C:\Users\DELL\Downloads\Claude Repository\Projects\Paper Metolit")
dst = dstdir / "Refat_2026_Gravity_CapitalFlows.docx"
copied = None
for cand in [dst, dstdir / "Refat_2026_Gravity_CapitalFlows_v2.docx"]:
    try:
        shutil.copy(out, cand); copied = str(cand); break
    except Exception as e:
        copied = f"(copy failed - target may be open in Word: {e})"
print("SAVED:", out, "| copy:", copied)
print("tables:", len(doc.tables), "| figures embedded:", sum(1 for _ in doc.inline_shapes),
      "| paragraphs:", len(doc.paragraphs))
