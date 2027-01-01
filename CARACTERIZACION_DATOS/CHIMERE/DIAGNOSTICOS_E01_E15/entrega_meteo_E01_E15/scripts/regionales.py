import os
from pathlib import Path
root=Path('/home/dbaez/entrega_meteo_E01_E15')
work=root/'.trabajo'
os.environ['MPLBACKEND']='Agg'
os.environ['MPLCONFIGDIR']=str(work/'mpl')
import ast, gzip, csv, io, shlex, sys, subprocess, textwrap
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd
import netCDF4 as nc
from scipy.stats import pearsonr
import matplotlib.pyplot as plt
import matplotlib.dates as md
from matplotlib.colors import BoundaryNorm
from matplotlib.backends.backend_pdf import PdfPages
from fnl import episodes, frame_times, drawing, reuse_e10

home=Path('/home/dbaez')
project='/opt/apps/chimere/projects/paraguay_fire_2024'
zone=ZoneInfo('America/Asuncion')
cutoff=pd.Timestamp('2020-05-01',tz='UTC')
archive=home/'estructura_3d_E01_E15_20261228'
metric=home/'pm25_ml_experiment/03_data_curated/era5_blh_asu_hourly.parquet'
station=home/'tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz'
fiuna=home/'pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D'
stations=home/'investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/estaciones_fiuna.tsv'
st=pd.read_csv(stations,sep='\t').set_index('id').loc[2:10]
coord=[(i,r.latitud,r.longitud) for i,r in st.iterrows()]
e10=home/'entrega_E10_meteo'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5,'pdf.fonttype':42,'axes.spines.top':False,
 'axes.spines.right':False,'axes.edgecolor':'#9dafb8','axes.labelcolor':'#263b46','text.color':'#142d3a'})
g=9.80665;rd=287.05;cp=1004.5
z_grid=np.arange(0,5001,25)
old=Path('/tmp/e10_meteo_entrega_20260302.py')
source=old.read_text()
tree=ast.parse(source)
tree.body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('rh','surface','direct','interp_column')]
exec(compile(tree,str(old),'exec'))
helper=ast.unparse(tree)

