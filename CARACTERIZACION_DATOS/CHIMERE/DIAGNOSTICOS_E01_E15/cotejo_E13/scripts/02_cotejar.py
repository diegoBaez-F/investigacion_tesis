"""Cotejo horario PM2,5 CHIMERE E13 frente a LME-FIUNA (operador de 02_evaluar_chimere_E01_E10_y_202409.py)."""
import glob
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy.stats import pearsonr, spearmanr

H = Path("/home/dbaez")
OUT = Path(__file__).resolve().parents[1]
DAT, SAL = OUT / "datos", OUT / "salidas"
FI = H / "pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1"
EST = pd.read_csv(H / "investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/estaciones_fiuna.tsv", sep="\t")
NOMBRE = dict(zip(EST.id, EST.nombre_corto))
NUCLEO = list(range(2, 11))
UTC = lambda s: pd.Timestamp(s, tz="UTC")
h1 = pd.Timedelta(hours=1)


def local(t):
    """Hora civil oficial de Asunción en 2020 (UTC-4 hasta 04/10 04:00 UTC, luego UTC-3)."""
    return t.dt.tz_convert("America/Asuncion")


def observaciones(t0, t1, extension=0):
    rows = []
    for s in range(1, 12):
        d = pd.read_parquet(FI / "D" / f"Estacion{s}.parquet", columns=["utc", "pm25", "temp", "hum", "pres"])
        d = d[(d.utc >= t0) & (d.utc < t1)].copy()
        for c in ["pm25", "temp", "hum", "pres"]:
            d[c] = pd.to_numeric(d[c], errors="coerce").astype(float)
        d["utc_h"] = d.utc.dt.floor("h")
        met = d.groupby("utc_h")[["temp", "hum", "pres"]].mean()
        p = d[np.isfinite(d.pm25)]
        g = p.groupby("utc_h").agg(n_lect=("pm25", "size"), obs=("pm25", "mean"), a=("utc", "min"),
                                   b=("utc", "max"), obs_max5=("pm25", "max"))
        g = g[(g.n_lect >= 6) & ((g.b - g.a).dt.total_seconds() / 60 >= extension)].drop(columns=["a", "b"])
        g = g.join(met, how="left")
        g["station_id"] = s
        rows.append(g.reset_index())
    return pd.concat(rows, ignore_index=True)


def modelo(csv):
    m = pd.read_csv(csv, parse_dates=["utc"])
    m["utc"] = m.utc.dt.tz_localize("UTC")
    assert (m[["iy", "ix"]].values == m[["iy_geod", "ix_geod"]].values).all(), "celda euclídea != geodésica"
    assert not m.duplicated(["utc", "station_id"]).any()
    out = []
    for s, g in m.groupby("station_id"):
        g = g.sort_values("utc").copy()
        ok = (g.utc.shift(-1) - g.utc) == h1
        g["sim"] = np.where(ok, 0.5 * (g.pm25 + g.pm25.shift(-1)), np.nan)
        out.append(g[ok])
    return pd.concat(out)[["utc", "station_id", "iy", "ix", "cell_lat", "cell_lon", "sim"]].rename(columns={"utc": "utc_h"})


def nucleo(p):
    g = p[p.station_id.isin(NUCLEO)].dropna(subset=["obs", "sim"]).groupby("utc_h").agg(
        n_est=("station_id", "count"), obs=("obs", "median"), sim=("sim", "median"))
    return g[g.n_est >= 5].reset_index()


def metricas(d):
    d = d.dropna(subset=["obs", "sim"])
    if len(d) < 5:
        return dict(n=len(d))
    e = d.sim - d.obs
    return dict(n=len(d), media_obs=d.obs.mean(), media_sim=d.sim.mean(), sesgo=e.mean(), MAE=e.abs().mean(),
                RMSE=np.sqrt((e**2).mean()), r=pearsonr(d.sim, d.obs)[0], rho=spearmanr(d.sim, d.obs)[0])


