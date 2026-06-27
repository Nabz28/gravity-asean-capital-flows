# ==========================================================================
# Gravity capital-flows: FULL ROBUSTNESS BATTERY
# Outputs clean CSVs to analysis/results/ consumed by build_paper.py
# Each block guarded so one failure never kills the run.
# ==========================================================================
suppressMessages({library(data.table); library(plm); library(lmtest); library(sandwich)})
options(width=200, scipen=6)
RES <- 'analysis/results'
ok <- function(tag) cat(sprintf('  [OK]  %s\n', tag))
bad <- function(tag,e) cat(sprintf('  [SKIP] %s : %s\n', tag, conditionMessage(e)))

d <- fread('data/clean/analysis/analysis_panel.csv'); setorder(d, country, ym)
DM <- c('USA','JPN','DEU','GBR','FRA','ITA','CAN','AUS','KOR','SGP','HKG','TWN','EMU')
d[, mkt := ifelse(country %in% DM,'DM','EM')]
d[, F1c_l1 := F1_l1 - 100]

# ---- predictor construction (lagged levels -> pooled-z, comparable betas) ----
pull <- c(carry='A1_dUS_l1', realrate='A9_realrate_l1', gdp='E1_l1', ip='E2_l1',
          cpi='B1_yoy_l1', ca='D1_z_l1', reserves='D5_yoy_l1', reer='I6_yoy_l1',
          cli='F1c_l1', debt='C2_z_l1', exports='D3_yoy_l1', imports='D4_yoy_l1')
push <- c(us10y_chg='push_us10y_chg_l1', dxy='push_dxy_ret_l1', grisk='push_spx_ret_l1')
for(nm in names(pull)) d[[nm]] <- d[[pull[nm]]]
for(nm in names(push)) d[[nm]] <- d[[push[nm]]]
allz <- c(names(pull), names(push))
for(v in allz) d[[paste0(v,'_z')]] <- as.numeric(scale(d[[v]]))

S2 <- c('carry','realrate','gdp','cpi','ca','reserves','reer')   # core+external workhorse
zf <- function(v) paste0(v,'_z')
pdat <- pdata.frame(as.data.frame(d), index=c('country','ym'))
dk  <- function(m,l=4) coeftest(m, vcov=function(x) vcovSCC(x,maxlag=l,type='HC0'))
fmla <- function(dv,rhs) as.formula(paste(dv,'~',paste(zf(rhs),collapse='+')))

cat('================ (1) PANEL DIAGNOSTICS ================\n')
diag <- list()
m_tw <- plm(fmla('capflow',S2), data=pdat, model='within', effect='twoways')
m_ind<- plm(fmla('capflow',S2), data=pdat, model='within', effect='individual')
m_pool<-plm(fmla('capflow',S2), data=pdat, model='pooling')
m_re <- tryCatch(plm(fmla('capflow',S2), data=pdat, model='random'), error=function(e) NULL)
add <- function(test,stat,df,p,note) diag[[length(diag)+1]] <<-
  data.table(test=test, statistic=round(stat,3), df=as.character(df), p_value=round(p,4), note=note)
tryCatch({t<-pcdtest(m_ind, test='cd'); add('Pesaran CD (cross-sectional dependence)',t$statistic,'-',t$p.value,
        'H0: cross-sectional independence; reject => use Driscoll-Kraay'); ok('Pesaran CD')}, error=function(e) bad('CD',e))
tryCatch({t<-pbgtest(m_ind); add('Breusch-Godfrey/Wooldridge (serial corr.)',t$statistic,t$parameter[1],t$p.value,
        'H0: no serial correlation; reject => DK lag>0'); ok('serial corr')}, error=function(e) bad('serial',e))
tryCatch({t<-pFtest(m_ind, m_pool); add('F-test: country fixed effects',t$statistic,paste(t$parameter,collapse=','),t$p.value,
        'H0: pooling adequate; reject => keep country FE'); ok('FE F-test')}, error=function(e) bad('pFtest',e))
tryCatch({t<-plmtest(m_pool, effect='time', type='bp'); add('LM test: time effects',t$statistic,'1',t$p.value,
        'H0: no time effects; reject => keep month FE'); ok('time LM')}, error=function(e) bad('plmtest',e))