names=['temperatura','hr','pnm','u','v','capa_limite']
wrf_io=r"""
import numpy as np,netCDF4 as nc,pandas as pd
from pathlib import Path
import sys,json,io
g=9.80665;rd=287.05;cp=1004.5
z_grid=np.arange(0,5001,25)
"""
wrf_io+=helper
wrf_io+=r"""

typ,ep,a,b,base,coord=sys.argv[1:]
base=Path(base)
coord=json.loads(coord)
start=pd.Timestamp(a)
stop=pd.Timestamp(b)
if typ=='wrf':
    days=list(pd.date_range(start,stop,inclusive='left'))
    take_maps=ep!='E10'
    xx=[];zz=[];maps=[]
    all_days=[];map_days=[]
    roots=[Path(str(base).replace('/opt/apps','/opt/data',1)),base]
    for q in roots:
        if q.exists():break
    for day in days:
        candidates=[]
        for q in roots:
            for d in (q/'06_wrf/WRF_EPISODIC_2019_2020').glob(f'{ep}_*'):
                candidates.extend(d/sub/f'wrfout_d01_{day:%Y-%m-%d}_00:00:00' for sub in ('run','rebuild'))
        opened=False
        errors=[]
        for f in list(dict.fromkeys(candidates)):
            if not f.is_file():continue
            try:
                with nc.Dataset(f,'r') as ds:
                    tt=pd.to_datetime(nc.chartostring(ds['Times'][:]),format='%Y-%m-%d_%H:%M:%S',utc=True)
                    want=pd.date_range(day,periods=24,freq='h')
                    inds=pd.Index(tt).get_indexer(want)
                    if not (inds>=0).all():raise ValueError(f'{len(tt)} estados incompletos')
                    lat,lon=[np.asarray(ds[v][0],dtype='d') for v in ('XLAT','XLONG')]
                    j,i=np.unravel_index(((lat+25.2399)**2+(lon+57.5191)**2).argmin(),lat.shape)
                    points=[]
                    keys=('T2','Q2','PSFC','HGT','U10','V10','COSALPHA','SINALPHA','PBLH')
                    for y,x in ((j,i),(77,119)):
                        z1=[np.asarray(ds[v][inds,y,x],dtype='d') for v in keys]
                        points.append(np.column_stack([*surface(*z1[:-1]),z1[-1]]))
                    q2=[np.asarray(ds[v][inds,j,i],dtype='d') for v in keys]
                    tc,hr,p0,ue0,ve0=surface(*q2[:-1])
                    get=lambda v,jj=j,ii=i:np.asarray(ds[v][inds,:,jj,ii],dtype='d')
                    zg=(get('PH')+get('PHB'))/g
                    z=(zg[:,:-1]+zg[:,1:])/2-q2[3][:,None]
                    p=get('P')+get('PB')
                    temp=(get('T')+300)*(p/100000)**(rd/cp)-273.15
                    humid=rh(temp,get('QVAPOR'),p)
                    u=(get('U')+get('U',ii=i+1))/2
                    v=(get('V')+get('V',jj=j+1))/2
                    ue=u*q2[6][:,None]-v*q2[7][:,None]
                    ve=u*q2[7][:,None]+v*q2[6][:,None]
                    prof=np.stack([np.column_stack([interp_column(z[k],a[k],b[k],r)
                                  for a,b,r in zip((temp,humid,ue,ve),(tc,hr,ue0,ve0),(2,2,10,10))]) for k in range(24)])
                    local_maps=[]
                    if take_maps:
                        for h in (0,12):
                            k=inds[h]
                            vals=[np.asarray(ds[v][k],dtype='d') for v in keys[:-1]]
                            t,_,mslp,u10,v10=surface(*vals)
                            local_maps.append(np.stack((vals[3],mslp,t,u10,v10)).astype('float32'))
                    xx.append(np.stack(points,axis=1))
                    zz.append(prof)
                    all_days.extend(want.astype(str))
                    if take_maps:
                        maps.extend(local_maps);map_days.extend(want[[0,12]].astype(str))
                    opened=True
                    break
            except Exception as ex:errors.append(f'{f}: {ex}')
        if not opened: print(ep,str(day),'; '.join(errors) or 'sin WRF',file=sys.stderr,flush=True)
    if not xx:raise RuntimeError(f'{ep}: sin archivos WRF')
    np.savez_compressed(sys.stdout.buffer,t=np.array(all_days),mt=np.array(map_days),met=np.concatenate(xx),
                        prof=np.concatenate(zz).astype('float32'),maps=np.array(maps),lat=lat,lon=lon)
elif typ=='pm':
    days=list(pd.date_range(start,stop,inclusive='left'))
    rec=[];tall=[];cell=None
    for day in days:
        if ep=='E03' and day>=pd.Timestamp('2019-09-12',tz='UTC'):continue
        f=base/'08_chimere_runs_2019_2020'/f'chim_paraguay_fnl_cams_gfas_{day:%Y%m%d}00_24_out.nc'
        if not f.is_file():
            print(ep,'sin CHIMERE',str(day),str(f),file=sys.stderr,flush=True)
            continue
        with nc.Dataset(f,'r') as d:
            t=pd.to_datetime(np.asarray(d['Times'][:],dtype='int64').astype(str),
                format='%Y%m%d%H%M%S',utc=True)
            if cell is None:
                x,y=[np.asarray(d[v][:]) for v in ('nav_lat','nav_lon')]
                cell={i:np.unravel_index(((x-a)**2+(y-b)**2).argmin(),x.shape) for i,a,b in coord}
            vec={c:np.ma.filled(d['PM25'][:,0,*c],np.nan).astype('float64') for c in set(cell.values())}
            rec.append(np.column_stack([vec[c] for c in cell.values()]))
            tall.extend(t.astype(str))
    if not rec:raise RuntimeError(f'{ep}: sin archivos CHIMERE')
    np.savez_compressed(sys.stdout.buffer,t=np.array(tall),pm=np.concatenate(rec))
"""

def script_run(e,kind,node):
    ep=e['episodio']
    target=work/f'{ep}_{kind}.npz'
    if target.exists():return target
    pend=target.with_suffix('.part')
    args=[kind,ep,e['inicio']+'T00:00:00Z',e['fin_exclusivo']+'T00:00:00Z',project,
          __import__('json').dumps(coord if kind=='pm' else [])]
    if node:
        remote=['/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python','-B','-',*args]
        command=['ssh','-o','BatchMode=yes','-o','ConnectTimeout=15','compute-0-0',
                 'PYTHONNOUSERSITE=1 '+shlex.join(remote)]
    else:command=[sys.executable,'-B','-',*args]
    with pend.open('wb') as f:
        result=subprocess.run(command,input=wrf_io.encode(),stdout=f,stderr=subprocess.PIPE,timeout=540)
    stderr=result.stderr.decode().strip()
    if stderr:print(stderr,flush=True)
    if result.returncode:raise RuntimeError(stderr or f'{ep} {kind} proceso {result.returncode}')
    with np.load(pend) as d: assert len(d['t'])>0
    pend.replace(target)
    return target

