"""Comprueba dif, auc y spe con datos sinteticos de respuesta conocida."""
import sys; sys.dont_write_bytecode=True
import importlib,numpy as np,pandas as pd; m=importlib.import_module('03_comparar'); m.REP=300
r=np.random.default_rng(1); ix=pd.date_range('2019-04-01','2020-04-30 23:00',freq='h'); n=len(ix)
dd=np.repeat(r.normal(size=n//24+1),24)[:n]; mes=ix.strftime('%Y-%m'); em=pd.Series(r.normal(size=len(set(mes))),index=sorted(set(mes)))[mes].values
d=pd.DataFrame({'f5':np.clip(4+3*dd+2*em+r.normal(size=n),0,None),'mes':mes,'h3':ix.hour//3,'viento':r.choice(['a','b'],n)},index=ix); d['c5']=r.permutation(d.f5.values)
rd=np.repeat(r.normal(size=n//24+1),24)[:n]; d['y']=.3*(d.f5>=4)+1.5*em+.5*rd; d['y0']=1.5*em+.5*rd
for y in('y','y0'):
  a,c=m.dif(d,y,['f5','c5'],['mes','h3','viento'],6,2,2); print(y,round(a[0],3),m.ic(a[1]).round(3),'control',round(c[0],3),m.ic(c[1]).round(3),a[2:5])
p=pd.Series(r.random(n)<.03*np.exp(.5*dd),index=ix)
for es in(None,['mes','h3']): print('auc',m.auc(d,'f5',p,~p,es))
from scipy.stats import mannwhitneyu; print('control mw',mannwhitneyu(d.f5[p],d.f5[~p]).statistic/(p.sum()*(~p).sum()))
print(m.spe(d.iloc[::20],'f5','y',False)[0],d.iloc[::20][['f5','y']].corr('spearman').iloc[0,1],m.spe(d.iloc[::20],'f5','y',True))
