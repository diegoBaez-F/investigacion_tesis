from datetime import timezone, timedelta
from io import StringIO
import subprocess
import numpy as np
import pandas as pd
from scipy.special import erf
from netCDF4 import Dataset
from shapely.geometry import Polygon

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from malla import HOME, OUT, PROJECT, ARCH, CELLS, polygons, cell_id, xy, lat, lon

raw_file=HOME/"pm25_ml_experiment/01_data_raw/fire_external/gfas/2020/gfas_v1.2_202008_south_america.grib"
native_rows=[]
for day in ("20200829","20200830","20200831"):
    data=subprocess.check_output([
        "grib_get_data","-w",f"dataDate={day},shortName=pm2p5fire","-F","%.12e",str(raw_file)
    ],text=True)
    pixels=pd.read_csv(StringIO(data),sep=r"\s+").query("-26.2 < Latitude < -25.5 and -57.9 < Longitude < -57.15")
    for c,cell in polygons.items():
        for pixel in pixels.itertuples():
            la,lo=pixel.Latitude,pixel.Longitude
            lons=[lo-.05,lo+.05,lo+.05,lo-.05]
            lats=[la-.05,la-.05,la+.05,la+.05]
            footprint=Polygon(list(zip(*xy.transform(lons,lats))))
            area=cell.intersection(footprint).area
            if area > 1:
                native_rows.append({
                    "dia_utc":day,"celda":cell_id(c),"lat_centro_GFAS":la,"lon_centro_GFAS":lo,
                    "flujo_GFAS_kg_m2_s":pixel.Value,"solape_m2":area,
                    "aporte_kg_dia_utc":area*pixel.Value*86400,
                })
native=pd.DataFrame(native_rows)
native.to_csv(OUT/"gfas_pixeles_y_solapes.csv",index=False,float_format="%.12g")
daily=native.groupby(["dia_utc","celda"],as_index=False).agg(
    PM25_GFAS_kg_dia_utc=("aporte_kg_dia_utc","sum"),
    superficie_solapada_m2=("solape_m2","sum"), pixeles_GFAS=("solape_m2","size"),
)
daily["flujo_medio_GFAS_kg_m2_s"]=daily.PM25_GFAS_kg_dia_utc/86400/daily.superficie_solapada_m2
daily["tasa_media_GFAS_kg_h"]=daily.PM25_GFAS_kg_dia_utc/24
daily["lat_centro_CHIMERE"]=daily.celda.map({cell_id(c):lat[c] for c in CELLS})
daily["lon_centro_CHIMERE"]=daily.celda.map({cell_id(c):lon[c] for c in CELLS})
assert daily.shape[0]==24
for c in CELLS:
    areas=daily[daily.celda.eq(cell_id(c))].superficie_solapada_m2
    np.testing.assert_allclose(areas,polygons[c].area,rtol=0.0015)
daily.to_csv(OUT/"gfas_diario_por_celda.csv",index=False,float_format="%.12g")

# Same effective PM2.5 reconstruction as the archived E12 emissions diagnostic.
bounds=np.array([1.0e-8,2.200710e-8,4.843125e-8,1.065832e-7,2.345586e-7,
    5.161956e-7,1.135997e-6,2.5e-6,5e-6,1e-5,4e-5])
def fine_fraction(diameter,sd):
    cumulative=erf(np.log(bounds/diameter)/(np.sqrt(2)*np.log(sd)))
    values=np.diff(cumulative)
    return values[:7].sum()/values.sum()
fine=fine_fraction(0.2e-6,1.2)
coarse=fine_fraction(4e-6,1.1)
factors={"OCAR_fin":(100,fine),"BCAR_fin":(100,fine),"PPM_fin":(100,fine),
         "H2SO4_fin":(96,fine),"PPM_coa":(100,coarse)}
def archived_area(j,i):
    def xyz(r,s):
        la,lo=np.deg2rad([lat[r,s],lon[r,s]])
        return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
    dx=0.5*6371e3*np.linalg.norm(xyz(j,i+1)-xyz(j,i-1))
    dy=0.5*6371e3*np.linalg.norm(xyz(j+1,i)-xyz(j-1,i))
    return dx*dy
em_rows=[]
for day in ("20200829","20200830","20200831"):
    p=PROJECT/f"04_data_processed/emifires/PARAGUAY-CAMS/EMISf_PARAGUAY_{day}.nc"
    with Dataset(p) as file:
        ilon=np.asarray(file["ilonsources"][:])-1
        ilat=np.asarray(file["ilatsources"][:])-1
        for j,i in CELLS:
            hits=np.flatnonzero((ilat==j)&(ilon==i))
            flux=np.zeros(24)
            for species,(mass,fraction) in factors.items():
                flux+=np.asarray(file[species][:,hits],dtype=float).sum(axis=1)*mass/6.02214076e23*1e4*fraction
            for h,value in enumerate(flux*archived_area(j,i)*3.6):
                utc=pd.Timestamp(day,tz="UTC")+pd.Timedelta(hours=h)
                local=utc.tz_convert(timezone(timedelta(hours=-4)))
                em_rows.append({"celda":cell_id((j,i)),"hora_utc":utc,"hora_local":local,
                                "PM25_preprocesado_kg_h":value})
em=pd.DataFrame(em_rows)
em.to_csv(OUT/"perfil_horario_aplicado.csv",index=False,float_format="%.9g")
block=em.groupby(["hora_utc","hora_local"],as_index=False).PM25_preprocesado_kg_h.sum()
arch=pd.read_csv(ARCH/"emision_horaria_E12.tsv",sep="\t")
np.testing.assert_allclose(block.PM25_preprocesado_kg_h.iloc[:49],arch.incendios_bloque_kg_h,atol=.53)
block.to_csv(OUT/"perfil_horario_total_bloque.csv",index=False,float_format="%.9g")
print(daily[["dia_utc","celda","PM25_GFAS_kg_dia_utc"]].to_string(index=False),flush=True)
print("Máximo de 30 UTC",block.iloc[24:48].loc[block.PM25_preprocesado_kg_h.iloc[24:48].idxmax()].to_dict(),flush=True)

fig, (top,bottom)=plt.subplots(2,1,sharex=True,figsize=(10.5,5.8),constrained_layout=True)
plot_dates=lambda series:series.dt.tz_localize(None)
top.plot(plot_dates(block.hora_local),block.PM25_preprocesado_kg_h/1000,color="#252e3f",linewidth=1.8)
top.set_ylabel("Bloque completo\n(t h⁻¹)")
for cell,sub in em.groupby("celda"):
    bottom.plot(plot_dates(sub.hora_local),sub.PM25_preprocesado_kg_h/1000,label=cell,linewidth=1.1)
bottom.legend(ncol=4,frameon=False,loc="upper left")
bottom.set_ylabel("Por celda\n(t h⁻¹)")
bottom.set_xlabel("Hora local de Asunción (UTC−4)")
bottom.xaxis.set_major_locator(mdates.HourLocator(byhour=[0,6,12,18]))
bottom.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m\n%H h"))
for ax in (top,bottom):
    for boundary in (pd.Timestamp("2020-08-29 20:00"),pd.Timestamp("2020-08-30 20:00")):
        ax.axvline(boundary,color="gray",linestyle=":",linewidth=.8)
    ax.grid(alpha=.25)
fig.savefig(OUT/"perfil_horario_aplicado.pdf")
fig.savefig(OUT/"perfil_horario_aplicado.png",dpi=145)
