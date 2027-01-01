"""Cotejo E01-E15, ciclos diarios, hora del máximo, ciclo por humedad y sensibilidad de 30 minutos.
Operador y lectura de FIUNA copiados de cotejo_E13 (02_cotejar.py); métricas y desfase importados de la
evaluación publicada (02_evaluar_chimere_E01_E10_y_202409.py)."""
import sys, re, importlib.util
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.dont_write_bytecode = True
H = Path("/home/dbaez")
OUT = Path(__file__).resolve().parents[1]
DAT, SAL = OUT / "datos", OUT / "salidas"
FIG = SAL / "figuras"; FIG.mkdir(exist_ok=True)
EV = H / "investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE"
spec = importlib.util.spec_from_file_location("ev", EV / "scripts/02_evaluar_chimere_E01_E10_y_202409.py")
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
FI = ev.FIUNA_INT_DIR
EST = pd.read_csv(ev.FIUNA_EST_TSV, sep="\t")
NOMBRE = dict(zip(EST.id, EST.nombre_corto))
EPS = pd.read_csv(ev.EPISODIOS_TSV, sep="\t")
EPN = list(EPS.episodio)
W = {r.episodio: (pd.Timestamp(r.inicio, tz="UTC"), pd.Timestamp(r.fin_exclusivo, tz="UTC")) for r in EPS.itertuples()}
GRUPOS = {**{e: [e] for e in EPN}, "E01-E10": EPN[:10], "E11-E15": EPN[10:], "E01-E15": EPN}
NUCLEO = list(range(2, 11))
h1, h24 = pd.Timedelta(hours=1), pd.Timedelta(hours=24)


def observaciones(t0, t1, extension=0):
    rows = []
    for s in range(1, 12):
        d = pd.read_parquet(FI / f"Estacion{s}.parquet", columns=["utc", "pm25"])
        d = d[(d.utc >= t0) & (d.utc < t1)].copy()
        d["pm25"] = pd.to_numeric(d.pm25, errors="coerce").astype(float)
        d["utc_h"] = d.utc.dt.floor("h")
        p = d[np.isfinite(d.pm25)]
        g = p.groupby("utc_h").agg(n_lect=("pm25", "size"), obs=("pm25", "mean"), a=("utc", "min"), b=("utc", "max"))
        g = g[(g.n_lect >= 6) & ((g.b - g.a).dt.total_seconds() / 60 >= extension)].drop(columns=["a", "b"])
        g["station_id"] = s
        rows.append(g.reset_index())
    return pd.concat(rows, ignore_index=True)


def modelo():
    m = pd.concat([pd.read_csv(DAT / f"chimere_{h}.csv", parse_dates=["utc"]) for h in ("cluster", "compute")])
    m["utc"] = m.utc.dt.tz_localize("UTC")
    fechas = (DAT / "fechas.txt").read_text().split()
    assert len(m) == len(fechas) * 24 * 11, ("filas", len(m))
    assert not m.duplicated(["utc", "station_id"]).any()
    assert (m[["iy", "ix"]].values == m[["iy_geod", "ix_geod"]].values).all()
    for prev in ("chimere_E13_celdas.csv", "chimere_E10_celdas_control.csv"):
        q = pd.read_csv(H / "cotejo_E13_20261228/datos" / prev, parse_dates=["utc"])
        q["utc"] = q.utc.dt.tz_localize("UTC")
        j = q.merge(m, on=["utc", "station_id"], suffixes=("_a", ""))
        assert len(j) == len(q) and np.allclose(j.pm25_a, j.pm25, atol=1e-4), prev
    out = []
    for s, g in m.groupby("station_id"):
        g = g.sort_values("utc").copy()
        ok = (g.utc.shift(-1) - g.utc) == h1
        g["sim"] = np.where(ok, 0.5 * (g.pm25 + g.pm25.shift(-1)), np.nan)
        g["col"] = np.where(ok, 0.5 * (g.mcol + g.mcol.shift(-1)), np.nan)
        out.append(g[ok])
    return pd.concat(out)[["utc", "station_id", "iy", "ix", "sim", "col"]].rename(columns={"utc": "utc_h"})


def pares(sim, obs, skip24=True):
    out = []
    for e, (d0, d1) in W.items():
        q = sim[(sim.utc_h >= (d0 + h24 if skip24 else d0)) & (sim.utc_h < d1)].merge(obs, on=["utc_h", "station_id"])
        q["episodio"] = e
        out.append(q)
    return pd.concat(out, ignore_index=True)