tryCatch({t<-phtest(m_ind, m_re); add('Hausman (FE vs RE)',t$statistic,t$parameter,t$p.value,
        'H0: RE consistent; reject => FE preferred'); ok('Hausman')}, error=function(e) bad('Hausman',e))
# panel unit roots (Maddala-Wu Fisher) on capflow + key drivers; balanced post-2010 block
ur <- function(var,lab){ tryCatch({
  w <- dcast(d[ym>='2010-01' & !is.na(get(var))], ym ~ country, value.var=var)
  mat <- as.matrix(w[,-1]); mat <- mat[, colSums(is.na(mat))==0, drop=FALSE]
  mat <- mat[complete.cases(mat), , drop=FALSE]
  t <- purtest(mat, test='madwu', exo='intercept', pmax=2)
  add(paste0('Panel unit root (Maddala-Wu): ',lab), t$statistic$statistic, '-', t$statistic$p.value,
      'H0: all series have a unit root; reject => stationary'); ok(paste('unit root',lab))
}, error=function(e) bad(paste('unit root',lab),e)) }
ur('capflow','inflow proxy'); ur('carry','carry'); ur('ca','current account')
diagt <- rbindlist(diag, fill=TRUE); fwrite(diagt, file.path(RES,'diag_panel.csv')); print(diagt)

cat('\n================ (2) SE ROBUSTNESS (point est. fixed; inference varies) ================\n')
se_tab <- tryCatch({
  b <- coef(m_tw)
  methods <- list(
    `OLS (iid)`        = vcov(m_tw),
    `White HC1`        = vcovHC(m_tw, type='HC1'),
    `Cluster: country` = vcovHC(m_tw, type='HC1', cluster='group'),
    `Cluster: 2-way`   = tryCatch(vcovDC(m_tw, type='HC1'), error=function(e) vcovHC(m_tw,type='HC1',cluster='group')),
    `Driscoll-Kraay`   = vcovSCC(m_tw, maxlag=4, type='HC0'))
  rows <- lapply(names(methods), function(nm){
    se <- sqrt(diag(methods[[nm]])); p <- 2*pnorm(-abs(b/se))
    setNames(as.list(round(p[zf(S2)],4)), paste0('p_',S2)) |> (\(x) c(list(se_method=nm), x))()
  })
  out <- rbindlist(rows)
  beta_row <- c(list(se_method='POINT beta'), setNames(as.list(round(b[zf(S2)],4)), paste0('p_',S2)))
  out <- rbind(rbindlist(list(beta_row)), out, fill=TRUE)
  fwrite(out, file.path(RES,'robust_se.csv')); print(out); ok('SE robustness'); out
}, error=function(e){ bad('SE robustness',e); NULL })

cat('\n================ (3) LEAD-LAG IC ACROSS HORIZONS ================\n')
tryCatch({
  feats <- c(carry='A1_dUS', realrate='A9_realrate', gdp='E1', cpi='B1_yoy', ca='D1_z',
             reserves='D5_yoy', reer='I6_yoy', imports='D4_yoy', exports='D3_yoy', cli='F1', debt='C2_z')
  setorder(d, country, ym)
  ic <- rbindlist(lapply(names(feats), function(nm){
    base <- feats[nm]
    d[, .lag0 := get(base)]
    d[, .lag1 := shift(get(base),1), by=country]
    d[, .lag2 := shift(get(base),2), by=country]
    d[, .lag3 := shift(get(base),3), by=country]
    cc <- function(col) suppressWarnings(cor(d[[col]], d$capflow, use='complete.obs'))
    data.table(driver=nm, IC_h0=round(cc('.lag0'),3), IC_h1=round(cc('.lag1'),3),
               IC_h2=round(cc('.lag2'),3), IC_h3=round(cc('.lag3'),3),
               n=sum(complete.cases(d$.lag1, d$capflow)))
  }))
  ic <- ic[order(-abs(IC_h1))]
  fwrite(ic, file.path(RES,'ic_horizon.csv')); print(ic); ok('IC horizons')
}, error=function(e) bad('IC horizons',e))

