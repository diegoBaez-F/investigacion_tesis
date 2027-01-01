from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd

home=Path.home()
base=home/"investigacion_tesis/CARACTERIZACION_DATOS"
source=base/"HISTORIAS_FISICAS_E01_E15"
diagnostics=base/"CHIMERE/DIAGNOSTICOS_E01_E15/entrega_meteo_E01_E15"
e03=source/"E03/salidas"
e06=source/"E06/salidas"

def read(path, time="local"):
    return pd.read_csv(path, parse_dates=[time]).set_index(time).sort_index()

m=read(e03/"metar_SGAS_leido.csv")
assert m.loc["2019-09-09 18:00","fu"] and pd.isna(m.loc["2019-09-09 18:00","dir"])
assert round(m.loc["2019-09-09 18:00","v"],1)==1.0
assert round(m.loc["2019-09-09 18:08","v"],1)==8.2 and m.loc["2019-09-09 18:08","dir"]==200
p=pd.read_csv(e03/"pm25_horario_estacion_E03.csv",parse_dates=["local"])
p=p.pivot(index="local",columns="est",values="pm25").sort_index()
dates=["2019-09-09 18:00","2019-09-09 19:00","2019-09-10 02:00","2019-09-10 09:00"]
assert list(p.loc[dates,2:10].median(axis=1))==[12.13,15.25,13.68,8.02]
assert list(p.loc[dates,11])==[52.80,28.08,35.72,20.63]
s=read(e03/"sondeos_resumen.csv","utc").query("est=='Asuncion'").loc["2019-09-10 12:00"]
assert s["sup"]=="0m 180/5.1" and s.v1000=="891m 310/13.4" and s.inversiones=="245-658 m (+7.0)"
assert pd.Timestamp("2019-09-10 12:00",tz="UTC").tz_convert(ZoneInfo("America/Asuncion")).hour==8
assert read(e03/"aod_50km.csv").loc["2019-09-10 09:20","aod"]==1.241
p=pd.read_csv(home/"historia_fisica_E03_20261231/salidas/fiuna_5min_E03.csv",parse_dates=["local"])
p=p[p.est.between(2,10)]
p=p.groupby(p.local.dt.floor("10min")).temp.median()
assert list(p.loc[["2019-09-09 17:30","2019-09-09 18:40"]])==[32.4,27.2]

m=read(e06/"metar_leido.csv").query("station=='SGAS'")
assert m.loc["2019-10-31 01:00","v"]==0
assert round(m.loc["2019-10-31 01:20","v"],1)==7.2 and m.loc["2019-10-31 01:20","dir"]==240
assert list(m.loc[["2019-10-31 00:00","2019-10-31 04:00"],"temperatura"])==[32,27]
p=read(e06/"cronologia_horaria.csv")
assert list(p.loc[["2019-10-31 00:00","2019-10-31 02:00"],"nucleo"].round(2))==[11.62,4.57]
for folder, a,b in [
    (e03,"2019-09-09 18:00","2019-09-10 09:00"),
    (source/"E04/salidas","2019-09-16 16:00","2019-09-16 22:00"),
    (e06,"2019-10-31 00:00","2019-10-31 03:00"),
]:
    rain=read(folder/"lluvia_cmorph_asuncion.csv").loc[a:b,"celda"]
    assert len(rain)==int((pd.Timestamp(b)-pd.Timestamp(a)).total_seconds()/3600)+1
    assert rain.eq(0).all()
rain=read(e06/"lluvia_cmorph_asuncion.csv")
assert rain.loc["2019-10-31","celda"].gt(0).idxmax()==pd.Timestamp("2019-10-31 04:00")
assert rain.loc["2019-10-31 04:00","celda"]==0.01

for episode, before, after, center in [
    ("E03","2019-09-09 19:00","2019-09-09 20:00",[353.90,167.09]),
    ("E06","2019-10-31 01:00","2019-10-31 02:00",[14.78,185.09]),
]:
    w=pd.read_csv(diagnostics/episode/"serie_horaria_asuncion.csv")
    w.index=pd.to_datetime(w.hora_asuncion.str[:19])
    model=w.loc[[before,after],["direccion_centro_wrf_deg","direccion_wrf_deg"]]
    assert list(model.direccion_centro_wrf_deg.round(2))==center
    assert model.iloc[0].map(lambda deg: deg >=315 or deg <45).all()
    assert model.iloc[1].between(135,225).all()
    if episode=="E03":
        assert round(w.loc["2019-09-10 02:00","pm25_chimere_centro_ug_m3"],3)==51.093
    print(episode, model.round(2).to_string())
print("Cotejo numérico completado.")