def prefetch(e):
    ep=e['episodio']
    wrf_remote=ep in {f'E{i:02}' for i in [1,2,3,4,5,6,7,14,15]}
    try: wf=script_run(e,'wrf',wrf_remote)
    except Exception: wf=script_run(e,'wrf',not wrf_remote)
    pm=None;error=None
    if int(ep[1:])<=10:
        pm_remote=ep not in {'E08','E10'}
        try:pm=script_run(e,'pm',pm_remote)
        except Exception as first:
            try:pm=script_run(e,'pm',not pm_remote)
            except Exception as alt:error=f'{ep} · PM₂,₅ urbano FIUNA · {first} / {alt}'
    return wf,pm,error

def read_observed(a,b,idx):
    assert b<=cutoff
    rows=[]
    lo=a.strftime('%Y-%m-%d')
    hi=b.strftime('%Y-%m-%d')
    with gzip.open(station,'rt') as f:
        for row in csv.DictReader(f):
            date=row['time'][:10]
            if date>=hi:break
            if date>=lo:rows.append(row)
    o=pd.DataFrame(rows)
    index=pd.to_datetime(o['time'],utc=True)
    keep={'temp':'temperatura_86218_c','rhum':'hr_86218_pct','pres':'pnm_86218_hpa','wspd':'rapidez_86218_ms','wdir':'direccion_86218_deg'}
    o=o[list(keep)].apply(pd.to_numeric,errors='coerce').rename(columns=keep)
    o.index=index
    o['rapidez_86218_ms']/=3.6
    era=pd.read_parquet(metric,columns=['datetime_utc','blh_m'],filters=[('datetime_utc','>=',a),('datetime_utc','<',b)])
    era=era.set_index('datetime_utc').blh_m.rename('capa_limite_era5_m')
    return o.reindex(idx).join(era)

def pm_fiuna(a,b,idx,path):
    assert b<=cutoff
    with np.load(path) as m:
        t=pd.to_datetime(m['t'],utc=True)
        raw=pd.DataFrame(m['pm'],index=t,columns=list(st.index))
    grid=idx.union(pd.DatetimeIndex([b])).sort_values()
    raw=raw.reindex(grid)
    hmod=(raw+raw.shift(-1))/2
    hourly={}
    for i in st.index:
        f=pd.read_parquet(fiuna/f'Estacion{i}.parquet',columns=['utc','pm25'],filters=[('utc','>=',a),('utc','<',b)])
        f['pm25']=pd.to_numeric(f['pm25'],errors='coerce')
        f=f[np.isfinite(f['pm25'])].copy()
        f['h']=pd.to_datetime(f.utc,utc=True).dt.floor('h')
        q=f.groupby('h').pm25.agg(['count','mean'])
        hourly[i]=q['mean'].where(q['count']>=6)
    hobs=pd.DataFrame(hourly).reindex(idx)
    hmod=hmod.reindex(idx)
    paired=hobs.notna()&hmod.notna()
    n=paired.sum(axis=1)
    series=pd.DataFrame({'pm25_fiuna_mediana_ug_m3':hobs.where(paired).median(axis=1).where(n>=5),
         'pm25_chimere_mediana_mismas_estaciones_ug_m3':hmod.where(paired).median(axis=1).where(n>=5),
         'pm25_estaciones_pareadas':n,'pm25_evaluacion_principal':(n>=5)&(idx>=a+pd.Timedelta(hours=24))})
    return series