def serie(p, ambito):
    """Serie horaria emparejada de un ámbito: 'nucleo' o número de estación."""
    if ambito == "nucleo":
        g = p[p.station_id.isin(NUCLEO)].groupby("utc_h").agg(
            n_est=("station_id", "count"), obs=("obs", "median"), sim=("sim", "median"), col=("col", "median"))
        return g[g.n_est >= 5]
    return p[p.station_id == ambito].set_index("utc_h")[["obs", "sim", "col"]].sort_index()


def de(p, eps):
    return p[p.episodio.isin(eps)].drop_duplicates(["utc_h", "station_id"])


def fila(p, ambito, eps):
    g = serie(de(p, eps), ambito)
    m = ev.eval_metrics(g.sim.to_numpy(), g.obs.to_numpy())
    mc = ev.eval_metrics(g.col.to_numpy(), g.obs.to_numpy())
    chunks = [serie(de(p, [e]), ambito)[["sim", "obs"]] for e in eps]
    lag = (ev.best_lag_r_utc(chunks[0], "sim", "obs") if len(eps) == 1
           else ev.best_lag_r_multi_episode(chunks, "sim", "obs"))[0]
    return dict(**m, r_col_mass=mc["r"], rho_col_mass=mc["rho"], lag_opt_h=lag)


def tabla(p, grupos):
    filas = []
    for gr in grupos:
        for a in ["nucleo"] + list(range(1, 12)):
            if len(serie(de(p, GRUPOS[gr]), a)) == 0:
                continue
            filas.append(dict(grupo=gr, ambito=a, **fila(p, a, GRUPOS[gr])))
    return pd.DataFrame(filas)


sim = modelo()
T0, T1 = W["E01"][0], W["E15"][1]
obs, obs30 = observaciones(T0, T1), observaciones(T0, T1, 30)
p, pfull, p30, p30full = pares(sim, obs), pares(sim, obs, False), pares(sim, obs30), pares(sim, obs30, False)

t = tabla(p, list(GRUPOS)); t.to_csv(SAL / "01_estadisticos_E01_E15.tsv", sep="\t", index=False)
tfull = fila(pfull, "nucleo", EPN[:10])

# ---- control frente a las tablas publicadas (TSV 03 y 04) ----
cols = ["n", "obs_mean", "mod_mean", "bias", "mae", "rmse", "r", "rho", "obs_p90", "mod_p90", "r_col_mass", "rho_col_mass", "lag_opt_h"]
t3 = pd.read_csv(EV / "tablas/03_chimere_fiuna_E01_E10_resumen.tsv", sep="\t")
t4 = pd.read_csv(EV / "tablas/04_chimere_fiuna_estaciones_intracelda_E01_E10.tsv", sep="\t")
dif, ncmp = [], 0
def comparar(nombre, mio, ref, cs):
    global ncmp
    for c in cs:
        ncmp += 1
        tol = 0 if c in ("n", "lag_opt_h") else (0.0002 if c[0] == "r" and c != "rmse" else 0.011)
        if abs(float(mio[c]) - float(ref[c])) > tol:
            dif.append((nombre, c, float(mio[c]), float(ref[c])))
for r in t3.to_dict("records"):
    a = "nucleo" if r["grupo"] == "nucleo_urbano_9" else 11
    gr = "E01-E10" if r["episodio"].startswith("TOTAL") else r["episodio"]
    q = pfull if r["modo"] == "ventana_completa" else p
    comparar((r["modo"], gr, a), fila(q, a, GRUPOS[gr]), r, cols)
for r in t4.to_dict("records"):
    m = t[(t.grupo == "E01-E10") & (t.ambito == r["station_id"])].iloc[0]
    comparar(("estacion", r["station_id"]), m, r, [c for c in cols[:12] if c != "lag_opt_h"])
print(f"control TSV publicados: {ncmp} cifras, {len(dif)} diferencias")
for d in dif[:30]:
    print("  ", d)

# ---- control frente a los números escritos en la tabla LaTeX ----
def numeros(s):
    s = s.replace("{,}", ".").replace("\\,", "").replace("\\boldsymbol", "")
    s = re.sub(r"\\textbf|\\mathrm|\$\^\*\$|\$\^\\dagger\$", "", s)
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)
    return re.findall(r"[-+]?\d+(?:\.\d+)?", s.replace("{-", "-").replace("\\(-", "-"))

