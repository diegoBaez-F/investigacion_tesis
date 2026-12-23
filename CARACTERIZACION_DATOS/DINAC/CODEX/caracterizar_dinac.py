"""Inventario local de DINAC y Meteostat. Las únicas escrituras son en --salida."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import sqlite3
import zipfile

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
from matplotlib.path import Path as GeoPath
import matplotlib.pyplot as plt
import numpy as np
from netCDF4 import Dataset
import pandas as pd
from pyproj import Geod
from meteostat.interface.hourly import Hourly
from meteostat.utilities.endpoint import generate_endpoint_path

HOURLY = "temp dwpt rhum wspd wdir wpgt prcp pres coco".split()
POINT = ["temp","wspd","wdir","prcp","pres"]
REQUEST=(-57.5191,-25.2399)
REGIONAL_START=pd.Timestamp("2019-01-01",tz="UTC")
REGIONAL_END=pd.Timestamp("2020-12-31 23:00",tz="UTC")
GEOD=Geod(ellps="WGS84")
WRF=Path("/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E08_20191228_20200104/run/wrfout_d01_2019-12-28_00:00:00")
SHAPE=Path.home()/".local/share/cartopy/shapefiles/natural_earth/cultural/ne_50m_admin_0_countries.shp"


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def save(out,name,rows):
    pd.DataFrame(rows).to_csv(out/f"{name}.tsv",sep="\t",index=False)


def date_index(frame,key,utc=True):
    f=frame.copy()
    f.index=pd.DatetimeIndex(pd.to_datetime(f.pop(key),errors="coerce",utc=utc))
    return f


def summarize(f, ident, method, start,end,freq):
    idx=f.index
    valid=idx.dropna()
    distinct=valid.unique().sort_values()
    expected=pd.date_range(start,end,freq=freq)
    missing=expected.difference(distinct)
    step=pd.Timedelta(hours=1) if freq=="h" else pd.Timedelta(days=1)
    d=idx.to_series().diff()
    ordered_delta=distinct.to_series().diff()
    summary=dict(producto=ident,metodo=method,frecuencia=freq,filas=len(f),
        marcas_invalidas=idx.isna().sum(),marcas_unicas=len(distinct),duplicados_excedentes=valid.duplicated().sum(),
        duplicados_filas_identicas=int(f.reset_index().duplicated().sum()),
        retrocesos=d.lt(pd.Timedelta(0)).sum(),desde=distinct.min(),hasta=distinct.max(),
        esperadas=len(expected),sin_fila=len(missing),fuera_reticula=len(distinct.difference(expected)),
        mayor_salto_h=ordered_delta.max()/pd.Timedelta(hours=1),
        tramos_con_salto_interno=ordered_delta.gt(step).sum(),
        filas_sin_valor=f.isna().all(axis=1).sum(),horas_o_dias_con_algun_valor=f.dropna(how="all").index.dropna().nunique())
    results=[]
    for col in f:
        present=f.index[f[col].notna()].dropna().unique()
        results.append(dict(producto=ident,metodo=method,variable=col,filas=len(f),
            marcas_con_dato=len(present),nulos_en_filas=int(f[col].isna().sum()),
            esperadas=len(expected),sin_dato_en_reticula=len(expected.difference(present)),
            cobertura_pct=100*len(expected.intersection(present))/len(expected),
            primer_dato=present.min(),ultimo_dato=present.max()))
    return summary,results


def annual_and_month(f,ident,method,years,frequency):
    annual, monthly = [],[]
    for y in years:
        utc="UTC" if frequency=="h" else None
        bounds=pd.Timestamp(y,1,1,tz=utc),pd.Timestamp(y+1,1,1,tz=utc)
        start, end=bounds
        step=pd.Timedelta(hours=1) if frequency=="h" else pd.Timedelta(days=1)
        block=f[(f.index>=start)&(f.index<end)]
        summary,data=summarize(block,ident,method,start,end-step,frequency)
        annual.append(dict(anio=y,**summary))
        for m in range(1,13):
            lo=pd.Timestamp(y,m,1,tz=utc)
            hi=lo+pd.offsets.MonthBegin(1)
            g=block[(block.index>=lo)&(block.index<hi)]
            expected=len(pd.date_range(lo,hi-step,freq=frequency))
            row=dict(producto=ident,metodo=method,mes=lo.strftime("%Y-%m"),esperadas=expected,
                     marcas=len(g.index.unique()))
            row.update({k:g.index[g[k].notna()].nunique() for k in g})
            monthly.append(row)
    return annual,monthly


def dist(x,y,xx,yy):
    return GEOD.inv(x,y,xx,yy)[2]/1000


def geography(out,catalog,stats,fiuna,register):
    with Dataset(WRF) as ds:
        lat=np.asarray(ds.variables["XLAT"][0])
        lon=np.asarray(ds.variables["XLONG"][0])
        meta={k:getattr(ds,k,None) for k in ["DX","DY","MAP_PROJ","CEN_LAT","CEN_LON","START_DATE"]}
    coords=np.column_stack([np.r_[lon[0,:],lon[1:,-1],lon[-1,-2::-1],lon[-2:0:-1,0]],
                            np.r_[lat[0,:],lat[1:,-1],lat[-1,-2::-1],lat[-2:0:-1,0]]])
    coords=np.vstack([coords,coords[0]])
    poly=GeoPath(coords)
    register(WRF,"wrf_geometria",hash_geometry=hashlib.sha256(coords.astype("<f8").tobytes()).hexdigest())
    for path in sorted(SHAPE.parent.glob(SHAPE.stem+".*")):
        register(path,"cartografia_local")
    borders=gpd.read_file(SHAPE).to_crs("EPSG:4326")
    stations=catalog.merge(pd.DataFrame(stats),left_on="id",right_on="producto",validate="one_to_one")
    stations["dentro_wrf"]=poly.contains_points(stations[["longitude","latitude"]].to_numpy())
    geodata=gpd.GeoDataFrame(stations,geometry=gpd.points_from_xy(stations.longitude,stations.latitude),crs=4326)
    nations=gpd.sjoin(geodata[["geometry"]],borders[["ISO_A2_EH","geometry"]],how="left",predicate="within")
    assert nations.index.is_unique
    stations["pais_geometrico_50m"]=nations.ISO_A2_EH.reindex(stations.index)
    stations["distancia_asuncion_punto_km"]=[dist(*REQUEST,x,y) for x,y in zip(stations.longitude,stations.latitude)]
    stations["disponible"]=stations.horas_o_dias_con_algun_valor.gt(0)
    save(out,"ESTACIONES_REGIONALES",stations)
    with_values=stations[stations.disponible]
    asu=stations[stations.id.eq("86218")].iloc[0]
    fiuna_rows=[]
    for r in fiuna.itertuples():
        distances=with_values.apply(lambda s:dist(r.longitude,r.latitude,s.longitude,s.latitude),axis=1)
        near=with_values.loc[distances.idxmin()]
        fiuna_rows.append(dict(estacion_fiuna=r.station_id,nombre=r.name,latitud=r.latitude,longitud=r.longitude,
            dentro_wrf=bool(poly.contains_point((r.longitude,r.latitude))),
            estacion_regional_mas_cercana=near.id,nombre_regional=near["name"],distancia_min_km=distances.min(),
            km_a_86218=dist(r.longitude,r.latitude,asu.longitude,asu.latitude),
            km_al_point=dist(r.longitude,r.latitude,*REQUEST)))
    save(out,"VECINDAD_FIUNA",fiuna_rows)
    pd.DataFrame(coords,columns=["longitud","latitud"]).to_csv(out/"PERIMETRO_WRF.tsv",sep="\t",index=False)
    fig,axes=plt.subplots(1,2,figsize=(12,6.5),layout="constrained",gridspec_kw={"width_ratios":[1.5,1]})
    for ax in axes:
        borders.boundary.plot(ax=ax,color="#9DADB3",lw=.6)
        ax.set_xlabel("Longitud (°)")
        ax.set_ylabel("Latitud (°)")
        ax.grid(alpha=.19)
        ax.set_aspect(1/np.cos(np.deg2rad(-25)))
    ax=axes[0]
    ax.plot(*coords.T,color="#405566",lw=1.35,label="Borde WRF d01")
    no=stations[~stations.disponible]
    ax.scatter(no.longitude,no.latitude,s=17,facecolors="none",edgecolors="#4b5254",lw=.6,label="Sin valores")
    present=ax.scatter(with_values.longitude,with_values.latitude,
        c=100*with_values.horas_o_dias_con_algun_valor/17544,s=18,cmap="viridis",
        vmin=0,vmax=100,edgecolors="#46545C",linewidths=.14,zorder=4,
        label="Datos por estación")
    ax.scatter(asu.longitude,asu.latitude,marker="*",s=92,color="#B83518",zorder=6,label="86218")
    ax.set_xlim(coords[:,0].min()-.5,coords[:,0].max()+.5)
    ax.set_ylim(coords[:,1].min()-.5,coords[:,1].max()+.5)
    ax.set_title("Descarga regional 2019–2020")
    ax.legend(loc="lower left",fontsize=7)
    fig.colorbar(present,ax=ax,orientation="horizontal",fraction=.055,
                 label="Horas con algún dato (% de 17.544)")
    zoom=axes[1]
    zoom.scatter(fiuna.longitude,fiuna.latitude,marker="^",color="#007B67",s=39,label="FIUNA")
    zoom.scatter(*REQUEST,s=72,marker="X",color="#735192",label="Point solicitado")
    zoom.scatter(asu.longitude,asu.latitude,s=100,marker="*",color="#B83518",label="86218 de catálogo")
    zoom.plot([REQUEST[0],asu.longitude],[REQUEST[1],asu.latitude],ls="--",lw=1,c="#687078")
    zoom.text(np.mean([REQUEST[0],asu.longitude])+.004,np.mean([REQUEST[1],asu.latitude])+.005,
              f"{dist(*REQUEST,asu.longitude,asu.latitude):.2f} km",fontsize=8)
    zoom.set_xlim(min(fiuna.longitude.min(),asu.longitude)-.024,max(fiuna.longitude.max(),REQUEST[0])+.024)
    zoom.set_ylim(fiuna.latitude.min()-.020,max(fiuna.latitude.max(),REQUEST[1])+.024)
    zoom.set_title("Detalle de Asunción")
    zoom.legend(loc="lower left",fontsize=8)
    fig.savefig(out/"MAPA_ESTACIONES.pdf")
    plt.close(fig)
    return dict(shape=list(lat.shape),vertices=len(coords)-1,bbox=[float(coords[:,0].min()),float(coords[:,1].min()),
        float(coords[:,0].max()),float(coords[:,1].max())],**meta,
        todas_dentro=int(stations.dentro_wrf.sum()),con_datos_dentro=int(with_values.dentro_wrf.sum()),
        distancia_asuncion_km=dist(*REQUEST,asu.longitude,asu.latitude))


def cache(out, root, datasets, register):
    checks,counts,available=[],[],[]
    for sid, targets in datasets.items():
        years=sorted(set().union(*(set(f.index.year) for _,f in targets)))
        for y in years:
            items=[]
            for flag in [False,True]:
                suffix=generate_endpoint_path(Hourly.granularity,sid,int(y),flag)
                p=root/"hourly"/hashlib.md5(suffix.encode()).hexdigest()
                available.append(dict(station=sid,anio=y,banda="banderas" if flag else "datos",
                                      endpoint_relativo=suffix,ruta=str(p),existe=p.is_file()))
                if not p.is_file():
                    items.append(None)
                    continue
                register(p,"cache_banderas" if flag else "cache_valores")
                f=pd.read_pickle(p)
                assert f.empty or set(f.index.get_level_values("station"))=={sid}
                f.index=pd.to_datetime(f.index.get_level_values("time"),utc=True)
                assert f.index.is_unique
                items.append(f)
            vals,flags=items
            for label,data in targets:
                sample=data[data.index.year==y]
                if sample.empty or vals is None or flags is None:
                    continue
                for field in data:
                    a=sample[field].dropna()
                    cv=vals[field].reindex(a.index)
                    marks=flags[field].reindex(a.index)
                    equal=pd.Series(np.isclose(a,cv,atol=1e-8,rtol=0,equal_nan=False),index=a.index)
                    checked=marks[equal & marks.notna()]
                    checks.append(dict(producto=label,estacion=sid,anio=y,variable=field,datos=len(a),
                        mismo_valor_cache=int(equal.sum()),con_bandera=len(checked),
                        con_E=checked.str.contains("E",regex=False).sum()))
                    for k,n in checked.value_counts().items():
                        counts.append(dict(producto=label,estacion=sid,anio=y,variable=field,bandera=k,n=n))
    save(out,"CACHE_COBERTURA_ARCHIVOS",available)
    save(out,"CACHE_COTEJO_BANDERAS",checks)
    save(out,"BANDERAS_PROCEDENCIA",counts)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--salida",type=Path,required=True)
    a=p.parse_args()
    out=a.salida
    out.mkdir(parents=True,exist_ok=True)
    home=Path.home()
    thesis=home/"tesis"
    exp=home/"pm25_ml_experiment"
    raw=thesis/"data/dinac/raw"
    regional=thesis/"data/meteostat_2019_2020"
    inventory={}
    def register(path,role,hash_geometry=None):
        if path in inventory:
            return
        st=path.stat()
        inventory[path]=dict(ruta=str(path),rol=role,bytes=st.st_size,formato=(
            "pickle" if role.startswith("cache_") else ("netCDF" if hash_geometry else "".join(path.suffixes[-2:]))),
            mtime_utc=datetime.fromtimestamp(st.st_mtime,timezone.utc).isoformat(),
            sha256=sha(path) if not hash_geometry else None,sha256_perimetro=hash_geometry)
    for group,role,pattern in [(raw,"producto_puntual_o_auxiliar","*"),(regional,"metadatos_regionales","*.csv"),
                               (thesis/"scripts/dinac","script_adquisicion","*.py")]:
        for path in sorted(group.rglob(pattern) if group==raw else group.glob(pattern)):
            if path.is_file():
                register(path,role)
    for relative in ["09_scripts/acquisition/download/download_meteostat_asu_hourly.py",
                     "09_scripts/curation/curate_dinac_meteostat_asu_hourly.py","00_docs/HANDOFF.md",
                     "09_scripts/features/join_regional_meteorology_features.py",
                     "09_scripts/features/build_exp02_pm25_meteo_matrix.py"]:
        register(exp/relative,"procedencia_experimental")
    catalog=pd.read_csv(regional/"catalogo_estaciones.csv",dtype={"id":str,"wmo":str,"icao":str})
    archived=pd.read_csv(regional/"cobertura_2019_2020.csv",dtype={"id":str}).set_index("id")
    paths={p.name.split("_")[0]:p for p in (regional/"estaciones").glob("*_2019_2020.csv.gz")}
    assert catalog.id.is_unique and set(catalog.id)==set(paths)==set(archived.index)
    overall,variables,annual,monthly,archive_diff,regional_stats=[],[],[],[],[],[]
    ds_cache={}
    def add(f,ident,method,y0,y1,freq):
        start=pd.Timestamp(y0,1,1,tz="UTC" if freq=="h" else None)
        end=pd.Timestamp(y1+1,1,1,tz=start.tz)-pd.Timedelta(1,unit=freq)
        summary,vr=summarize(f,ident,method,start,end,freq)
        ar,mo=annual_and_month(f,ident,method,range(y0,y1+1),freq)
        overall.append(summary);variables.extend(vr);annual.extend(ar);monthly.extend(mo)
        return summary
    for r in catalog.itertuples():
        path=paths[r.id]
        register(path,"estacion_horaria")
        f=date_index(pd.read_csv(path),"time")
        assert f.columns.tolist()==HOURLY
        regional_stats.append(add(f,r.id,"id_estacion",2019,2020,"h"))
        ds_cache[r.id]=[(r.id,f)]
        diff={k:int(f[k].count())-int(archived.at[r.id,k]) for k in HOURLY}
        archive_diff.append(dict(id=r.id,estado_archivo=archived.at[r.id,"estado"],
                                 diferencia_filas=len(f)-int(archived.at[r.id,"registros"]),**diff))
    point={}
    for years in [(2019,2020),(2019,2025)]:
        label=f"point_{years[0]}_{years[1]}"
        f=date_index(pd.read_csv(raw/f"dinac_meteostat_asu_{years[0]}_{years[1]}_hourly.csv"),"time")
        point[label]=f
        add(f,label,"Point",*years,"h")
        ds_cache["86218"].append((label,f))
    curated_path=exp/"03_data_curated/dinac_meteostat_asu_hourly.parquet"
    register(curated_path,"derivado_Point")
    cur=date_index(pd.read_parquet(curated_path),"datetime_utc")
    meta=["network","station_id","station_name","source","latitude","longitude","elevation_m"]
    names=dict(zip(["temperature_c","wind_speed_kmh","wind_direction_deg","precipitation_mm","pressure_hpa"],POINT))
    add(cur.drop(columns=meta),"point_curado","curado_Point",2019,2025,"h")
    cur_meta=cur[meta].drop_duplicates().to_dict("records")
    xls=raw/"export.xlsx"
    xls_meta={}
    with zipfile.ZipFile(xls) as z:
        xls_meta={n:z.read(n).decode() for n in ["docProps/core.xml","docProps/app.xml"] if n in z.namelist()}
    excel=pd.ExcelFile(xls)
    for sheet in excel.sheet_names:
        f=date_index(pd.read_excel(excel,sheet_name=sheet),"date",utc=False)
        add(f,f"export_{sheet}","export_diario",2019,2020,"D")
    compare=[]
    s=ds_cache["86218"][0][1]
    for la,lb,fa,fb in [
        ("point_2019_2020","point_2019_2025",*point.values()),
        ("point_2019_2025","86218",point["point_2019_2025"],s),
        ("point_2019_2025","point_curado",point["point_2019_2025"],cur.rename(columns=names)),
    ]:
        for k in POINT:
            df=pd.concat([fa[k],fb[k]],axis=1,join="inner",keys=["a","b"])
            both=df.dropna()
            compare.append(dict(a=la,b=lb,variable=k,marcas_comunes=len(df),
               ambos=len(both),solo_a=df.a.notna().sum()-len(both),solo_b=df.b.notna().sum()-len(both),
               discrepancias=(~np.isclose(both.a,both.b,atol=1e-8,rtol=0)).sum(),
               max_abs=(both.a-both.b).abs().max()))
    fiuna_file=exp/"01_data_raw/stations_metadata/fiuna/stations_master.csv"
    register(fiuna_file,"coordenadas_FIUNA")
    db=home/".meteostat/stations.db"
    register(db,"catalogo_sqlite_local")
    with sqlite3.connect(f"file:{db}?mode=ro",uri=True) as con:
        db_coord=pd.read_sql_query("SELECT * FROM stations WHERE id = '86218'",con).to_dict("records")
        db_ids=pd.read_sql_query("SELECT * FROM identifiers WHERE station = '86218'",con).to_dict("records")
    wrf=geography(out,catalog,regional_stats,pd.read_csv(fiuna_file),register)
    for name,rows in [("COBERTURA_PRODUCTOS",overall),("DISPONIBILIDAD_VARIABLES",variables),
                      ("COBERTURA_ANUAL",annual),("DISPONIBILIDAD_MENSUAL",monthly),
                      ("CRUCE_CON_COBERTURA_HISTORICA",archive_diff),("CRUCE_POINT_Y_ESTACION",compare)]:
        save(out,name,rows)
    cache(out,home/".meteostat/cache",ds_cache,register)
    save(out,"INVENTARIO_ARCHIVOS",inventory.values())
    (out/"METADATOS.json").write_text(json.dumps(dict(meteostat=version("meteostat"),pandas=version("pandas"),
        wrf=wrf,point_solicitado=REQUEST,point_curado=cur_meta,sqlite_86218=db_coord,
        sqlite_identificadores=db_ids,xlsx_hojas=excel.sheet_names,xlsx_propiedades=xls_meta),
        ensure_ascii=False,indent=2,default=str)+"\n")


if __name__=="__main__":
    main()
