"""Mapas y transectos de estados archivados. Solo se escriben productos derivados."""
from datetime import timezone, timedelta
import numpy as np
import pandas as pd
from scipy.interpolate import LinearNDInterpolator
from scipy.ndimage import map_coordinates
from netCDF4 import Dataset

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from malla import OUT, HOME, MODEL, WRF, CELLS, ASU, lat, lon, x, y, cx, cy, polygons, block_center

# In this sector the CHIMERE and WRF mass grids have identical geolocation.
ys,xs=slice(60,91),slice(102,138)
ys_edge,xs_edge=slice(60,92),slice(102,139)
ax_unit,ay_unit=x[ys,xs]/1000,y[ys,xs]/1000
cx0,cy0=block_center()
delta=np.array([x[ASU]-cx0,y[ASU]-cy0])
distance=np.linalg.norm(delta)/1000
direction=delta/(distance*1000)
d=np.linspace(-20,distance+28,141)
line=np.column_stack((cx0+1000*d*direction[0],cy0+1000*d*direction[1]))
rows,cols=np.indices(ax_unit.shape)
logical=LinearNDInterpolator(
    np.c_[1000*ax_unit.ravel(),1000*ay_unit.ravel()], np.c_[rows.ravel(),cols.ravel()]
)(line).T
assert np.isfinite(logical).all()
distance_edges=np.r_[d[0]-(d[1]-d[0])/2,(d[:-1]+d[1:])/2,d[-1]+(d[-1]-d[-2])/2]

def data(file,var,selection):
    return np.ma.filled(file[var][selection],np.nan).astype(float)

def sample(field):
    if field.ndim==2:
        return map_coordinates(field,logical,order=1,mode="nearest",prefilter=False)
    return np.stack([sample(level) for level in field])

def interfaces(wrf,index,a,b):
    ps=sample(data(wrf,"PSFC",(index,ys,xs)))
    pressure=sample(data(wrf,"P",(index,slice(None),ys,xs))
                    +data(wrf,"PB",(index,slice(None),ys,xs)))
    height=sample((data(wrf,"PH",(index,slice(None),ys,xs))
                  +data(wrf,"PHB",(index,slice(None),ys,xs)))/9.80665)
    z=.5*(height[1:]+height[:-1])-height[0]
    pw=np.vstack([ps,pressure])
    zw=np.vstack([np.zeros_like(ps),z])
    target=np.vstack([ps,1e5*a[:,None]+b[:,None]*ps[None,:]])
    lp=np.log(pw); lt=np.log(target); out=np.empty_like(lt)
    for n in range(lt.shape[0]):
        k=np.clip((lp>lt[n]).sum(axis=0),1,lp.shape[0]-1)
        at=np.arange(lp.shape[1])
        low,high=lp[k-1,at],lp[k,at]
        z0,z1=zw[k-1,at],zw[k,at]
        out[n]=z0+(z1-z0)*(lt[n]-low)/(high-low)
    assert np.nanmin(np.diff(out,axis=0))>0
    return out

def wind(wrf,idx,ca,sa):
    u=data(wrf,"U10",(idx,ys,xs))
    v=data(wrf,"V10",(idx,ys,xs))
    return u*ca-v*sa,v*ca+u*sa

COLORS=["#f6f5f0","#e6e2b9","#edd481","#efac59","#e87b4a","#cc4d43","#953853","#632849","#332040"]
BINS=[0,10,25,50,100,250,500,1000,1500]
cmap=ListedColormap(COLORS[:-1])
cmap.set_over(COLORS[-1])
norm=BoundaryNorm(BINS,cmap.N)
cyan="#006e81"
steel="#2f5664"

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
        "pdf.fonttype":42,"font.family":"DejaVu Sans"})