def tabla(p, t_ini, t_fin):
    dia = (local(p.utc_h).dt.strftime("%Y-%m-%d") == "2020-10-02")
    filas = []
    for periodo, q in [("completo", p), ("sin_02_10_local", p[~dia]),
                       ("sin_02_10_UTC", p[p.utc_h.dt.strftime("%Y-%m-%d") != "2020-10-02"])]:
        q = q[(q.utc_h >= t_ini) & (q.utc_h < t_fin)]
        filas.append(dict(ambito="nucleo_urbano", periodo=periodo, **metricas(nucleo(q))))
        for s in range(1, 12):
            filas.append(dict(ambito=f"{s} {NOMBRE[s]}", periodo=periodo, **metricas(q[q.station_id == s])))
    return pd.DataFrame(filas)


# ---------- control: E10 debe reproducir la tabla 03 publicada ----------
o10 = observaciones(UTC("2020-03-02"), UTC("2020-03-19"))
p10 = modelo(DAT / "chimere_E10_celdas_control.csv").merge(o10, on=["utc_h", "station_id"], how="left")
c = metricas(nucleo(p10[p10.utc_h >= UTC("2020-03-03")]))
ref = dict(n=384, media_obs=9.54, media_sim=8.71, sesgo=-0.83, MAE=4.67, RMSE=7.51, r=0.5796, rho=0.2429)
print("control E10:", {k: round(float(v), 4) for k, v in c.items()})
assert all(abs(c[k] - v) <= (0.006 if k not in ("r", "rho") else 0.0001) for k, v in ref.items()), "no reproduce E10"

# ---------- E13 ----------
T0, T1 = UTC("2020-09-03"), UTC("2020-10-05")
sim = modelo(DAT / "chimere_E13_celdas.csv")
obs = observaciones(UTC("2020-09-02"), UTC("2020-10-05"))
p = sim.merge(obs, on=["utc_h", "station_id"], how="left")
p = p[(p.utc_h >= T0) & (p.utc_h < T1)].copy()
p["hora_local"] = local(p.utc_h).dt.strftime("%Y-%m-%d %H:%M%z")
p.to_csv(SAL / "pares_horarios_estacion_E13.csv", index=False, float_format="%.3f")
t = tabla(p, T0, T1)
t.to_csv(SAL / "tabla_estadisticos_E13.tsv", sep="\t", index=False, float_format="%.3f")
print(t.to_string(index=False, float_format="%.3f"))

# sensibilidad: extensión mínima de 30 min (mencionada en la Metodología)
p30 = sim.merge(observaciones(UTC("2020-09-02"), UTC("2020-10-05"), 30), on=["utc_h", "station_id"], how="left")
t30 = tabla(p30[(p30.utc_h >= T0) & (p30.utc_h < T1)], T0, T1)
t30.to_csv(SAL / "sensibilidad_extension_30min.tsv", sep="\t", index=False, float_format="%.3f")
print("pares estación-hora:", p.obs.notna().sum(), "con extensión 30 min:", p30[(p30.utc_h >= T0) & (p30.utc_h < T1)].obs.notna().sum())

celdas = sim.drop_duplicates("station_id")[["station_id", "iy", "ix", "cell_lat", "cell_lon"]].sort_values("station_id")
celdas.to_csv(SAL / "celdas_por_estacion.tsv", sep="\t", index=False)

serie = nucleo(p)
full = pd.DataFrame({"utc_h": pd.date_range(T0, T1, freq="h", inclusive="left")})
s = full.merge(serie, on="utc_h", how="left")
s.insert(1, "hora_local", local(s.utc_h).dt.strftime("%Y-%m-%d %H:%M%z"))
s["sim_todas_las_celdas"] = s.utc_h.map(sim[sim.station_id.isin(NUCLEO)].groupby("utc_h").sim.median())
s.to_csv(SAL / "serie_horaria_nucleo_E13.csv", index=False, float_format="%.3f")
w = p[p.utc_h >= UTC("2020-10-01 04:00")].pivot(index="utc_h", columns="station_id", values=["obs", "sim"])
w.columns = [f"{a}_est{b}" for a, b in w.columns]
w.insert(0, "hora_local", local(w.index.to_series()).dt.strftime("%Y-%m-%d %H:%M%z"))
w.to_csv(SAL / "detalle_01_04_oct_por_estacion.csv", float_format="%.3f")