cat('\n================ (4) COEFFICIENT BY PREDICTIVE HORIZON ================\n')
tryCatch({
  base <- c(carry='A1_dUS', realrate='A9_realrate', gdp='E1', cpi='B1_yoy', ca='D1_z',
            reserves='D5_yoy', reer='I6_yoy')
  rows <- lapply(0:3, function(h){
    dd <- copy(d)
    for(nm in names(base)) dd[[nm]] <- dd[, shift(get(base[nm]), h), by=country]$V1
    for(v in S2) dd[[zf(v)]] <- as.numeric(scale(dd[[v]]))
    pg <- pdata.frame(as.data.frame(dd), index=c('country','ym'))
    m <- plm(fmla('capflow',S2), data=pg, model='within', effect='twoways')
    ct <- dk(m); g <- function(v) c(round(ct[zf(v),1],4), round(ct[zf(v),4],4))
    data.table(horizon=paste0('t-',h), beta_ca=g('ca')[1], p_ca=g('ca')[2],
               beta_reserves=g('reserves')[1], p_reserves=g('reserves')[2],
               beta_carry=g('carry')[1], p_carry=g('carry')[2],
               n=nobs(m), r2=round(r.squared(m),3))
  })
  ch <- rbindlist(rows); fwrite(ch, file.path(RES,'coef_horizon.csv')); print(ch); ok('coef horizons')
}, error=function(e) bad('coef horizons',e))

cat('\n================ (5) SUBSAMPLE / ERA STABILITY ================\n')
tryCatch({
  d[, yr := as.integer(substr(ym,1,4))]
  eras <- list(`Pre-GFC (<=2007)`=c(1997,2007), `GFC+EZ (2008-12)`=c(2008,2012),
               `Taper-cycle (2013-19)`=c(2013,2019), `COVID+ (2020-26)`=c(2020,2026))
  rows <- lapply(names(eras), function(nm){
    rg <- eras[[nm]]; sub <- d[yr>=rg[1] & yr<=rg[2]]
    pg <- pdata.frame(as.data.frame(sub), index=c('country','ym'))
    m <- plm(fmla('capflow',S2), data=pg, model='within', effect='twoways')
    ct <- dk(m); g <- function(v) c(round(ct[zf(v),1],4), round(ct[zf(v),4],4))
    data.table(era=nm, span=paste(rg,collapse='-'), n=nobs(m),
               beta_ca=g('ca')[1], p_ca=g('ca')[2], beta_reserves=g('reserves')[1], p_reserves=g('reserves')[2],
               beta_carry=g('carry')[1], p_carry=g('carry')[2], r2=round(r.squared(m),3))
  })
  ss <- rbindlist(rows); fwrite(ss, file.path(RES,'subsample.csv')); print(ss); ok('subsamples')
}, error=function(e) bad('subsamples',e))

cat('\n================ (6) LEAVE-ONE-COUNTRY-OUT JACKKNIFE (carry cross-section) ================\n')
tryCatch({
  cs <- d[, .(capflow=mean(capflow,na.rm=T), carry=mean(carry,na.rm=T)), by=country]
  cs <- cs[is.finite(carry) & is.finite(capflow)]
  base <- cor(cs$carry, cs$capflow)
  jk <- rbindlist(lapply(cs$country, function(c0){
    s <- cs[country!=c0]; data.table(dropped=c0, corr=round(cor(s$carry,s$capflow),3))
  }))
  jk <- rbind(data.table(dropped='(none: baseline)', corr=round(base,3)), jk[order(corr)])
  fwrite(jk, file.path(RES,'jackknife.csv'))
  cat('baseline corr =',round(base,3),'| jackknife range [',round(min(jk$corr[-1]),3),',',round(max(jk$corr[-1]),3),']\n')
  print(head(jk,4)); print(tail(jk,3)); ok('jackknife')
}, error=function(e) bad('jackknife',e))

