from pathlib import Path
from netCDF4 import Dataset
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

source="/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_2020083000_24_out.nc"
with Dataset(source) as ds:
    lat=np.asarray(ds["nav_lat"][:]); lon=np.asarray(ds["nav_lon"][:])
    t=ds["Times"][:]
    print([f"{x:.0f}" for x in t[16:19]])
    # The archived frame index identifies records 16 and 17 as 17 and 18 h UTC.
    mask=(lat>-27)&(lat<-24)&(lon>-59)&(lon<-56)
    ii,jj=np.where(mask)
    i=slice(ii.min(),ii.max()+1); j=slice(jj.min(),jj.max()+1)
    m=np.mean(ds["PM25"][17:19,0,i,j],axis=0)
    la=lat[i,j]; lo=lon[i,j]
    print("máximo local",la.ravel()[m.argmax()],lo.ravel()[m.argmax()],m.max())
    print("celda núcleo",la[77-ii.min(),119-jj.min()],lo[77-ii.min(),119-jj.min()],m[77-ii.min(),119-jj.min()])
    fig,ax=plt.subplots(figsize=(5,5),layout="constrained")
    cols=ax.contourf(lo,la,m,levels=[0,25,50,100,250,500,1000,2500,5000],extend='max')
    ax.scatter(-57.598,-25.2929,marker='*',color='k')
    ax.set(xlim=(-58.5,-56.8),ylim=(-26.4,-24.5),aspect='equal')
    fig.colorbar(cols,ax=ax)
    fig.savefig(Path(__file__).with_name("mapa_cotejo.png"),dpi=100)