# ---------- subidas ----------
d = s.copy()
d["d_obs"], d["d_sim"] = d.obs.diff(), d.sim.diff()
d["caso"] = np.select([(d.d_obs >= 5) & (d.d_sim < 5), (d.d_sim >= 5) & (d.d_obs < 5)],
                      ["sube_obs_no_modelo", "sube_modelo_no_obs"], "")
d["opuesto"] = np.where(((d.caso == "sube_obs_no_modelo") & (d.d_sim <= 0)) | ((d.caso == "sube_modelo_no_obs") & (d.d_obs <= 0)), "si", "")
d[d.d_obs.notna() & d.d_sim.notna()][["utc_h", "hora_local", "obs", "sim", "d_obs", "d_sim", "caso"]].to_csv(
    SAL / "cambios_horarios_nucleo.csv", index=False, float_format="%.3f")
d[d.caso != ""][["caso", "utc_h", "hora_local", "n_est", "obs", "d_obs", "sim", "d_sim", "opuesto"]].to_csv(
    SAL / "horas_subidas_discordantes.tsv", sep="\t", index=False, float_format="%.1f")
print("pares de horas consecutivas:", int((d.d_obs.notna() & d.d_sim.notna()).sum()))
for u in (2, 5, 10):
    a, b = d.d_obs >= u, d.d_sim >= u
    v = d.d_obs.notna() & d.d_sim.notna()
    print(f"umbral {u}: obs sube {int((a&v).sum())}, de ellas modelo <=0 {int((a&(d.d_sim<=0)).sum())}; "
          f"modelo sube {int((b&v).sum())}, de ellas obs <=0 {int((b&(d.d_obs<=0)).sum())}; ambos suben {int((a&b).sum())}")
print(d[d.caso != ""].groupby("caso").size())

# ---------- 02/10 ----------
din = pd.read_parquet(H / "pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet")
din = din[(din.station_id == "DINAC_ASU")].set_index("datetime_utc")
a, b = UTC("2020-10-02 04:00"), UTC("2020-10-03 04:00")
obs_ext = observaciones(UTC("2020-10-01"), UTC("2020-10-04"))
filas = []
for est in range(1, 12):
    q = obs_ext[obs_ext.station_id == est].set_index("utc_h")
    m = sim[sim.station_id == est].set_index("utc_h").sim
    day = q[(q.index >= a) & (q.index < b)]
    if day.empty:
        filas.append(dict(estacion=est, nombre=NOMBRE[est], horas_02_10=0)); continue
    tm = day.obs.idxmax()
    md = m[(m.index >= a) & (m.index < b)]
    med = lambda i, j: q.obs[(q.index >= UTC(i)) & (q.index < UTC(j))].mean()
    medh = lambda c, i, j: q[c][(q.index >= UTC(i)) & (q.index < UTC(j))].mean()
    r = dict(estacion=est, nombre=NOMBRE[est], horas_02_10=len(day),
             hora_max_obs_local=(tm - 4 * h1).strftime("%d/%m %H:00"), max_obs=day.obs[tm],
             max_5min=day.obs_max5.max(),
             hora_max_sim_local=(md.idxmax() - 4 * h1).strftime("%d/%m %H:00"), max_sim=md.max(),
             sim_en_hora_max_obs=m.get(tm, np.nan),
             pm_12_16=med("2020-10-02 16:00", "2020-10-02 20:00"), pm_16_20=med("2020-10-02 20:00", "2020-10-03 00:00"),
             pm_20_00=med("2020-10-03 00:00", "2020-10-03 04:00"), pm_00_04=med("2020-10-03 04:00", "2020-10-03 08:00"))
    for c in ["temp", "hum", "pres"]:
        for et, i, j in [("17h", "2020-10-02 21:00", "2020-10-02 22:00"), ("22h", "2020-10-03 02:00", "2020-10-03 03:00")]:
            r[f"{c}_{et}"] = medh(c, i, j)
    filas.append(r)
f = pd.DataFrame(filas)
f.to_csv(SAL / "maximos_02_10_por_estacion.tsv", sep="\t", index=False, float_format="%.1f")
print(f.to_string(index=False, float_format="%.1f"))