def daily_summary(m,jet):
    grouped=m.assign(fecha=m.index.tz_convert(zone).date).groupby('fecha')
    days=[]
    for day,f in grouped:
        t=f['temperatura_centro_wrf_c']; h=f['hr_centro_wrf_pct']; p=f['pnm_centro_wrf_hpa']
        s=f['rapidez_centro_wrf_ms']; uu=f['u_centro_wrf_ms'].mean(); vv=f['v_centro_wrf_ms'].mean()
        mag=np.hypot(uu,vv)
        direction=round(float(direct(uu,vv)),3) if np.isfinite(mag) and mag>1e-8 else np.nan
        inv=f['inversion_centro_wrf']; pm=f['pm25_chimere_centro_ug_m3']
        noct=jet.get(str(day), (np.nan,np.nan,np.nan))
        hv=int(s.notna().sum())
        local_a=pd.Timestamp(day,tz=zone)
        local_b=pd.Timestamp(day+pd.Timedelta(days=1),tz=zone)
        total=int((local_b-local_a)/pd.Timedelta(hours=1))
        days.append([day,len(f),total,hv,t.max(),t.min(),h.mean(),p.mean(),s.mean(),direction,
            int(s.lt(1.5).sum()) if hv else np.nan,int(inv.eq(1).sum()) if inv.notna().any() else np.nan,int(inv.notna().sum()),
            *noct, (noct[0]>=12) if np.isfinite(noct[0]) else pd.NA,int(pm.count()),pm.median(),pm.max()])
    return pd.DataFrame(days,columns='fecha_local horas_episodio horas_dia_civil horas_wrf temperatura_max_c temperatura_min_c humedad_media_pct pnm_media_hpa rapidez_media_ms direccion_vector_media_grados horas_calma horas_inversion horas_con_diagnostico_inversion max_rapidez_bajo_1500m_03local_ms altura_del_maximo_m direccion_del_maximo_grados chorro_nocturno horas_pm25_simulado pm25_simulado_mediana_ug_m3 pm25_simulado_max_ug_m3'.split())

def archived(ep,idx):
    d=archive/'salidas'/ep/'serie_columna_asuncion.tsv'
    x=pd.read_csv(d,sep='\t')
    x.index=pd.to_datetime(x.hora_utc,utc=True)
    s=x[['tiene_inversion','pm25_superficie_ug_m3']].rename(columns={'tiene_inversion':'inversion_centro_wrf','pm25_superficie_ug_m3':'pm25_chimere_centro_ug_m3'})
    jet={}
    for t in idx[idx.tz_convert(zone).hour==3]:
        a=t.floor('6h')
        f=archive/'datos'/f'{ep}_{a:%Y%m%d%H}.npz'
        with np.load(f) as b:
            k=np.flatnonzero(b['t']==t.strftime('%Y%m%d%H')).item()
            z,u,v=[b[n][k] for n in ('asu_z','asu_u','asu_v')]
        q=np.hypot(u,v)
        n=np.flatnonzero((z>0)&(z<1500)&np.isfinite(q))
        if len(n)==0:continue
        j=n[np.argmax(q[n])]
        jet[str(t.tz_convert(zone).date())]=(float(q[j]),float(z[j]),float(direct(u[j],v[j])))
    return s.reindex(idx),jet

metpairs=[
 ('Temperatura a 2 m','°C','temperatura_wrf_c','temperatura_86218_c'),
 ('Humedad relativa a 2 m','%','hr_wrf_pct','hr_86218_pct'),
 ('Presión al nivel del mar','hPa','pnm_wrf_hpa','pnm_86218_hpa'),
 ('Rapidez del viento a 10 m','m/s','rapidez_wrf_ms','rapidez_86218_ms'),
 ('Procedencia del viento a 10 m','°','direccion_wrf_deg','direccion_86218_deg'),
 ('Altura de capa límite','m','capa_limite_wrf_m','capa_limite_era5_m')]
pmpair=('PM₂.₅ urbano','µg/m³','pm25_chimere_mediana_mismas_estaciones_ug_m3','pm25_fiuna_mediana_ug_m3')
def biases(m):
    rows=[]
    for k,(label,unit,a,b) in enumerate(metpairs+([pmpair] if pmpair[-1] in m else [])):
        q=m[[a,b]].dropna()
        if k==4:q=q.loc[m.loc[q.index,'rapidez_86218_ms']>=.5]
        if k==6:q=q.loc[m.loc[q.index,'pm25_evaluacion_principal'].eq(True)]
        d=q[a]-q[b]
        if k==4:
            d=(d+180)%360-180
            avg=np.degrees(np.angle(np.exp(1j*np.deg2rad(d)).mean())) if len(d) else np.nan
        else:avg=d.mean()
        r=pearsonr(q[a],q[b]).statistic if k!=4 and len(q)>2 and (q.std()>0).all() else np.nan
        rows.append([label,unit,'ERA5' if k==5 else ('LME–FIUNA' if k==6 else 'OMM 86218'),len(q),avg,d.abs().mean(),np.sqrt((d**2).mean()),r])
    return pd.DataFrame(rows,columns='variable unidad referencia pares sesgo_simulado_menos_referencia mae rmse pearson_r'.split())

