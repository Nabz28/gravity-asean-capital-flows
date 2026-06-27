# ==========================================================================
# Gravity: publication figures (base R, clean three-line journal aesthetic)
# Writes PNGs to analysis/figures/
# ==========================================================================
suppressMessages(library(data.table))
RES <- 'analysis/results'; FIG <- 'analysis/figures'
dir.create(FIG, showWarnings=FALSE, recursive=TRUE)
INK <- '#111111'; ACC <- '#1f4e79'; ACC2 <- '#9e2a2b'; GRY <- '#9aa0a6'
op_base <- function() par(family='serif', col.axis=INK, col.lab=INK, col.main=INK,
  fg=INK, mar=c(4.4,4.6,2.6,1.2), mgp=c(2.7,0.7,0), cex.axis=0.95, cex.lab=1.05, las=1, tcl=-0.3)
PX <- function(f) file.path(FIG, f)
sefromp <- function(b,p){ p<-pmin(pmax(p,1e-8),0.999999); z<-qnorm(1-p/2); ifelse(z>0, abs(b)/z, NA) }

LB <- c(carry='Carry (policy rate - US)', realrate='Real policy rate', gdp='GDP growth',
        cpi='CPI inflation', ca='Current account', reserves='Reserve growth', reer='REER change',
        imports='Import growth', exports='Export growth', cli='OECD leading ind.', debt='Govt debt/GDP')
lab <- function(k) ifelse(k %in% names(LB), LB[k], k)

# ---------------- FIG 1: carry vs inflow cross-section ----------------
cs <- fread(file.path(RES,'country_cross_section.csv'))
cs <- cs[is.finite(carry) & is.finite(capflow)]
png(PX('fig1_cross_section.png'), width=2200, height=1500, res=210); op_base()
isDM <- cs$mkt=='DM'
plot(cs$carry, cs$capflow, type='n', xlab='Average carry: policy rate minus US (percentage points)',
     ylab='Average capital-inflow index', main='')
grid(col='grey88', lty=1); abline(h=0, col=GRY, lwd=1)
fit <- lm(capflow ~ carry, data=cs); xx <- range(cs$carry)
abline(fit, col=ACC2, lwd=2.2)
points(cs$carry[isDM], cs$capflow[isDM], pch=19, col=ACC, cex=1.25)
points(cs$carry[!isDM], cs$capflow[!isDM], pch=17, col='#c98a00', cex=1.25)
text(cs$carry, cs$capflow, cs$country, pos=3, offset=0.35, cex=0.62, col=INK)
r <- cor(cs$carry, cs$capflow)
legend('topright', bty='n', cex=0.95, pch=c(19,17), col=c(ACC,'#c98a00'),
       legend=c('Advanced','Emerging'))
text(par('usr')[2]-0.02*diff(par('usr')[1:2]), par('usr')[3]+0.10*diff(par('usr')[3:4]),
     sprintf('cross-sectional r = %.2f', r), adj=1, cex=1.1, font=2, col=ACC2)
title(main='Figure 1. High-carry economies attract less durable capital', cex.main=1.1, adj=0)
dev.off(); cat('fig1 ok | r =', round(r,3), '\n')

# ---------------- FIG 2: coefficient forest (main S2 FE) ----------------
main <- fread(file.path(RES,'reg_main.csv')); s2 <- main[spec=='S2']
s2[, key := sub('_z$','',term)]
ord <- c('ca','reserves','reer','cpi','gdp','realrate','carry')
s2 <- s2[match(ord, key)]; s2 <- s2[!is.na(beta)]
lo <- s2$beta-1.96*s2$se; hi <- s2$beta+1.96*s2$se
png(PX('fig2_forest.png'), width=2200, height=1450, res=210); par(family='serif', mar=c(4.4,11,2.6,1.2), mgp=c(2.7,0.7,0), las=1, fg=INK, tcl=-0.3, cex.axis=0.95)
yy <- seq_len(nrow(s2)); xr <- range(c(lo,hi,0))*1.15
plot(s2$beta, yy, xlim=xr, ylim=c(0.5,nrow(s2)+0.5), yaxt='n', xlab='Standardised coefficient (one-SD effect on inflow index)', ylab='', main='')
abline(v=0, col=ACC2, lwd=1.6, lty=2)
segments(lo, yy, hi, yy, col=INK, lwd=2)
sig <- s2$p<0.10
points(s2$beta, yy, pch=21, bg=ifelse(sig, ACC, 'white'), col=INK, cex=1.6, lwd=1.5)
axis(2, at=yy, labels=lab(s2$key), tick=FALSE, cex.axis=0.98)
text(s2$beta, yy+0.32, sprintf('%.3f%s', s2$beta, ifelse(s2$p<0.01,'***',ifelse(s2$p<0.05,'**',ifelse(s2$p<0.10,'*','')))), cex=0.72, col=INK)
title(main='Figure 2. Within-country drivers of capital inflows (two-way FE, Driscoll-Kraay 95% CI)', cex.main=1.02, adj=0)
dev.off(); cat('fig2 ok\n')

# ---------------- FIG 3: IC by lead-lag horizon ----------------
ic <- fread(file.path(RES,'ic_horizon.csv'))
top <- ic[order(-abs(IC_h1))][1:6]
png(PX('fig3_ic_horizon.png'), width=2200, height=1450, res=210); op_base()
M <- as.matrix(top[, .(IC_h0,IC_h1,IC_h2,IC_h3)]); h <- 0:3
cols <- c(ACC, ACC2, '#c98a00', '#2e7d32', '#6a1b9a', '#00838f')
matplot(h, t(M), type='b', pch=19, lwd=2, lty=1, col=cols, xaxt='n',
        xlab='Predictive horizon (months the driver leads the inflow)', ylab='Information coefficient (pooled correlation)', main='')