def valores_a(m, lag=True):
    v = [(m["n"], 0), (m["obs_mean"], 2), (m["obs_p90"], 2), (m["mod_mean"], 2), (m["mod_p90"], 2), (m["bias"], 2),
         (m["mae"], 2), (m["rmse"], 2), (m["r"], 3), (m["r_col_mass"], 3), (m["rho"], 3), (m["rho_col_mass"], 3)]
    return v + [(m["lag_opt_h"], 0)]

def valores_b(m):
    return [(m[c], d) for c, d in [("n", 0), ("obs_mean", 2), ("mod_mean", 2), ("bias", 2), ("mae", 2), ("rmse", 2), ("r", 3), ("rho", 3)]]

def filas_latex():
    tx = (H / "tesis_maestria/capitulos/04_resultados.tex").read_text()
    tx = tx[tx.index("\\label{tab:res_chimere_fiuna}"):]
    tx = tx[:tx.index("\\end{table}")]
    panel_b = tx.index("\\textbf{(b)")
    a = [l for l in tx[:panel_b].splitlines() if l.strip().endswith("\\\\") and "&" in l and not l.strip().startswith("Ámbito")]
    b = [l for l in tx[panel_b:].splitlines() if re.match(r"\s*\d+(\$\^.*?\$)? &", l)]
    return a, b

def claves_a():
    return [("sin", "nucleo", "E01-E10"), ("full", "nucleo", "E01-E10"), ("sin", 11, "E01-E10")] + [("sin", "nucleo", e) for e in EPN[:10]]

def textos(vals):
    return [f"{float(x):.{d}f}" for x, d in vals]

def celdas_tabla(q, qfull):
    """Cifras de la tabla publicada (paneles a y b) calculadas con los pares dados."""
    out = {}
    for modo, a, gr in claves_a():
        m = fila(qfull if modo == "full" else q, a, GRUPOS[gr])
        out[("a", modo, a, gr)] = valores_a(m)
    for s in range(1, 12):
        out[("b", s)] = valores_b(fila(q, s, EPN[:10]))
    return out

base = celdas_tabla(p, pfull)
la, lb = filas_latex()
assert len(la) == 13 and len(lb) == 11, (len(la), len(lb))
ndif, ntot = [], 0
for k, l in zip(list(base), la + lb):
    celdas = l.split("&")
    pub = numeros("&".join(celdas[1:] if k[0] == "a" else celdas[4:]))
    mio = base[k]
    assert len(pub) == len(mio), (k, pub, mio)
    for i, (x, (v, d)) in enumerate(zip(pub, mio)):
        ntot += 1
        if abs(float(x) - float(v)) > 0.5 * 10**-d + (0.0051 if d == 2 else 0.00006 if d == 3 else 0):
            ndif.append((k, i, float(v), x))
print(f"control LaTeX: {ntot} cifras, {len(ndif)} diferencias")
for d in ndif:
    print("  ", d)

# ---- sensibilidad 30 minutos ----
alt = celdas_tabla(p30, p30full)
COLA = ["n", "Obs. media", "Obs. P90", "Sim. media", "Sim. P90", "Sesgo", "MAE", "RMSE", "r", "r col", "rho", "rho col", "Desfase"]
COLB = ["n", "Obs. media", "Sim. media", "Sesgo", "MAE", "RMSE", "r", "rho"]
cambios, tsA, tsB = [], [], []
for k in base:
    cols_k = COLA if k[0] == "a" else COLB
    nom = (("Núcleo urbano" if k[2] == "nucleo" else "Cerrito") + " " + k[3] + (" (ventana completa)" if k[1] == "full" else "")) if k[0] == "a" else f"{k[1]} {NOMBRE[k[1]]}"
    a, b = textos(base[k]), textos(alt[k])
    (tsA if k[0] == "a" else tsB).append([nom] + b)
    for c, x, y in zip(cols_k, a, b):
        cambios.append(dict(fila=nom, columna=c, publicada=x, con_30_min=y, cambia=x != y))