def ticks(ax,start,stop):
    days=(stop-start).days
    ax.xaxis.set_major_locator(md.DayLocator(interval=1 if days<=8 else 2 if days<=19 else 4,tz=zone))
    ax.xaxis.set_major_formatter(md.DateFormatter('%d/%m',tz=zone))
    ax.set_xlim(start,stop)
    ax.set_xlabel('Fecha de Asunción')

def profiles(prof,t,dest):
    fig,axes=plt.subplots(4,1,figsize=(12.1,8.4),sharex=True,sharey=True)
    fig.subplots_adjust(left=.105,right=.91,top=.979,bottom=.085,hspace=.19)
    speed=np.hypot(prof[:,:,2],prof[:,:,3])
    def limits(x,step):
        if not np.isfinite(x).any():return np.arange(0,3*step,step)
        a=step*np.floor(np.nanmin(x)/step);b=step*np.ceil(np.nanmax(x)/step)
        return np.arange(a,b+step,step)
    fields=[
     (prof[:,:,0],limits(prof[:,:,0],2.5),'turbo','Temperatura (°C)'),
     (prof[:,:,1],np.arange(0,101,10),'GnBu','Humedad relativa (%)'),
     (speed,limits(speed,3),'magma_r','Rapidez (m/s)'),
     (direct(prof[:,:,2],prof[:,:,3]),np.linspace(0,360,17),'twilight_shifted','Procedencia del viento')]
    for k,(ax,(vals,lev,cmap,lab)) in enumerate(zip(axes,fields)):
        pc=ax.pcolormesh(t,z_grid/1000,vals.T,shading='nearest',cmap=cmap,
                         norm=BoundaryNorm(lev,plt.get_cmap(cmap).N,clip=True),rasterized=True)
        cb=fig.colorbar(pc,ax=ax,fraction=.029,pad=.015,label=lab)
        if k==3:cb.set_ticks([0,90,180,270,360],labels=['N','E','S','O','N'])
        ax.set(ylim=(0,5),yticks=[0,1,3,5],ylabel='km sobre el terreno')
        ax.tick_params(length=0)
    ticks(axes[-1],t[0],t[-1]+pd.Timedelta(hours=1))
    fig.savefig(dest,dpi=150);plt.close(fig)

def point_figure(m,dest,dev):
    pairs=metpairs+([pmpair] if dev and pmpair[-1] in m else [('PM₂.₅ en Asunción','µg/m³','pm25_chimere_centro_ug_m3','')])
    f,axes=plt.subplots(len(pairs),1,figsize=(12.1,10.0),sharex=True)
    f.subplots_adjust(left=.135,right=.98,top=.93,bottom=.066,hspace=.26)
    from matplotlib.lines import Line2D
    legend=[Line2D([],[],c='#a64a2c',ls='--',label='Simulado')]
    if dev:
        legend += [Line2D([],[],c='#116c80',label='Observado'),Line2D([],[],c='#504287',label='ERA5 · capa límite')]
    f.legend(handles=legend,loc='upper right',bbox_to_anchor=(.986,.977),ncol=len(legend),frameon=False)
    for i,(ax,(label,unit,a,b)) in enumerate(zip(axes,pairs)):
        if i==4:
            ax.scatter(m.index,m[a],s=6,c='#a64a2c')
            if dev:
                ok=m['rapidez_86218_ms']>=.5
                ax.scatter(m.index[ok],m.loc[ok,b],s=6,c='#116c80')
            ax.set(ylim=(0,360),yticks=[0,90,180,270,360],yticklabels=['N','E','S','O','N'])
        else:
            ax.plot(m.index,m[a],lw=1.05,ls='--',c='#a64a2c')
            if dev and b in m:ax.plot(m.index,m[b],lw=1.05,c='#504287' if i==5 else '#116c80')
        ax.set_ylabel(label.replace(' a 2 m','').replace(' a 10 m','').replace('Presión al nivel del mar','Presión al nivel\ndel mar').replace('Procedencia del viento','Procedencia\ndel viento').replace('Altura de capa límite','Altura de\ncapa límite')+'\n'+unit)
        ax.grid(axis='y',color='#e2eaed',lw=.65);ax.tick_params(length=0)
    ticks(axes[-1],m.index[0],m.index[-1]+pd.Timedelta(hours=1))
    f.savefig(dest,dpi=150);plt.close(f)