history=HOME/"investigacion_tesis/CARACTERIZACION_DATOS/HISTORIAS_FISICAS_E01_E15/E12/salidas/cronologia_horaria.csv"
obs=pd.read_csv(history)
obs.index=pd.to_datetime(obs.local.str[:19])
summary=[]
atlas=OUT/"recorrido_e12_30-08-2020.pdf"
with Dataset(MODEL) as ch, Dataset(WRF) as w, PdfPages(atlas) as pdf:
    np.testing.assert_allclose(lat,data(ch,"nav_lat",(...,)),atol=2e-4)
    np.testing.assert_allclose(lon,data(ch,"nav_lon",(...,)),atol=2e-4)
    np.testing.assert_allclose(lat[ys,xs],data(w,"XLAT",(0,ys,xs)),atol=2e-4)
    np.testing.assert_allclose(lon[ys,xs],data(w,"XLONG",(0,ys,xs)),atol=2e-4)
    clock=pd.to_datetime([f"{t:.0f}" for t in ch["Times"][:]],format="%Y%m%d%H%M%S")
    wclock=pd.to_datetime([s.tobytes().decode() for s in w["Times"][:]],format="%Y-%m-%d_%H:%M:%S")
    ca=data(w,"COSALPHA",(0,ys,xs)); sa=data(w,"SINALPHA",(0,ys,xs))
    a=np.asarray(ch["a_vcoord"][:]); b=np.asarray(ch["b_vcoord"][:])
    assert len(a)==len(b)==ch["PM25"].shape[1]
    last={}
    def state(utc):
        if utc in last:
            return last[utc]
        ic=int(clock.get_loc(utc)); iw=int(wclock.get_loc(utc))
        pm=data(ch,"PM25",(ic,slice(None),ys,xs))
        pbl=data(ch,"pblh",(ic,ys,xs))
        u,v=wind(w,iw,ca,sa)
        record=(pm, pbl, u, v, interfaces(w,iw,a,b))
        last.clear()
        last[utc]=record
        return record
    asu_i=ASU[0]-ys.start; asu_j=ASU[1]-xs.start
    for h in range(8,19):
        hour=pd.Timestamp(f"2020-08-30 {h:02d}:00")
        t=hour+pd.Timedelta(hours=4)
        a0=state(t)
        a1=state(t+pd.Timedelta(hours=1))
        field,pbl,u,v,z=(.5*(q0+q1) for q0,q1 in zip(a0,a1))
        surface=field[0]
        cut=sample(field)
        pbl_cut=sample(pbl)
        z_edges=np.column_stack((z[:,0],.5*(z[:,:-1]+z[:,1:]),z[:,-1]))
        d_sur=np.repeat(distance_edges[None,:],z_edges.shape[0],axis=0)
        plotmask=(abs(ax_unit)<80)&(ay_unit>-110)&(ay_unit<65)
        peak=np.unravel_index(np.argmax(np.where(plotmask,surface,-np.inf)),surface.shape)
        asu_pm=surface[asu_i,asu_j]
        if h==14:
            np.testing.assert_allclose(asu_pm,560.1259,rtol=1e-5)
        layer_mid=.5*(z[:-1]+z[1:])
        visible=np.where(layer_mid<=4000,cut,np.nan)
        k,j=np.unravel_index(np.nanargmax(visible),visible.shape)
        center_direction=float((np.degrees(np.arctan2(-u[asu_i,asu_j],-v[asu_i,asu_j]))+360)%360)
        summary.append({"hora_local":hour,"inicio_UTC":t,"PM25_Asuncion_CHIMERE_ug_m3":asu_pm,
            "PM25_nucleo_observado_ug_m3":obs.loc[hour,"nucleo"],
            "PM25_Cerrito_observado_ug_m3":obs.loc[hour,"cerrito"],
            "max_superficie_en_mapa_ug_m3":surface[peak],
            "lat_max_superficie":lat[ys,xs][peak],"lon_max_superficie":lon[ys,xs][peak],
            "viento_WRF_Asuncion_ms":np.hypot(u[asu_i,asu_j],v[asu_i,asu_j]),
            "viento_WRF_Asuncion_desde_grados":center_direction,
            "max_corte_hasta_4km_ug_m3":visible[k,j],"max_corte_distancia_km":d[j],
            "max_corte_altura_AGL_m":layer_mid[k,j]})

        fig=plt.figure(figsize=(11.7,7.3),layout="constrained")
        gs=fig.add_gridspec(2,2,height_ratios=[1,.055],width_ratios=[1,1.2])
        plan=fig.add_subplot(gs[0,0]); section=fig.add_subplot(gs[0,1]); cax=fig.add_subplot(gs[1,:])
        fig.suptitle(f"E12 · 30 de agosto de 2020 · {h:02d}–{h+1:02d} h locales (UTC−4)",fontweight="bold",x=.02,ha="left")
        pm=plan.pcolormesh(cx[ys_edge,xs_edge]/1000,cy[ys_edge,xs_edge]/1000,surface,
                           cmap=cmap,norm=norm,shading="flat",rasterized=True)
        sl=(slice(None,None,2),slice(None,None,2))
        q=plan.quiver(ax_unit[sl],ay_unit[sl],u[sl],v[sl],angles="uv",scale=100,
                      width=.003,color="#161b21",alpha=.78,zorder=3)
        plan.quiverkey(q,.68,1.02,5,"5 m/s",coordinates="axes",labelpos="E")
        plan.plot(line[:,0]/1000,line[:,1]/1000,linestyle="--",linewidth=1.1,color="#f4ffff",zorder=4)
        plan.plot(line[:,0]/1000,line[:,1]/1000,linestyle="--",linewidth=.65,color=steel,zorder=5)
        for index,c in enumerate(CELLS,1):
            bx,by=np.asarray(polygons[c].exterior.coords).T/1000
            plan.plot(bx,by,color="#bbf4f1",linewidth=1.55,zorder=6)
            plan.plot(bx,by,color=cyan,linewidth=.85,zorder=7)
            plan.text(x[c]/1000,y[c]/1000,str(index),zorder=8,ha="center",va="center",fontsize=7,
                      color="#062838",bbox=dict(boxstyle="round,pad=0.12",fc="white",ec="none",alpha=.74))
        plan.plot(0,0,marker="*",markersize=11,color="white",markeredgecolor="#121820",zorder=9)
        plan.annotate("Asunción",xy=(0,0),xytext=(10,7),textcoords="offset points",fontsize=9,
                      bbox=dict(fc="white",ec="none",alpha=.8,pad=1),zorder=10)
        plan.set(xlim=(-80,80),ylim=(-110,65),aspect="equal",xlabel="Este respecto a Asunción (km)",
                 ylabel="Norte respecto a Asunción (km)")
        plan.set_title("Superficie y viento WRF a 10 m",loc="left",pad=13)
        plan.legend(handles=[Patch(edgecolor=cyan,facecolor="none",label="Ocho celdas emisoras"),
                             Line2D([],[],linestyle="--",color=steel,label="Transecto")],
                    loc="lower right",framealpha=.86,fontsize=8)

        section.pcolormesh(d_sur,z_edges/1000,cut,cmap=cmap,norm=norm,shading="flat",rasterized=True)
        section.plot(d,pbl_cut/1000,linestyle="-.",color="#224a60",linewidth=1.15)
        section.axvline(0,color=cyan,linestyle="--",linewidth=.9)
        section.axvline(distance,color="#1f252a",linestyle="--",linewidth=.9)
        section.text(0,1.013,"Bloque",transform=section.get_xaxis_transform(),ha="center",va="bottom",fontsize=9)
        section.text(distance,1.013,"Asunción",transform=section.get_xaxis_transform(),ha="center",va="bottom",fontsize=9)
        section.set(xlim=(d[0],d[-1]),ylim=(0,4),xlabel="Distancia desde el centro del bloque (km)",
                    ylabel="Altura sobre el terreno (km)")
        section.set_title("Corte vertical de PM₂,₅",loc="left",pad=23)
        section.legend(handles=[Line2D([],[],linestyle="-.",color="#224a60",label="Capa límite simulada")],
                       loc="upper right",framealpha=.86,fontsize=8)
        bar=fig.colorbar(pm,cax=cax,orientation="horizontal",extend="max",ticks=BINS)
        bar.set_label("PM₂,₅ simulado por CHIMERE (µg m⁻³)")
        pdf.savefig(fig,dpi=165)
        if h in (8,11,14,16,18):
            fig.savefig(OUT/f"e12_{h:02d}h.png",dpi=145)
        plt.close(fig)
pd.DataFrame(summary).to_csv(OUT/"resumen_horario.csv",index=False,float_format="%.8g")
print("Transecto, longitud km",distance)
print(pd.DataFrame(summary).round(2).to_string(index=False))
