from concurrent.futures import ThreadPoolExecutor
from zipfile import ZipFile
from datetime import timezone, timedelta
import numpy as np
import pandas as pd
from shapely import intersects_xy
from malla import OUT, HOME, polygons, xy, cell_id

archives=HOME/"tesis/data/firms/viirs/raw"
files=[archives/f"DL_FIRE_{name}.zip" for name in ("J1V-C2_715233","M-C61_715232","SV-C2_715234")]
columns=["latitude","longitude","acq_date","acq_time","satellite","instrument","confidence","frp","type","daynight"]
tz=timezone(timedelta(hours=-4))
start=pd.Timestamp("2020-08-29",tz=tz).tz_convert("UTC")
stop=pd.Timestamp("2020-09-01",tz=tz).tz_convert("UTC")
minx=min(p.bounds[0] for p in polygons.values())
miny=min(p.bounds[1] for p in polygons.values())
maxx=max(p.bounds[2] for p in polygons.values())
maxy=max(p.bounds[3] for p in polygons.values())

def scan(file):
    candidates=[]
    observed=[]
    sorted_so_far=True
    last=None
    with ZipFile(file) as zipped:
        member=next(name for name in zipped.namelist() if name.endswith(".csv"))
        with zipped.open(member) as handle:
            for chunk in pd.read_csv(handle,usecols=columns,dtype={"confidence":str},chunksize=400_000):
                dates=chunk.acq_date
                sorted_so_far &= bool(dates.is_monotonic_increasing and (last is None or last<=dates.iloc[0]))
                last=dates.iloc[-1]
                days=dates.between("2020-08-29","2020-09-01")
                if days.any():
                    observed.extend(dates[days].unique())
                    nearby=chunk[days & chunk.latitude.between(-26.2,-25.5) & chunk.longitude.between(-57.9,-57.15)].copy()
                    candidates.append(nearby)
                if sorted_so_far and dates.iloc[0]>"2020-09-01":
                    break
    d=pd.concat(candidates,ignore_index=True) if candidates else pd.DataFrame(columns=columns)
    if len(d):
        d["hora_utc"]=pd.to_datetime(d.acq_date+" "+d.acq_time.astype(int).astype(str).str.zfill(4),format="%Y-%m-%d %H%M",utc=True)
        d=d[d.hora_utc.ge(start)&d.hora_utc.lt(stop)].copy()
        d["hora_local"]=d.hora_utc.dt.tz_convert(tz)
        xs,ys=xy.transform(d.longitude.to_numpy(),d.latitude.to_numpy())
        assignment=np.full(len(d),"",dtype=object)
        for c,polygon in polygons.items():
            matched=intersects_xy(polygon,xs,ys) & (assignment=="")
            assignment[matched]=cell_id(c)
        d["celda"]=assignment
        d=d[d.celda.ne("")].copy()
        d["archivo"]=file.name
    return d,(file.name," ".join(sorted(set(observed))),len(d),sorted_so_far)

with ThreadPoolExecutor(max_workers=3) as executor:
    results=list(executor.map(scan,files))
for _, info in results:
    print(info,flush=True)
d=pd.concat([r[0] for r in results if len(r[0])],ignore_index=True)
key=["hora_utc","satellite","latitude","longitude"]
d=d.sort_values(["hora_local","celda","satellite","latitude","longitude"]).drop_duplicates(key)
d["fecha_local"]=d.hora_local.dt.strftime("%Y-%m-%d")
d=d[["celda","fecha_local","hora_local","hora_utc","satellite","instrument","latitude","longitude","frp","confidence","type","daynight","archivo"]]
d=d.rename(columns={"satellite":"satelite","instrument":"instrumento","frp":"FRP_MW","confidence":"confianza","type":"tipo","daynight":"dia_o_noche"})
d.to_csv(OUT/"firms_detecciones.csv",index=False)
s=d.groupby(["fecha_local","celda","satelite"],as_index=False).FRP_MW.agg(detecciones="size",FRP_max_MW="max")
s.to_csv(OUT/"firms_resumen_por_celda_y_satelite.csv",index=False)
print("Detecciones",len(d),flush=True)
print(d.groupby(["fecha_local","satelite"]).FRP_MW.agg(["size","max"]).to_string(),flush=True)
