from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd

home = Path.home()
characterization = home / "investigacion_tesis/CARACTERIZACION_DATOS"
history = characterization / "HISTORIAS_FISICAS_E01_E15"
model = characterization / "CHIMERE/DIAGNOSTICOS_E01_E15/recorrido_E10_E12/tablas"
e10, e04 = (history / ep / "salidas" for ep in ("E10", "E04"))
zone = ZoneInfo("America/Asuncion")
hour_utc = pd.Timestamp("2020-03-05 18:26", tz="UTC")
assert hour_utc.tz_convert(zone).strftime("%H:%M") == "15:26"
assert pd.Timestamp("2019-09-16 12:00", tz="UTC").tz_convert(zone).strftime("%H:%M") == "08:00"

series = pd.read_csv(e10 / "cronologia_horaria.csv", parse_dates=["local"]).set_index("local")
times = ["2020-03-05 11:00", "2020-03-05 19:00", "2020-03-06 02:00"]
assert list(series.loc[times, "nucleo"].round(2)) == [3.71, 75.42, 5.4]
peak = series.loc[times[1]]
assert round(peak.cerrito, 2) == 174.76 and peak.fu and peak.dir == 180
assert round(peak.v, 1) == 4.6 and peak.vis == 1.5
assert round(100 * (peak.h_lejos - peak.h_norte) / peak.h_lejos, 1) == 99.9
rain = series.loc[times[1]:times[2], "celda"]
assert rain.notna().all() and rain.eq(0).all()

pairs = pd.read_csv(model / "pm25_horaria_estacion.tsv", sep="\t").query("episodio == 'E10'")
nucleus, cerrito = (pairs[pairs.station_id.eq(st)].set_index("local") for st in (0, 11))
assert len(nucleus) == len(cerrito) == 384
assert nucleus.sim.idxmax() == "2020-03-05 18:00" and nucleus.sim.max() == 101.09
assert cerrito.loc[times[1], "sim"] == 5.63 and cerrito.sim.max() == 15.03

regional = pd.read_csv(home / "historia_fisica_E10_20270101/salidas/fuegos_region.csv")
south_southeast = regional.query(
    "sat == 'MODIS_Aqua' and dia == '03-05' and 157.5 <= rumbo < 180 and km < 100"
)
raw = pd.read_csv(home / "historia_fisica_E02_E15_20261231/datos/firms_modis_2020_Paraguay.csv")
for hour, local, count, low, high, frp in [
    (441, "01:41", 12, 63.887, 74.116, 290.3),
    (1826, "15:26", 9, 60.020, 64.129, 1757.9),
]:
    points = south_southeast[south_southeast.local.str.contains(local)]
    assert len(points) == count and points.km.min() == low and points.km.max() == high
    assert points.frp.max() == frp
    firm = raw.query("satellite == 'Aqua' and acq_date == '2020-03-05' and acq_time == @hour")
    for point in points.itertuples():
        match = firm[(firm.latitude - point.latitude).abs().le(0.00051)
                     & (firm.longitude - point.longitude).abs().le(0.00051)
                     & firm.frp.eq(point.frp)]
        assert len(match) == 1
    print(local, count, low, high, frp)

v = pd.read_csv(e04 / "pm25_horario_estacion_E04.csv", parse_dates=["local"])
v = v.pivot(index="local", columns="est", values="pm25")
times = ["2019-09-15 18:00", "2019-09-16 13:00", "2019-09-16 16:00", "2019-09-16 22:00"]
assert list(v.loc[times, 2:10].median(axis=1)) == [23.99, 24.3, 22.94, 5.36]
assert v.loc[times, 11].iloc[0] == 156.54
metar = pd.read_csv(e04 / "metar_SGAS_leido.csv", parse_dates=["local"]).set_index("local")
assert metar.loc[times[0], "fu"]
assert list(metar.loc[["2019-09-16 17:00", "2019-09-16 17:20"], "dir"]) == [60, 220]
temperature = pd.read_csv(home / "historia_fisica_E04_20261231/salidas/fiuna_5min_E04.csv",
                          parse_dates=["local"]).query("2 <= est <= 10")
temp = temperature.groupby(temperature.local.dt.floor("10min")).temp.median()
assert list(temp.loc[["2019-09-16 16:30", "2019-09-16 18:30"]]) == [36.60, 27.35]
rain = pd.read_csv(e04 / "lluvia_cmorph_asuncion.csv", parse_dates=["local"]).set_index("local")
assert len(rain.loc["2019-09-16"]) == 24 and rain.loc["2019-09-16", "celda"].eq(0).all()
aod = pd.read_csv(e04 / "aod_50km.csv", parse_dates=["local"]).set_index("local")
assert aod.loc["2019-09-16 10:20", "median"] == 1.369
sonde = pd.read_csv(e04 / "sondeos_resumen.csv").query("est == 'Asuncion'").set_index("utc")
assert sonde.loc["2019-09-16 12:00:00", "v500"] == "507m 320/18.5"
assert sonde.loc["2019-09-16 12:00:00", "inversiones"] == "0-299 m (+5.8)"
track = pd.read_csv(e04 / "retrotrayectorias.csv", parse_dates=["utc"])
print(track[track.edad.eq(-12) & track.llegada_m.isin([100, 500])].groupby("caso").lat.apply(list))
assert track[track.utc.isin(pd.to_datetime(["2019-09-15 22:00", "2019-09-16 17:00"]))
             & track.edad.eq(0) & track.llegada_m.isin([100, 500])].shape[0] == 4
print("Cotejo de observaciones, detecciones y simulación completado.")