cat('\n================ (7) ALTERNATIVE DV DEFINITIONS ================\n')
tryCatch({
  d[, dv_eqw := capflow]                                   # baseline (>=2 legs, equal weight)
  d[, n_leg := (!is.na(z_fx)) + (!is.na(z_yld)) + (!is.na(z_eq))]
  d[, dv_all3 := ifelse(n_leg==3, (z_fx+z_yld+z_eq)/3, NA_real_)]
  d[, dv_noFX := fifelse(!is.na(z_yld)&!is.na(z_eq), (z_yld+z_eq)/2, NA_real_)]
  q <- quantile(d$capflow, c(.01,.99), na.rm=TRUE)
  d[, dv_wins := pmin(pmax(capflow,q[1]),q[2])]
  pc <- tryCatch({ cc <- complete.cases(d$z_fx,d$z_yld,d$z_eq)
    pr <- prcomp(d[cc, .(z_fx,z_yld,z_eq)], scale.=FALSE)
    s <- sign(pr$rotation['z_eq',1]); v <- rep(NA_real_, nrow(d)); v[cc] <- s*pr$x[,1]; v }, error=function(e) rep(NA_real_,nrow(d)))
  d[, dv_pca := pc]
  defs <- c(`Equal weight (>=2 legs, baseline)`='dv_eqw', `PCA first component`='dv_pca',
            `Require all 3 legs`='dv_all3', `Exclude FX (yield+equity)`='dv_noFX',
            `Winsorised 1/99`='dv_wins')
  rows <- lapply(names(defs), function(nm){
    pg <- pdata.frame(as.data.frame(d), index=c('country','ym'))
    m <- plm(fmla(defs[nm],S2), data=pg, model='within', effect='twoways')
    ct <- dk(m); g <- function(v) c(round(ct[zf(v),1],4), round(ct[zf(v),4],4))
    data.table(dv_def=nm, n=nobs(m), beta_ca=g('ca')[1], p_ca=g('ca')[2],
               beta_reserves=g('reserves')[1], p_reserves=g('reserves')[2],
               beta_carry=g('carry')[1], p_carry=g('carry')[2], r2=round(r.squared(m),3))
  })
  altdv <- rbindlist(rows); fwrite(altdv, file.path(RES,'dv_altdef.csv')); print(altdv); ok('alt DV')
}, error=function(e) bad('alt DV',e))

cat('\n================ (8) DYNAMIC PANEL (persistence) ================\n')
tryCatch({
  d[, capflow_l1 := shift(capflow,1), by=country]
  d[, capflow_l1_z := as.numeric(scale(capflow_l1))]
  pg <- pdata.frame(as.data.frame(d), index=c('country','ym'))
  m <- plm(as.formula(paste('capflow ~ capflow_l1_z +', paste(zf(S2),collapse='+'))),
           data=pg, model='within', effect='twoways')
  ct <- dk(m)
  dynr <- data.table(term=rownames(ct), beta=round(ct[,1],4), se=round(ct[,2],4),
                     p=round(ct[,4],4), method='Within FE + lagged DV (Nickell-aware)')
  # Arellano-Bond difference GMM (guarded; small instrument set)
  ab <- tryCatch({
    g <- pgmm(as.formula(paste('capflow ~ lag(capflow,1) +', paste(zf(S2),collapse='+'),
              '| lag(capflow,2:4)')), data=pg, effect='individual', model='onestep', transformation='d')
    s <- summary(g, robust=TRUE); co <- s$coefficients
    data.table(term=rownames(co), beta=round(co[,1],4), se=round(co[,2],4),
               p=round(co[,4],4), method='Arellano-Bond diff-GMM (onestep, robust)')
  }, error=function(e){ cat('   (AB-GMM skipped:',conditionMessage(e),')\n'); NULL })
  dyn <- rbindlist(list(dynr, ab), fill=TRUE); fwrite(dyn, file.path(RES,'dynamic.csv')); print(dyn); ok('dynamic')
}, error=function(e) bad('dynamic',e))

cat('\n================ (9) PANEL LASSO SELECTION (best parameters) ================\n')
tryCatch({
  suppressMessages(library(glmnet))
  vars <- c('carry','realrate','gdp','cpi','ca','reserves','reer','imports')  # well-covered set (drop sparse debt/cli/exports)
  dd <- copy(d)
  # within-country demean (absorb country FE) so LASSO selects within-variation drivers
  dm_demean <- function(x, g){ x - ave(x, g, FUN=function(z) mean(z,na.rm=TRUE)) }
  dd[['capflow_dm']] <- dm_demean(dd[['capflow']], dd$country)
  for(v in vars) dd[[paste0(v,'_dm')]] <- dm_demean(dd[[zf(v)]], dd$country)
  cc <- complete.cases(dd[, c('capflow_dm', paste0(vars,'_dm')), with=FALSE])
  X <- as.matrix(dd[cc, paste0(vars,'_dm'), with=FALSE]); y <- dd$capflow_dm[cc]
  set.seed(42); cv <- cv.glmnet(X, y, alpha=1, nfolds=10)
  cmin <- as.numeric(coef(cv, s='lambda.min'))[-1]; c1se <- as.numeric(coef(cv, s='lambda.1se'))[-1]
  las <- data.table(variable=vars, coef_lambda_min=round(cmin,4), coef_lambda_1se=round(c1se,4),
                    selected_1se=ifelse(abs(c1se)>1e-8,'yes','-'))
  las <- las[order(-abs(coef_lambda_min))]
  fwrite(las, file.path(RES,'lasso.csv')); print(las); cat('n used =',sum(cc),'\n'); ok('LASSO')
}, error=function(e) bad('LASSO',e))