pd.DataFrame(tsA, columns=["ambito"] + COLA).to_csv(SAL / "05_tabla_30min_a.tsv", sep="\t", index=False)
pd.DataFrame(tsB, columns=["estacion"] + COLB).to_csv(SAL / "05_tabla_30min_b.tsv", sep="\t", index=False)
cb = pd.DataFrame(cambios); cb.to_csv(SAL / "05_cambios_30min.tsv", sep="\t", index=False)
print("30 min: cifras que cambian", int(cb.cambia.sum()), "de", len(cb))
# pares y lecturas perdidas por episodio
perd = pd.DataFrame({"pares": p.groupby("episodio").size(), "pares_30min": p30.groupby("episodio").size(),
                     "nucleo_h": {e: len(serie(de(p, [e]), "nucleo")) for e in EPN},
                     "nucleo_h_30min": {e: len(serie(de(p30, [e]), "nucleo")) for e in EPN}}).loc[EPN]
perd.to_csv(SAL / "05_pares_por_episodio_30min.tsv", sep="\t", index_label="episodio")
# criterio adicional de la Metodología: >=48 pares y >=50 % de la cobertura prevista por estación-episodio
cov = []
for e in EPN:
    d0, d1 = W[e]; prev = int((d1 - d0 - h24) / h1)
    for s in range(1, 12):
        n = int(((p.episodio == e) & (p.station_id == s)).sum())
        cov.append(dict(episodio=e, estacion=s, pares=n, previstos=prev, cumple=n >= 48 and n >= 0.5 * prev))
cov = pd.DataFrame(cov); cov.to_csv(SAL / "05_cobertura_estacion_episodio.tsv", sep="\t", index=False)

# ---- series emparejadas y humedad ----
rh = pd.read_csv(H / "tesis/data/meteostat_2019_2020/estaciones/86218_2019_2020.csv.gz", parse_dates=["time"]).set_index("time").rhum
S = []
for e in EPN:
    for a in ["nucleo"] + list(range(1, 12)):
        g = serie(de(p, [e]), a)[["obs", "sim"]].reset_index()
        g["episodio"], g["ambito"] = e, str(a)
        S.append(g)
S = pd.concat(S, ignore_index=True)
loc = S.utc_h.dt.tz_convert("America/Asuncion")
S["hora_local"], S["dia_local"] = loc.dt.hour, loc.dt.strftime("%Y-%m-%d")
S["desfase_utc_h"] = (loc.dt.tz_localize(None) - S.utc_h.dt.tz_localize(None)) / h1
S["hr_dinac"] = S.utc_h.map(rh)
S.to_csv(DAT / "series_emparejadas.csv", index=False, float_format="%.4f")
p.drop(columns="col").to_csv(DAT / "pares_estacion_E01_E15.csv", index=False, float_format="%.4f")

def ciclo(q):
    g = q.groupby("hora_local").agg(n=("obs", "size"), obs_media=("obs", "mean"), obs_mediana=("obs", "median"),
                                    sim_media=("sim", "mean"), sim_mediana=("sim", "median"))
    return g.reindex(range(24)).reset_index()

C, CR, RS = [], [], []
for gr, eps in GRUPOS.items():
    for a in ["nucleo"] + [str(i) for i in range(1, 12)]:
        q = S[S.episodio.isin(eps) & (S.ambito == a)].drop_duplicates("utc_h")
        if q.empty:
            continue
        c = ciclo(q); c.insert(0, "ambito", a); c.insert(0, "grupo", gr); C.append(c)
        for et, z in [("HR>80", q[q.hr_dinac > 80]), ("HR<=80", q[q.hr_dinac <= 80]), ("sin_HR", q[q.hr_dinac.isna()])]:
            if z.empty:
                continue
            c = ciclo(z); c.insert(0, "clase_hr", et); c.insert(0, "ambito", a); c.insert(0, "grupo", gr); CR.append(c)
            RS.append(dict(grupo=gr, ambito=a, clase_hr=et, n=len(z), obs_media=z.obs.mean(), obs_mediana=z.obs.median(),
                           sim_media=z.sim.mean(), sim_mediana=z.sim.median(), sesgo=(z.sim - z.obs).mean()))
C, CR, RS = pd.concat(C), pd.concat(CR), pd.DataFrame(RS)
C.to_csv(SAL / "02_ciclo_diario.tsv", sep="\t", index=False, float_format="%.3f")
CR.to_csv(SAL / "04_ciclo_por_humedad.tsv", sep="\t", index=False, float_format="%.3f")
RS.to_csv(SAL / "04_resumen_por_humedad.tsv", sep="\t", index=False, float_format="%.3f")