v = din.loc[UTC("2020-10-02 14:00"):UTC("2020-10-03 08:00"), ["temperature_c", "wind_speed_kmh", "wind_direction_deg", "pressure_hpa"]].copy()
n_obs = obs_ext[obs_ext.station_id.isin(NUCLEO)].groupby("utc_h").obs.agg(["median", "count"])
n_sim = sim[sim.station_id.isin(NUCLEO)].groupby("utc_h").sim.median()
wr = pd.read_csv(H / "entrega_meteo_E01_E15/E13/serie_horaria_asuncion.csv", parse_dates=["hora_utc"]).set_index("hora_utc")
v["pm_obs_nucleo"], v["n_est"], v["pm_sim_nucleo"] = n_obs["median"].reindex(v.index), n_obs["count"].reindex(v.index), n_sim.reindex(v.index)
v["wrf_dir"], v["wrf_rapidez_ms"], v["wrf_t"] = wr.direccion_wrf_deg.reindex(v.index), wr.rapidez_wrf_ms.reindex(v.index), wr.temperatura_wrf_c.reindex(v.index)
v.insert(0, "hora_local", local(v.index.to_series()).dt.strftime("%d/%m %H:%M"))
v.to_csv(SAL / "entrada_viento_sur.tsv", sep="\t", float_format="%.1f")
print(v.to_string(float_format="%.1f"))

# ---------- figuras ----------
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "lines.linewidth": 1.6})
CO, CS = "#257de0", "#f47230"
x = local(s.utc_h).dt.tz_localize(None)
fig, ax = plt.subplots(3, 1, figsize=(12, 9), sharey=True)
cortes = [UTC("2020-09-03"), UTC("2020-09-14"), UTC("2020-09-25"), T1]
for k, q in enumerate(ax):
    sel = (s.utc_h >= cortes[k]) & (s.utc_h < cortes[k + 1])
    q.plot(x[sel], s.obs[sel], color=CO, label="Observado (mediana, estaciones 2–10)")
    q.plot(x[sel], s.sim[sel], color=CS, label="Simulado (mismas estaciones y horas)")
    q.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m")); q.xaxis.set_major_locator(mdates.DayLocator())
    q.set_ylabel("PM₂,₅ (µg/m³)")
ax[0].legend(frameon=False, loc="upper left")
ax[0].set_title("E13, núcleo urbano. Hora local de Asunción", loc="left")
fig.tight_layout()
for e in ("png", "pdf"):
    fig.savefig(SAL / f"fig_serie_nucleo_E13.{e}", dpi=160)

fig, ax = plt.subplots(4, 3, figsize=(13, 11), sharex=True)
t = pd.date_range(UTC("2020-10-01 04:00"), T1, freq="h", inclusive="left")
xt = (t - 4 * h1).tz_localize(None)
for q, est in zip(ax.flat, range(1, 12)):
    g = p[p.station_id == est].set_index("utc_h").reindex(t)
    q.plot(xt, g.obs, color=CO, marker="o", ms=2, label="Observado")
    q.plot(xt, sim[sim.station_id == est].set_index("utc_h").sim.reindex(t), color=CS, label="Simulado")
    q.axvline(pd.Timestamp("2020-10-02 16:00"), color="#666666", lw=0.8, ls=":")
    q.set_title(f"{est} {NOMBRE[est]}", loc="left")
    q.xaxis.set_major_locator(mdates.DayLocator()); q.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ax.flat[11].axis("off")
h, l = ax.flat[0].get_legend_handles_labels()
ax.flat[11].legend(h, l, frameon=False, loc="center")
ax.flat[11].text(0.5, 0.2, "Línea punteada: 02/10 16:00,\nviento DINAC de 180°\nEje en UTC−4", ha="center", transform=ax.flat[11].transAxes)
fig.supylabel("PM₂,₅ (µg/m³); escala propia de cada panel")
fig.tight_layout()
for e in ("png", "pdf"):
    fig.savefig(SAL / f"fig_detalle_01_04_oct_estaciones.{e}", dpi=160)
