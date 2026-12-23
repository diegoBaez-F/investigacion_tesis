"""Controles de dirección circular, precipitación y derivación del Parquet curado."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("expediente",type=Path)
    a=p.parse_args()
    raw=Path.home()/"tesis/data/dinac/raw"
    exp=Path.home()/"pm25_ml_experiment"
    data={}
    for label,year in [("Point corto",2020),("Point largo",2025)]:
        table=pd.read_csv(raw/f"dinac_meteostat_asu_2019_{year}_hourly.csv",parse_dates=["time"])
        data[label]=table.set_index("time")
    regional=Path.home()/"tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz"
    table=pd.read_csv(regional,parse_dates=["time"])
    table["time"]=table.time.dt.tz_convert(None)
    data["86218"]=table.set_index("time")
    dia=pd.read_excel(raw/"export.xlsx",parse_dates=["date"]).set_index("date")
    data["Export diario"]=dia
    rows=[]
    for label,d in data.items():
        for year,f in d.groupby(d.index.year):
            pr=f.prcp.dropna()
            rows.append(dict(producto=label,anio=year,filas=len(f),prcp_validos=len(pr),
                prcp_ceros=int(pr.eq(0).sum()),prcp_positivos=int(pr.gt(0).sum()),
                prcp_negativos=int(pr.lt(0).sum())))
    pd.DataFrame(rows).to_csv(a.expediente/"PRECIPITACION_PUNTUAL.tsv",sep="\t",index=False)
    circular=[]
    wind=data["Point corto"][["wdir"]].join(data["Point largo"][["wdir"]],how="inner",lsuffix="_a",rsuffix="_b")
    for year,group in wind.groupby(wind.index.year):
        d=group.dropna()
        delta=np.abs((d.wdir_b-d.wdir_a+180)%360-180)
        circular.append(dict(anio=year,pares=len(d),discrepancias=int(delta.gt(1e-8).sum()),
            discrepancias_mayores_30=int(delta.gt(30).sum()),
            mediana_no_nula=delta[delta.gt(1e-8)].median(),
            maximo_distancia_circular=delta.max()))
    pd.DataFrame(circular).to_csv(a.expediente/"DIRECCION_CIRCULAR_POINT.tsv",sep="\t",index=False)
    c=pd.read_parquet(exp/"03_data_curated/dinac_meteostat_asu_hourly.parquet")
    theta=np.deg2rad(c.wind_direction_deg)
    assert np.allclose(c.wind_u_kmh,-c.wind_speed_kmh*np.sin(theta),rtol=0,atol=1e-8,equal_nan=True)
    assert np.allclose(c.wind_v_kmh,-c.wind_speed_kmh*np.cos(theta),rtol=0,atol=1e-8,equal_nan=True)
    pd.DataFrame([dict(filas=len(c),nulos_u=c.wind_u_kmh.isna().sum(),nulos_v=c.wind_v_kmh.isna().sum(),
        direccion_ausente=c.has_missing_wind_direction.sum(),viento_mayor_120=c.has_extreme_wind_speed.sum(),
        pres_fuera_950_1050=c.has_suspicious_pressure.sum())]).to_csv(
            a.expediente/"CONTROL_PARQUET_CURADO.tsv",sep="\t",index=False)


if __name__=="__main__":
    main()