def main(e,prepared):
    ep=e['episodio']; dest=root/ep;dest.mkdir(exist_ok=True)
    dev=int(ep[1:])<=10
    a=pd.Timestamp(e['inicio'],tz='UTC');b=pd.Timestamp(e['fin_exclusivo'],tz='UTC')
    ix=pd.date_range(a,b,freq='h',inclusive='left')
    wf,pm,error=prepared
    if error:raise RuntimeError(f'No hay comparación PM₂,₅ · {error}')
    problems=[]
    with np.load(wf) as w:
        x=pd.to_datetime(w['t'],utc=True)
        loc=w['met']
        x2=pd.Index(x).get_indexer(ix)
        prof=np.full((len(ix),len(z_grid),4),np.nan,dtype='float32')
        valid=x2>=0
        prof[valid]=w['prof'][x2[valid]]
        if not valid.all():problems.append((ep,'horas WRF ausentes',int((~valid).sum())))
        c1=['temperatura_wrf_c','hr_wrf_pct','pnm_wrf_hpa','u_wrf_ms','v_wrf_ms','capa_limite_wrf_m']
        c2=['temperatura_centro_wrf_c','hr_centro_wrf_pct','pnm_centro_wrf_hpa','u_centro_wrf_ms','v_centro_wrf_ms','capa_limite_centro_wrf_m']
        m=pd.DataFrame(np.column_stack((loc[:,0,:],loc[:,1,:])),index=x,columns=c1+c2).reindex(ix)
        for stem in ('','centro_'):
            u=m[f'u_{stem}wrf_ms'];v=m[f'v_{stem}wrf_ms']
            m[f'rapidez_{stem}wrf_ms']=np.hypot(u,v)
            m[f'direccion_{stem}wrf_deg']=direct(u,v)
        localmap=dest/'mapas_wrf_isobaras_12h.pdf'
        if not localmap.exists():
            temp_map=work/f'{ep}_mapas_wrf_preparacion.pdf'
            with PdfPages(temp_map) as pdf:
                if ep=='E10':reuse_e10('WRF',frame_times(e),pdf)
                else:
                    lat,lon=w['lat'],w['lon']
                    for stamp,field in zip(pd.to_datetime(w['mt'],utc=True),w['maps']):
                        drawing(stamp.to_pydatetime().replace(tzinfo=None),'WRF',(lat,lon,*field),pdf)
                    if len(w['mt'])!=len(frame_times(e)):problems.append((ep,'mapas WRF ausentes',len(frame_times(e))-len(w['mt'])))
            temp_map.replace(localmap)
    snapshots, jet=archived(ep,ix)
    m=m.join(snapshots)
    if dev:
        obs=read_observed(a,b,ix)
        m=m.join(obs)
        m=m.join(pm_fiuna(a,b,ix,pm))
        bs=biases(m)
        bs.to_csv(dest/'sesgos_asuncion.csv',index=False,float_format='%.6g')
        print(ep,'pares PM₂,₅',int(m.pm25_estaciones_pareadas.ge(5).sum()),int(m.pm25_evaluacion_principal.sum()),flush=True)
    mdaily=daily_summary(m,jet)
    mdaily.to_csv(dest/'tabla_diaria_asuncion.csv',index=False,float_format='%.6g')
    m.insert(0,'hora_asuncion',m.index.tz_convert(zone).strftime('%Y-%m-%d %H:%M:%S%z'))
    m.index.name='hora_utc'
    m.to_csv(dest/'serie_horaria_asuncion.csv',float_format='%.7g')
    profiles(prof,m.index,dest/'altura_tiempo_5000m.pdf')
    point_figure(m,dest/'serie_horaria_asuncion.pdf',dev)
    print('REGIONALES',ep,len(m),len(mdaily),flush=True)
    return problems

def run():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--solo',nargs='*');a=ap.parse_args()
    requested=[e for e in episodes if not a.solo or e['episodio'] in a.solo]
    fail=work/('regionales_fallos.tsv' if not a.solo else 'regionales_reintento.tsv')
    with fail.open('w') as log,ThreadPoolExecutor(max_workers=2) as pool:
        log.write('episodio\tproducto\tmotivo\n')
        futures={e['episodio']:pool.submit(prefetch,e) for e in requested}
        for e in requested:
            ep=e['episodio']
            try:
                p=main(e,futures[ep].result())
                for row in p:log.write('\t'.join(map(str,row))+'\n')
            except Exception as exc:
                import traceback
                traceback.print_exc()
                log.write(f'{ep}\tpaquete local\t{exc!s}\n')
            log.flush()

if __name__=='__main__':run()
