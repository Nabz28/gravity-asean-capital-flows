suppressMessages({library(data.table); library(plm); library(lmtest); library(sandwich)})
options(width=200)
d <- fread('data/clean/analysis/analysis_panel.csv'); setorder(d,country,ym)
DM <- c('USA','JPN','DEU','GBR','FRA','ITA','CAN','AUS','KOR','SGP','HKG','TWN','EMU')
d[, mkt := ifelse(country %in% DM,'DM','EM')]; d[, F1c := F1-100]
# contemporaneous predictors (note: reserves/REER endogenous-> identification lens only)
mp <- c(carry='A1_dUS', realrate='A9_realrate', gdp='E1', cpi='B1_yoy', ca='D1_z',
        reserves='D5_yoy', reer='I6_yoy', conf='F3', imports='D4_yoy')
for(nm in names(mp)) d[[nm]] <- d[[mp[nm]]]
for(v in names(mp)) d[[paste0(v,'_z')]] <- as.numeric(scale(d[[v]]))
pdat <- pdata.frame(as.data.frame(d), index=c('country','ym'))
dk <- function(m,l=4) coeftest(m, vcov=function(x) vcovSCC(x,maxlag=l,type='HC0'))
tdk <- function(m,lab,l=4){ct<-dk(m,l); data.table(spec=lab,term=rownames(ct),beta=round(ct[,1],4),
   se=round(ct[,2],4),t=round(ct[,3],2),p=round(ct[,4],4),n=nobs(m),r2=round(r.squared(m),3))}

cat('==== CONTEMPORANEOUS two-way FE (DK) — identification lens ====\n')
S <- c('carry','realrate','gdp','cpi','ca','reserves','reer')
mc <- plm(as.formula(paste('capflow ~',paste(paste0(S,'_z'),collapse='+'))),
          data=pdat, model='within', effect='twoways')
res_con <- tdk(mc,'contemp'); fwrite(res_con,'analysis/results/reg_contemp.csv'); print(res_con)

cat('\n==== BETWEEN estimator (cross-country averages) — the carry/risk cross-section ====\n')
mb <- plm(as.formula(paste('capflow ~',paste(paste0(S,'_z'),collapse='+'))),
          data=pdat, model='between')
res_btw <- tidy_b <- {ct<-coeftest(mb); data.table(spec='between',term=rownames(ct),beta=round(ct[,1],4),
   se=round(ct[,2],4),t=round(ct[,3],2),p=round(ct[,4],4),n=nobs(mb),r2=round(r.squared(mb),3))}
fwrite(res_btw,'analysis/results/reg_between.csv'); print(res_btw)

cat('\n==== country-level mean capflow vs mean carry (the cross-section) ====\n')
cs <- d[, .(capflow=mean(capflow,na.rm=T), carry=mean(carry,na.rm=T), reer=mean(I6_yoy,na.rm=T),
            ca=mean(D1_z,na.rm=T), reserves=mean(D5_yoy,na.rm=T)), by=.(country,mkt)][order(carry)]
print(cs)
fwrite(cs,'analysis/results/country_cross_section.csv')
cat('corr(mean carry, mean capflow) =', round(cor(cs$carry,cs$capflow,use='complete.obs'),3),'\n')

cat('\n==== descriptive stats of DV & key X ====\n')
desc <- d[, .(variable=c('capflow','fx_app','y10_infl','eq_ret','carry','realrate','gdp','cpi','ca','reserves','reer'))]
ff <- c('capflow','fx_app','y10_infl','eq_ret','A1_dUS','A9_realrate','E1','B1_yoy','D1_z','D5_yoy','I6_yoy')
st <- rbindlist(lapply(seq_along(ff), function(i){ x<-d[[ff[i]]]
  data.table(variable=desc$variable[i], n=sum(!is.na(x)), mean=round(mean(x,na.rm=T),3),
    sd=round(sd(x,na.rm=T),3), p10=round(quantile(x,.1,na.rm=T),2), p90=round(quantile(x,.9,na.rm=T),2))}))
print(st); fwrite(st,'analysis/results/desc_stats.csv')
cat('DONE2\n')
