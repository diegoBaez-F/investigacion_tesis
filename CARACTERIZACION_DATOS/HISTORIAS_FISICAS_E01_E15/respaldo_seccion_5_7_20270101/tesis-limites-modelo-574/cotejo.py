from pathlib import Path
import pandas as pd
import numpy as np

home = Path.home()
root = home/"investigacion_tesis/CARACTERIZACION_DATOS"
hist = root/"HISTORIAS_FISICAS_E01_E15"
diag = root/"CHIMERE/DIAGNOSTICOS_E01_E15"
origin = diag/"origen_penacho_E12"
for ep, folder, date in [
    ("E12", "recorrido_E10_E12", "2020-08-30"),
    ("E13", "recorrido_E13_E15", "2020-10-02"),
]:
    p = pd.read_csv(diag/folder/"tablas/pm25_horaria_estacion.tsv",sep="\t",parse_dates=["local"])
    p = p[p.episodio.eq(ep)]
    chron = pd.read_csv(hist/ep/"salidas/cronologia_horaria.csv")
    chron.index=pd.to_datetime(chron.local.str[:19])
    profile = pd.read_csv(diag/f"estructura_3d_E01_E15/salidas/{ep}/serie_columna_asuncion.tsv",sep="\t")
    profile.index = pd.to_datetime(profile.hora_local.str[:16])
    center = profile.pm25_superficie_ug_m3.idxmax()
    print(ep,"pico de celda",center,profile.loc[center,"pm25_superficie_ug_m3"])
    for station in (0, 11):
        q = p[p.station_id.eq(station)]
        peak = q.loc[q.sim.idxmax()]
        assert str(peak.local.date()) == date
        print("Pico por serie", peak.to_dict())
        print("Misma hora, series de núcleo y Cerrito",chron.loc[peak.local,["nucleo","cerrito","metar"]].to_dict())
    if ep == "E12":
        print(profile.loc["2020-08-29 20:00":"2020-08-30 16:00",[
            "pm25_superficie_ug_m3","masa_0_1km_mg_m2","masa_1_2.5km_mg_m2",
            "masa_2.5_4km_mg_m2","viento_10m_m_s","direccion_grados",
        ]].round(2).to_string())
    if ep == "E13":
        for time in ["2020-09-18 02:00","2020-09-18 05:00","2020-10-02 09:00","2020-10-02 10:00","2020-10-02 16:00"]:
            print(time,chron.loc[time,["nucleo","cerrito","metar","indice","paso_por_fuegos_h"]].to_dict())

raw=pd.read_csv(home/"historia_fisica_E13_20270101/salidas/fiuna_5min_E13.csv")
raw["h"]=pd.to_datetime(raw.local.str[:19]).dt.floor("h")
for hour in ("2020-09-18 02:00","2020-09-18 05:00"):
    q=raw[raw.h.eq(hour)&raw.pm25.notna()]
    n=q[q.est.between(2,10)]
    m=n.groupby("est").agg(n=("pm25","count"),hr=("hum","mean"),pm=("pm25","mean")).query("n>=6")
    rh=n[n.est.isin(m.index)].hum.dropna()
    sens=n[n.hum.le(85)].groupby("est").pm25.agg(["mean","count"]).query("count>=6")
    print(hour,"HR",m.round(2).to_dict(),"pares", len(rh),"sobre 85",int(rh.gt(85).sum()),
          "iguales 100",int(rh.eq(100).sum()),"Cerrito",q[q.est.eq(11)].hum.notna().sum(),
          "estaciones hasta 85",len(sens),"mediana hasta 85",sens["mean"].median())

em=pd.read_csv(origin/"emision_horaria_E12.tsv",sep="\t")
for time in ("29/08 19:00","29/08 20:00","29/08 21:00","29/08 22:00","29/08 23:00",
             "30/08 00:00","30/08 02:00","30/08 13:00","30/08 14:00","30/08 15:00"):
    print("emisión",em[em["Asuncion UTC-4"].eq(time)][["UTC","Asuncion UTC-4","incendios_bloque_kg_h","PPMcoa_bloque_kg_h_masa_emitida","inc_Asuncion_kg_h"]].to_dict("records"))
gfas=pd.read_csv(origin/"gfas_30km.tsv",sep="\t")
print("GFAS diario radio 30 km",gfas.groupby("dataDate").agg(n=("pm25_kg_h",lambda x:int(x.gt(0).sum())),kg_h=("pm25_kg_h","sum"),max=("pm25_kg_h","max"),FRP_MW=("FRP_MW","sum")).round(3).to_string())
for file in sorted(origin.glob("firms_DL*")):
    f=pd.read_csv(file,sep="\t")
    time=pd.to_datetime(f.acq_date+" "+f.acq_time.astype(str).str.zfill(4),format="%Y-%m-%d %H%M")
    f["local"]=time-pd.Timedelta(hours=4)
    conf=f.confidence.astype(str)
    filtered=f[(f.type.eq(0))&(conf.isin(["n","h"])|pd.to_numeric(conf,errors="coerce").ge(30))]
    print(file.name, "filtrado tipo 0 y confianza")
    print(filtered.groupby(["satellite","local"]).frp.agg(["size","sum","max"]).round(1).to_string())