cat('\n================ (10) VIF (multicollinearity) ================\n')
tryCatch({
  cc <- complete.cases(d[, zf(S2), with=FALSE])
  X <- as.data.frame(d[cc, zf(S2), with=FALSE])
  vif <- sapply(seq_along(S2), function(i){
    r2 <- summary(lm(X[[i]] ~ ., data=X[,-i,drop=FALSE]))$r.squared; 1/(1-r2) })
  vt <- data.table(variable=S2, VIF=round(vif,2))[order(-VIF)]
  fwrite(vt, file.path(RES,'vif.csv')); print(vt); ok('VIF')
}, error=function(e) bad('VIF',e))

cat('\n================ (11) LARGE-INFLOW LOGIT (top-quintile month) ================\n')
tryCatch({
  thr <- quantile(d$capflow, .8, na.rm=TRUE)
  d[, big := as.integer(capflow >= thr)]
  vars <- c('carry','realrate','gdp','cpi','ca','reserves','reer')
  f <- as.formula(paste('big ~', paste(zf(vars),collapse='+'), '+ factor(mkt)'))
  g <- glm(f, data=d, family=binomial())
  s <- summary(g)$coefficients
  keep <- rownames(s) %in% zf(vars)
  lt <- data.table(variable=sub('_z$','',rownames(s)[keep]), beta=round(s[keep,1],4),
                   odds_ratio=round(exp(s[keep,1]),3), p=round(s[keep,4],4))
  fwrite(lt, file.path(RES,'logit_inflow.csv')); print(lt); ok('logit')
}, error=function(e) bad('logit',e))

cat('\n================ (12) REGIONAL SPLITS ================\n')
tryCatch({
  reg <- list(
    `DM core`     = c('USA','JPN','DEU','GBR','FRA','ITA','CAN','AUS','KOR','SGP','HKG','TWN'),
    `EM Asia`     = c('CHN','IND','IDN','MYS','THA','PHL','VNM'),
    `Latin America`=c('BRA','MEX','ARG','CHL','COL'),
    `EM EMEA`     = c('TUR','ZAF','POL','RUS','SAU'))
  Sreg <- c('carry','gdp','ca','reserves')   # lean, well-covered spec to keep regional N usable
  rows <- lapply(names(reg), function(nm){ tryCatch({
    sub <- d[country %in% reg[[nm]]]
    pg <- pdata.frame(as.data.frame(sub), index=c('country','ym'))
    m <- plm(fmla('capflow',Sreg), data=pg, model='within', effect='twoways')
    ct <- dk(m); g <- function(v) c(round(ct[zf(v),1],4), round(ct[zf(v),4],4))
    data.table(region=nm, n_country=uniqueN(sub$country), n_obs=nobs(m),
               beta_ca=g('ca')[1], p_ca=g('ca')[2], beta_reserves=g('reserves')[1], p_reserves=g('reserves')[2],
               beta_carry=g('carry')[1], p_carry=g('carry')[2], beta_gdp=g('gdp')[1], p_gdp=g('gdp')[2],
               r2=round(r.squared(m),3))
  }, error=function(e){ cat('   region',nm,'skipped:',conditionMessage(e),'\n'); NULL }) })
  rg <- rbindlist(Filter(Negate(is.null), rows), fill=TRUE); fwrite(rg, file.path(RES,'regional.csv')); print(rg); ok('regional')
}, error=function(e) bad('regional',e))

cat('\nALL ROBUSTNESS DONE\n')
