from pathlib import Path
import numpy as np
import pandas as pd

home = Path.home()
root = home / "investigacion_tesis/CARACTERIZACION_DATOS"
history = root / "HISTORIAS_FISICAS_E01_E15"
diag = root / "CHIMERE/DIAGNOSTICOS_E01_E15/entrega_meteo_E01_E15"
table = pd.read_csv(history / "sintesis/tabla_comparativa_E01_E15/tabla_comparativa_E01_E15.csv").set_index("episodio")
weather = pd.read_csv(home / "tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz", parse_dates=["time"]).set_index("time")
pairs = pd.read_csv(home / "ciclo_diario_E01_E15_20261228/datos/series_emparejadas.csv", parse_dates=["utc_h"])
expected = {
    "E08": ("2019-12-31 04:00", "2019-12-29 02:00", (41.77, 6.70, 215.52, 11.05), (0.4913, 3.48), (5.6, 2.0)),
    "E11": ("2020-07-30 19:00", "2020-08-02 18:00", (27.63, None, 71.82, None), (10.5113, 7.888), (5.0, 1.1)),
    "E14": ("2020-10-16 02:00", "2020-10-16 05:00", (43.84, None, 113.21, None), (14.0303, 12.828), (3.5, 1.6)),
}
humidity_rows = []
for episode, (urban_time, cerrito_time, pm, fire, calm) in expected.items():
    folder = history / episode / "salidas"
    chronology = pd.read_csv(folder / "cronologia_horaria.csv", parse_dates=["local"])
    chronology["local"] = chronology.local.dt.tz_localize(None)
    chronology = chronology.set_index("local").sort_index()
    urban, cerrito = chronology.loc[urban_time], chronology.loc[cerrito_time]
    assert chronology.nucleo.idxmax() == pd.Timestamp(urban_time)
    assert chronology.cerrito.idxmax() == pd.Timestamp(cerrito_time)
    for value, target in zip((urban.nucleo, urban.cerrito, cerrito.cerrito, cerrito.nucleo), pm):
        if target is not None:
            assert round(value, 2) == target
    assert abs(urban.paso_por_fuegos_h - fire[0]) < 0.00005
    assert abs(cerrito.paso_por_fuegos_h - fire[1]) < 0.005
    print(episode, "METAR", urban.metar, '|', cerrito.metar)
    print("Fuegos", urban.paso_por_fuegos_h, cerrito.paso_por_fuegos_h)
    # Reproduce the wind comparison from the same hourly pairs.
    wrf = pd.read_csv(diag / episode / "serie_horaria_asuncion.csv", parse_dates=["hora_utc"]).set_index("hora_utc")
    wind = wrf[["rapidez_wrf_ms"]].join(weather["wspd"].div(3.6)).dropna()
    got = tuple((24 * wind[["wspd", "rapidez_wrf_ms"]].lt(1.5).mean()).round(1))
    assert got == calm == (table.loc[episode, "calma_h_dia_obs"], table.loc[episode, "calma_h_dia_sim"])
    for place, ambito in (("nucleo","nucleo"), ("cerrito","11")):
        matched = pairs[pairs.episodio.eq(episode) & pairs.ambito.astype(str).eq(ambito)]
        assert len(matched) == table.loc[episode, f"pm_{place}_n"]
        assert round(matched.obs.max(), 2) == table.loc[episode, f"pm_{place}_max_obs"]
        assert round(matched.sim.max(), 2) == table.loc[episode, f"pm_{place}_max_sim"]
        print("PM pares", place, len(matched), matched.obs.max(), matched.sim.max())
    local = home / f"historia_fisica_{episode}_20270101/salidas"
    raw = pd.read_csv(local / f"fiuna_5min_{episode}.csv", parse_dates=["local"])
    raw["hour"] = raw.local.dt.tz_localize(None).dt.floor("h")
    raw = raw[raw.pm25.notna()].copy()
    assert raw.hum.dropna().between(0, 100).all()
    for time, maximum in ((urban_time, "núcleo"), (cerrito_time, "Cerrito")):
        hour = raw[raw.hour.eq(time)]
        city = hour[hour.est.between(2, 10)]
        city = city[city.groupby("est").pm25.transform("size").ge(6)]
        for cutoff in (80, 85):
            subset = city[city.hum.le(cutoff)].groupby("est").pm25.agg(["mean", "count"]).query("count >= 6")
            print("Filtro descriptivo", cutoff, len(subset), subset["mean"].median())
        humid = city.dropna(subset=["hum"])
        hourly = city.groupby("est").agg(pm=("pm25","mean"), rh=("hum","mean"))
        archived = pd.read_csv(folder / f"pm25_horario_estacion_{episode}.csv", parse_dates=["local"])
        archived = archived[archived.local.dt.tz_localize(None).eq(time)].set_index("est")
        assert np.allclose(archived.loc[hourly.index,"rh" if "rh" in archived else "hum"], hourly.rh, equal_nan=True)
        site = hour[hour.est.eq(11)]
        assert site.hum.notna().sum()==0
        row = {
            "episodio": episode, "máximo": maximum, "hora local": time,
            "estaciones núcleo": len(hourly), "mediana de HR media por estación (%)": round(hourly.rh.median(), 2),
            "mínimo de HR media por estación (%)": round(hourly.rh.min(),2),
            "máximo de HR media por estación (%)": round(hourly.rh.max(),2),
            "lecturas emparejadas de PM2,5 y HR": len(humid),
            "lecturas con HR > 80 %": int(humid.hum.gt(80).sum()),
            "lecturas con HR > 85 %": int(humid.hum.gt(85).sum()),
            "lecturas de HR de Cerrito": int(site.hum.notna().sum()),
        }
        humidity_rows.append(row)
        print(hourly.round(2).to_string())
        print("RH aeropuerto (Meteostat)", wrf.loc[weather.index.intersection(wrf.index)].shape[0],
              weather.rhum.get(pd.Timestamp(time).tz_localize("America/Asuncion").tz_convert("UTC")))

h = pd.DataFrame(humidity_rows)
h.to_csv(Path(__file__).with_name("humedad.csv"), index=False)
print(h.to_string(index=False))