# ---- hora del máximo ----
noche, tarde = set(range(20, 24)) | set(range(0, 10)), set(range(12, 20))
D = []
for (e, a, dia), g in S.groupby(["episodio", "ambito", "dia_local"]):
    if len(g) < 20:
        continue
    for v in ("obs", "sim"):
        i = g[v].idxmax(); hmax = int(g.hora_local[i])
        D.append(dict(episodio=e, ambito=a, dia=dia, serie=v, horas=len(g), hora_max=hmax, max=g[v][i],
                      clase="20-09" if hmax in noche else "12-19" if hmax in tarde else "10-11"))
D = pd.DataFrame(D); D.to_csv(SAL / "03_hora_maximo_por_dia.tsv", sep="\t", index=False, float_format="%.3f")
M = []
for gr, eps in GRUPOS.items():
    for (a, v), q in D[D.episodio.isin(eps)].groupby(["ambito", "serie"]):
        M.append(dict(grupo=gr, ambito=a, serie=v, dias=len(q), **{c: int((q.clase == c).sum()) for c in ["20-09", "12-19", "10-11"]}))
M = pd.DataFrame(M); M.to_csv(SAL / "03_conteo_hora_maximo.tsv", sep="\t", index=False)

# ---- figuras ----
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "lines.linewidth": 1.6})
CO, CS = "#257de0", "#f47230"

def panel(ax, c, titulo):
    for col, color, ls, lab in [("obs_media", CO, "-", "Observado, media"), ("obs_mediana", CO, "--", "Observado, mediana"),
                                ("sim_media", CS, "-", "Simulado, media"), ("sim_mediana", CS, "--", "Simulado, mediana")]:
        ax.plot(c.hora_local, c[col], color=color, ls=ls, marker="o", ms=2.5, label=lab)
    lo, hi = c.n.min(), c.n.max()
    ax.set_title(f"{titulo}\n{int(lo)}–{int(hi)} horas por hora del día" if hi == hi else titulo, loc="left")
    ax.set_xticks(range(0, 24, 3)); ax.set_xlim(-0.5, 23.5); ax.set_ylim(bottom=0); ax.set_xlabel("Hora local")

def sel(gr, a):
    return C[(C.grupo == gr) & (C.ambito == a)]

for gr in EPN + ["E01-E15"]:
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    panel(ax[0], sel(gr, "nucleo"), f"{gr}, núcleo urbano")
    if len(sel(gr, "11")):
        panel(ax[1], sel(gr, "11"), f"{gr}, Cerrito")
    else:
        ax[1].axis("off")
    ax[0].set_ylabel("PM₂,₅ (µg/m³)"); ax[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / f"ciclo_{'total' if gr == 'E01-E15' else gr}.png", dpi=160)
    if gr == "E01-E15":
        fig.savefig(FIG / "ciclo_total.pdf")
    plt.close(fig)

fig, ax = plt.subplots(2, 2, figsize=(11, 7.6), sharey="row")
for i, (a, nom) in enumerate([("nucleo", "Núcleo urbano"), ("11", "Cerrito")]):
    for j, (et, lab) in enumerate([("HR>80", "HR > 80 %"), ("HR<=80", "HR ≤ 80 %")]):
        panel(ax[i][j], CR[(CR.grupo == "E01-E15") & (CR.ambito == a) & (CR.clase_hr == et)], f"{nom}, {lab}")
    ax[i][0].set_ylabel("PM₂,₅ (µg/m³)")
ax[0][0].legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "ciclo_total_por_humedad.png", dpi=160); plt.close(fig)

print("desfases UTC usados por episodio:", S[S.ambito == "nucleo"].groupby("episodio").desfase_utc_h.unique().to_dict())
print("horas sin HR (núcleo):", int(S[S.ambito == "nucleo"].hr_dinac.isna().sum()), "de", int((S.ambito == "nucleo").sum()))
print(t[t.ambito.astype(str).isin(["nucleo", "11"])][["grupo", "ambito", "n", "obs_mean", "mod_mean", "bias", "rmse", "r", "rho", "lag_opt_h"]].to_string(index=False))
print(perd.to_string()); print("no cumplen 48/50 %:", int((~cov[cov.pares > 0].cumple).sum()), "combinaciones con datos")
print(cov[(cov.pares > 0) & ~cov.cumple].to_string(index=False))
print(M[M.ambito.isin(["nucleo", "11"])].to_string(index=False))
print(cb[cb.cambia].groupby("fila", sort=False).size().to_string())
