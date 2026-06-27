"""Gravity — build cleaned/categorized data + country-month analysis panel for econometrics."""
import pandas as pd, numpy as np, json
from pathlib import Path
R=Path('.'); P=R/'data'/'processed'; C=R/'data'/'clean'
cfg={c['code']:c for c in json.load(open('config/tv_symbols.json'))['countries']}

# ---------- Y (DEPENDENT): TradingView daily -> monthly moves -> capital-inflow proxy ----------
y=pd.read_csv(P/'y_panel_long.csv', parse_dates=['date'])
y['ym']=y['date'].dt.to_period('M')
# month-end close per country-asset
me=(y.sort_values('date').groupby(['country','asset','ym'])['close'].last().reset_index())
piv=me.pivot_table(index=['country','ym'], columns='asset', values='close').reset_index()
piv=piv.sort_values(['country','ym'])
def g(col): return piv.groupby('country')[col]
# FX monthly % change; sign so +=local-currency APPRECIATION (inflow)
piv['fx_ret']=g('fx').pct_change()*100
fxdir=piv['country'].map(lambda c: cfg.get(c,{}).get('fx_dir','usdxxx'))
# usdxxx: pair up = local depreciation -> flip; xxxusd & dxy: pair up = appreciation/strength
piv['fx_app']=np.where(fxdir.eq('usdxxx'), -piv['fx_ret'], piv['fx_ret'])
# 10Y yield monthly change (pp); inflow = yield DOWN
piv['d_y10']=g('y10').diff()
piv['y10_infl']=-piv['d_y10']
# equity monthly % return
piv['eq_ret']=g('equity').pct_change()*100
# pooled z-scores of the 3 inflow components, then equal-weight average (>=2 needed)
def z(s): return (s-s.mean())/s.std()
piv['z_fx']=z(piv['fx_app']); piv['z_yld']=z(piv['y10_infl']); piv['z_eq']=z(piv['eq_ret'])
comp=piv[['z_fx','z_yld','z_eq']]
piv['capflow']=comp.mean(axis=1).where(comp.notna().sum(axis=1)>=2)
ydf=piv[['country','ym','fx_app','d_y10','y10_infl','eq_ret','z_fx','z_yld','z_eq','capflow']].copy()

# ---------- X (INDEPENDENT): CEIC features_monthly wide -> country-month long ----------
fx=pd.read_csv(P/'features_monthly.csv', parse_dates=['date'])
fx['ym']=fx['date'].dt.to_period('M')
long=[]
for col in fx.columns:
    if col in ('date','ym'): continue
    cc, feat = col[:3], col[4:]
    sub=fx[['ym',col]].rename(columns={col:'val'}); sub['country']=cc; sub['feat']=feat
    long.append(sub)
xl=pd.concat(long, ignore_index=True).dropna(subset=['val'])
xw=xl.pivot_table(index=['country','ym'], columns='feat', values='val').reset_index()

# ---------- global PUSH factors (common to all countries), from US series ----------
us=ydf[ydf.country=='USA'].set_index('ym')
usx=xw[xw.country=='USA'].set_index('ym')
push=pd.DataFrame(index=sorted(set(ydf.ym)|set(xw.ym)))
push['push_us10y']=usx['B1_yoy']*np.nan  # placeholder to create frame
# US 10Y level & change from Y panel (USA y10 monthly level via piv)
us_y10=piv[piv.country=='USA'].set_index('ym')
push['push_us10y_lvl']=us_y10['y10']
push['push_us10y_chg']=us_y10['d_y10']
push['push_dxy_ret']=piv[piv.country=='USA'].set_index('ym')['fx_ret']  # DXY % change (USD strength)
push['push_spx_ret']=piv[piv.country=='USA'].set_index('ym')['eq_ret'] # global risk-on proxy
push=push.drop(columns=['push_us10y']).reset_index().rename(columns={'index':'ym'})

# ---------- merge: country-month panel; X lagged 1m (predictive), also keep contemporaneous ----------
pan=xw.merge(ydf, on=['country','ym'], how='inner').merge(push, on='ym', how='left')
pan=pan.sort_values(['country','ym'])
# lag all X feats + push by 1 month within country (predictive spec)
xfeats=[c for c in xw.columns if c not in ('country','ym')]
pushf=['push_us10y_lvl','push_us10y_chg','push_dxy_ret','push_spx_ret']
for c in xfeats+pushf:
    pan[c+'_l1']=pan.groupby('country')[c].shift(1)
pan['date']=pan['ym'].dt.to_timestamp()
pan['t']=pan['ym'].astype('int64')

# ---------- write cleaned/categorized outputs ----------
# dependent
ydf.assign(date=ydf['ym'].dt.to_timestamp()).to_csv(C/'dependent'/'y_assets_monthly.csv', index=False)
me.assign().to_csv(C/'dependent'/'y_assets_monthly_levels_long.csv', index=False)
import shutil
# raw daily stays in raw/tradingview; also drop a copy of long daily into clean/dependent
# independent
xw.assign(date=xw['ym'].dt.to_timestamp()).to_csv(C/'independent'/'x_macro_monthly.csv', index=False)
push.assign(date=push['ym'].dt.to_timestamp()).to_csv(C/'independent'/'x_global_push.csv', index=False)
# analysis panel
pan.to_csv(C/'analysis'/'analysis_panel.csv', index=False)

print('=== BUILD OK ===')
print('Y monthly rows:', len(ydf), '| countries:', ydf.country.nunique())
print('X monthly rows:', len(xw), '| feats:', len(xfeats))
print('PANEL rows:', len(pan), '| countries:', pan.country.nunique(),
      '| months:', pan.ym.nunique(), '| span:', str(pan.ym.min()), str(pan.ym.max()))
print('capflow non-null:', pan.capflow.notna().sum())
print('\nSANITY — capflow vs components corr:')
print(pan[['capflow','z_fx','z_yld','z_eq','fx_app','y10_infl','eq_ret']].corr()['capflow'].round(3).to_string())
print('\nSANITY — IDN recent capflow:')
print(ydf[ydf.country=='IDN'][['ym','fx_app','d_y10','eq_ret','capflow']].tail(4).to_string(index=False))
print('\nXfeats available:', sorted(xfeats))