grid(col='grey88'); abline(h=0, col=GRY)
axis(1, at=h, labels=paste0('t-',h))
legend('topright', bty='n', cex=0.85, lwd=2, col=cols, pch=19, legend=lab(top$driver))
title(main='Figure 3. Information coefficient of leading drivers by horizon', cex.main=1.05, adj=0)
dev.off(); cat('fig3 ok\n')

# ---------------- FIG 4: subsample stability (current account) ----------------
ss <- fread(file.path(RES,'subsample.csv'))
se <- sefromp(ss$beta_ca, ss$p_ca); lo<-ss$beta_ca-1.96*se; hi<-ss$beta_ca+1.96*se
png(PX('fig4_subsample.png'), width=2200, height=1500, res=210); par(family='serif', mar=c(9.2,4.8,2.6,1.2), mgp=c(2.9,0.8,0), las=1, fg=INK, tcl=-0.3, cex.axis=0.95)
xx <- seq_len(nrow(ss)); yr<-range(c(lo,hi,0))*1.15
plot(xx, ss$beta_ca, xlim=c(0.5,nrow(ss)+0.5), ylim=yr, xaxt='n', xlab='', ylab='Current-account coefficient (standardised)', main='', pch=19, col=ACC, cex=1.5)
abline(h=0, col=ACC2, lwd=1.6, lty=2); grid(col='grey88', lty=1)
segments(xx, lo, xx, hi, col=INK, lwd=2); points(xx, ss$beta_ca, pch=19, col=ifelse(ss$beta_ca>0,ACC,ACC2), cex=1.6)
axis(1, at=xx, labels=ss$era, las=2, cex.axis=0.82)
title(main='Figure 4. Current-account effect across market regimes (sign flips only in the GFC/EZ crisis)', cex.main=0.98, adj=0)
dev.off(); cat('fig4 ok\n')

# ---------------- FIG 5: global inflow proxy over time ----------------
d <- fread('data/clean/analysis/analysis_panel.csv')
g <- d[!is.na(capflow), .(m=mean(capflow,na.rm=TRUE), .N), by=ym][order(ym)]
g[, dt := as.Date(paste0(ym,'-01'))]
g[, sm := frollmean(m, 3, align='center', fill=NA)]
png(PX('fig5_timeseries.png'), width=2300, height=1320, res=210); op_base()
plot(g$dt, g$m, type='n', xlab='', ylab='Cross-country average inflow index', main='')
shade <- function(a,b,col='#ff7043') rect(as.Date(a), par('usr')[3], as.Date(b), par('usr')[4], col=adjustcolor(col,0.12), border=NA)
shade('2008-07-01','2009-06-01'); shade('2011-07-01','2012-07-01','#8e24aa'); shade('2013-05-01','2013-12-01','#3949ab'); shade('2020-02-01','2020-06-01','#ff7043')
abline(h=0, col=GRY)
lines(g$dt, g$m, col=adjustcolor(GRY,0.8), lwd=0.8)
lines(g$dt, g$sm, col=ACC, lwd=2.2)
text(as.Date('2008-12-01'), par('usr')[4]*0.92, 'GFC', cex=0.8, col=ACC2)
text(as.Date('2012-01-01'), par('usr')[4]*0.92, 'EZ crisis', cex=0.8, col='#8e24aa')
text(as.Date('2020-03-15'), par('usr')[3]*0.92, 'COVID', cex=0.8, col=ACC2)
title(main='Figure 5. Global capital-inflow pressure, 1997-2026 (3-month moving average)', cex.main=1.04, adj=0)
dev.off(); cat('fig5 ok\n')

# ---------------- FIG 6: DM vs EM driver betas ----------------
sp <- fread(file.path(RES,'reg_split.csv')); sp[, key := sub('_z$','',term)]
keys <- c('carry','realrate','gdp','ca','reserves','reer')
dm <- sp[spec=='DM'][match(keys,key)]; em <- sp[spec=='EM'][match(keys,key)]
png(PX('fig6_dm_em.png'), width=2200, height=1450, res=210); par(family='serif', mar=c(4.4,10.5,2.6,1.2), mgp=c(2.7,0.7,0), las=1, fg=INK, tcl=-0.3, cex.axis=0.95)
M <- rbind(EM=em$beta, DM=dm$beta)
bp <- barplot(M, beside=TRUE, horiz=TRUE, names.arg=lab(keys), col=c('#c98a00',ACC), border=NA,
              xlab='Standardised coefficient on inflow index', xlim=range(c(M,0))*1.2)
abline(v=0, col=INK)
pv <- rbind(em$p, dm$p); st <- ifelse(pv<0.01,'***',ifelse(pv<0.05,'**',ifelse(pv<0.10,'*','')))
text(as.vector(M)+ifelse(as.vector(M)>=0,0.004,-0.004), as.vector(bp), as.vector(st), cex=0.9, col=INK, pos=ifelse(as.vector(M)>=0,4,2))
legend('bottomright', bty='n', fill=c('#c98a00',ACC), legend=c('Emerging','Advanced'), cex=0.95)
title(main='Figure 6. Driver sensitivities differ by market group (two-way FE)', cex.main=1.04, adj=0)
dev.off(); cat('fig6 ok\n')
cat('ALL FIGURES DONE ->', FIG, '\n')
