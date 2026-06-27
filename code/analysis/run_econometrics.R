suppressMessages({library(data.table); library(plm); library(lmtest); library(sandwich)})
options(width=200)
d <- fread('data/clean/analysis/analysis_panel.csv')
setorder(d, country, ym)
DM <- c('USA','JPN','DEU','GBR','FRA','ITA','CAN','AUS','KOR','SGP','HKG','TWN','EMU')
d[, mkt := ifelse(country %in% DM,'DM','EM')]
d[, F1c := F1 - 100]; d[, F1c_l1 := F1_l1 - 100]

# clean predictor map (lagged 1m = predictive)
pull <- c(carry='A1_dUS_l1', realrate='A9_realrate_l1', gdp='E1_l1', ip='E2_l1',
          cpi='B1_yoy_l1', ca='D1_z_l1', reserves='D5_yoy_l1', reer='I6_yoy_l1',
          cli='F1c_l1', debt='C2_z_l1', unemp='G1_z_l1', exports='D3_yoy_l1')
push <- c(us10y_chg='push_us10y_chg_l1', dxy='push_dxy_ret_l1', grisk='push_spx_ret_l1')
for(nm in names(pull)) d[[nm]] <- d[[pull[nm]]]
for(nm in names(push)) d[[nm]] <- d[[push[nm]]]
# standardized versions (pooled z) for comparable betas
zc <- c(names(pull),names(push))
for(v in zc) d[[paste0(v,'_z')]] <- as.numeric(scale(d[[v]]))

cat('================ (A) LEAD-LAG IC SCREEN (pooled corr with capflow) ================\n')
feats <- c('A1_dUS','A9_realrate','E1','E2','E3','B1_yoy','B3','D1_z','D5_yoy','D3_yoy','D4_yoy',
           'I6_yoy','F1c','F3','G1_z','C2_z','E4')
ic <- rbindlist(lapply(feats, function(f){
  l0 <- suppressWarnings(cor(d[[f]], d$capflow, use='complete.obs'))
  fl <- paste0(f,'_l1'); if(is.null(d[[fl]])) fl <- NA
  l1 <- if(!is.na(fl) && !is.null(d[[fl]])) suppressWarnings(cor(d[[fl]], d$capflow, use='complete.obs')) else NA
  n  <- sum(complete.cases(d[[f]], d$capflow))
  data.table(feature=f, IC_contemp=round(l0,3), IC_lag1=round(l1,3), n=n)
}))
ic <- ic[order(-abs(IC_lag1))]
print(ic)
fwrite(ic, 'analysis/results/ic_screen.csv')

pdat <- pdata.frame(as.data.frame(d), index=c('country','ym'))
dk <- function(m, lag=4) coeftest(m, vcov=function(x) vcovSCC(x, maxlag=lag, type='HC0'))
tidy_dk <- function(m, label, lag=4){
  ct <- dk(m, lag); cf <- coef(m)
  data.table(spec=label, term=rownames(ct), beta=round(ct[,1],4), se=round(ct[,2],4),
             t=round(ct[,3],2), p=round(ct[,4],4), n=nobs(m), r2=round(r.squared(m),3))
}
f_main <- function(rhs) as.formula(paste('capflow ~', paste(paste0(rhs,'_z'), collapse=' + ')))

cat('\n================ (B) TWO-WAY FE PANEL (Driscoll-Kraay SE), standardized X ================\n')
S1 <- c('carry','realrate','gdp','cpi','ca')                         # core pull
S2 <- c(S1,'reserves','reer')                                        # +external/valuation
S3 <- c(S2,'ip','cli')                                               # +activity/leading
res_main <- rbindlist(list(), fill=TRUE)
for(s in list(S1=S1,S2=S2,S3=S3)){
  nm <- names(which(sapply(list(S1=S1,S2=S2,S3=S3), identical, s)))
  m <- plm(f_main(s), data=pdat, model='within', effect='twoways')
  print(summary(m)$coefficients[, , drop=FALSE][1:min(3,length(s)),]) # peek
  res_main <- rbind(res_main, tidy_dk(m, nm), fill=TRUE)
}
fwrite(res_main, 'analysis/results/reg_main.csv'); print(res_main)

cat('\n================ (C) PUSH-PULL (country FE only; Driscoll-Kraay) ================\n')
mpp <- plm(as.formula(paste('capflow ~', paste(paste0(c(S2,names(push)),'_z'),collapse=' + '))),
           data=pdat, model='within', effect='individual')
res_pp <- tidy_dk(mpp,'push_pull'); fwrite(res_pp,'analysis/results/reg_pushpull.csv'); print(res_pp)

cat('\n================ (D) DM vs EM split (core, two-way FE, DK) ================\n')
res_split <- rbindlist(lapply(c('DM','EM'), function(g){
  pg <- pdata.frame(as.data.frame(d[mkt==g]), index=c('country','ym'))
  m <- plm(f_main(S2), data=pg, model='within', effect='twoways')
  tidy_dk(m, g)
}), fill=TRUE)
fwrite(res_split,'analysis/results/reg_split.csv'); print(res_split)

cat('\n================ (E) BY-ASSET DV robustness (core pull, two-way FE, DK) ================\n')
res_asset <- rbindlist(lapply(c('fx_app','y10_infl','eq_ret'), function(dv){
  f <- as.formula(paste(dv,'~', paste(paste0(S2,'_z'),collapse=' + ')))
  m <- plm(f, data=pdat, model='within', effect='twoways')
  tidy_dk(m, dv)
}), fill=TRUE)
fwrite(res_asset,'analysis/results/reg_byasset.csv'); print(res_asset)

cat('\n================ SUMMARY STATS ================\n')
ss <- d[, .(n=.N, capflow_mu=round(mean(capflow,na.rm=T),3),
            carry_mu=round(mean(carry,na.rm=T),2), gdp_mu=round(mean(gdp,na.rm=T),2)), by=mkt]
print(ss)
cat('panel:', nrow(d),'obs |',uniqueN(d$country),'countries |',uniqueN(d$ym),'months |',
    as.character(min(d$ym)),'..',as.character(max(d$ym)),'\n')
fwrite(d[, .N, by=.(country,mkt)][order(mkt,country)], 'analysis/results/sample_countries.csv')
cat('DONE\n')
