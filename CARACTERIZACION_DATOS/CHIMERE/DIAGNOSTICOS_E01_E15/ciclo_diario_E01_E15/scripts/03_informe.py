"""Arma INFORME.md a partir de las salidas de 02_analizar.py."""
from pathlib import Path
import pandas as pd

OUT = Path(__file__).resolve().parents[1]; S, D = OUT / "salidas", OUT / "datos"
rd = lambda n, **k: pd.read_csv(S / n, sep="\t", **k)
EPN = [f"E{i:02d}" for i in range(1, 16)]
AGG = ["E01-E10", "E11-E15", "E01-E15"]
lab = lambda g: g.replace("-", "–")

def md(cab, filas):
    return "\n".join(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] +
                     ["| " + " | ".join(str(x) for x in f) + " |" for f in filas])
def n(x, d=1):
    return "—" if pd.isna(x) else f"{x:.{d}f}".replace(".", ",").replace("-", "−")

t = rd("01_estadisticos_E01_E15.tsv", dtype={"ambito": str})
C = rd("02_ciclo_diario.tsv", dtype={"ambito": str})
CR = rd("04_ciclo_por_humedad.tsv", dtype={"ambito": str})
RS = rd("04_resumen_por_humedad.tsv", dtype={"ambito": str})
M = rd("03_conteo_hora_maximo.tsv", dtype={"ambito": str})
NOM = {str(k): v for k, v in pd.read_csv("/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A/estaciones_fiuna.tsv", sep="\t")[["id", "nombre_corto"]].values}

CAB = ["n", "Obs. (P90)", "Sim. (P90)", "Sesgo", "MAE", "RMSE", "r (r col)", "rho (rho col)", "Desf."]
def est(r):
    return [int(r.n), f"{n(r.obs_mean, 2)} ({n(r.obs_p90, 2)})", f"{n(r.mod_mean, 2)} ({n(r.mod_p90, 2)})", n(r.bias, 2), n(r.mae, 2),
            n(r.rmse, 2), f"{n(r.r, 3)} ({n(r.r_col_mass, 3)})", f"{n(r.rho, 3)} ({n(r.rho_col_mass, 3)})", str(int(r.lag_opt_h)).replace("-", "−")]
def t_amb(a):
    q = t[t.ambito == a].set_index("grupo")
    return md(["Episodio"] + CAB, [[lab(g)] + est(q.loc[g]) for g in EPN + AGG])
def t_est(g):
    q = t[t.grupo == g].set_index("ambito")
    return md(["Estación"] + CAB, [[f"{s} {NOM[s]}"] + est(q.loc[s]) for s in map(str, range(1, 12)) if s in q.index])

def t_ciclo(a):
    cols = [C[(C.grupo == g) & (C.ambito == a)].set_index("hora_local") for g in AGG]
    filas = []
    for h in range(24):
        f = [f"{h:02d}"]
        for c in cols:
            r = c.loc[h]
            f += [int(r.n), f"{n(r.obs_media)} / {n(r.obs_mediana)}", f"{n(r.sim_media)} / {n(r.sim_mediana)}"]
        filas.append(f)
    return md(["Hora"] + [f"{x} {lab(g)}" for g in AGG for x in ("n", "Obs.", "Sim.")], filas)

def t_ciclo_est(kind):
    q = {s: C[(C.grupo == "E01-E15") & (C.ambito == s)].set_index("hora_local") for s in map(str, range(1, 11))}
    filas = [[f"{h:02d}"] + [f"{n(q[s].loc[h, 'obs_' + kind])} / {n(q[s].loc[h, 'sim_' + kind])}" for s in q] for h in range(24)]
    filas.append(["n por hora"] + [f"{int(q[s].n.min())}–{int(q[s].n.max())}" for s in q])
    return md(["Hora"] + [f"{s} {NOM[s]}" for s in q], filas)

def t_max(a):
    q = M[M.ambito == a].set_index(["grupo", "serie"])
    filas = []
    for g in EPN + AGG:
        o, s = q.loc[(g, "obs")], q.loc[(g, "sim")]
        filas.append([lab(g), int(o.dias), int(o["20-09"]), int(o["12-19"]), int(o["10-11"]), int(s["20-09"]), int(s["12-19"]), int(s["10-11"])])
    return md(["Episodio", "Días", "Obs. 20–09", "Obs. 12–19", "Obs. 10–11", "Sim. 20–09", "Sim. 12–19", "Sim. 10–11"], filas)

def t_hr_res():
    filas = []
    for a, an in [("nucleo", "Núcleo urbano"), ("11", "Cerrito")]:
        for g in AGG:
            for k, kn in [("HR>80", "> 80 %"), ("HR<=80", "≤ 80 %"), ("sin_HR", "sin dato")]:
                r = RS[(RS.ambito == a) & (RS.grupo == g) & (RS.clase_hr == k)].iloc[0]
                filas.append([an, lab(g), kn, int(r.n), f"{n(r.obs_media, 2)} / {n(r.obs_mediana, 2)}", f"{n(r.sim_media, 2)} / {n(r.sim_mediana, 2)}", n(r.sesgo, 2)])
    return md(["Ámbito", "Periodo", "HR", "n", "Obs. media / mediana", "Sim. media / mediana", "Sesgo"], filas)

def t_hr_ciclo(a, g):
    q = {k: CR[(CR.grupo == g) & (CR.ambito == a) & (CR.clase_hr == k)].set_index("hora_local") for k in ("HR>80", "HR<=80")}
    filas = []
    for h in range(24):
        f = [f"{h:02d}"]
        for c in q.values():
            r = c.loc[h]
            f += [0 if pd.isna(r.n) else int(r.n), f"{n(r.obs_media)} / {n(r.obs_mediana)}", f"{n(r.sim_media)} / {n(r.sim_mediana)}"]
        filas.append(f)
    return md(["Hora", "n > 80", "Obs. > 80", "Sim. > 80", "n ≤ 80", "Obs. ≤ 80", "Sim. ≤ 80"], filas)

cb = rd("05_cambios_30min.tsv", dtype=str)
def t_30(filtro):
    q = cb[cb.fila.str.match(filtro)]
    cols = list(dict.fromkeys(q.columna))
    filas = []
    for fila, g in q.groupby("fila", sort=False):
        g = g.set_index("columna")
        f = [fila]
        for c in cols:
            r = g.loc[c]
            a, b = r.publicada.replace(".", ",").replace("-", "−"), r.con_30_min.replace(".", ",").replace("-", "−")
            f.append(f"**{a} → {b}**" if r.cambia == "True" else a)
        filas.append(f)
    return md(["Fila"] + cols, filas)

perd = rd("05_pares_por_episodio_30min.tsv")
t_perd = md(["Episodio", "Pares estación-hora", "Con 30 min", "Horas núcleo", "Con 30 min"], perd.values.tolist())
cov = rd("05_cobertura_estacion_episodio.tsv")
mal = cov[(cov.pares > 0) & ~cov.cumple]
t_cov = md(["Episodio", "Estación", "Pares", "Previstos"], [[r.episodio, f"{r.estacion} {NOM[str(r.estacion)]}", r.pares, r.previstos] for r in mal.itertuples()])

figs = "\n".join(f"- `salidas/figuras/ciclo_{g}.png`" for g in EPN)
paths = sorted(str(p) for p in OUT.rglob("*") if p.is_file() and p.name != "INFORME.md" and "__pycache__" not in str(p))
paths = "\n".join([str(OUT / "INFORME.md")] + paths)
panel_a, panel_b = t_30(r"(Núcleo|Cerrito)"), t_30(r"\d")

txt = f"""# PM₂,₅ en E01–E15: cotejo y ciclo diario, observado (LME–FIUNA) y simulado (CHIMERE)

Fecha: 28/12/2026. Solo lectura de las salidas de CHIMERE. No se corrió ninguna simulación ni se entrenó o ajustó ningún modelo. Unidades: µg/m³.

E11–E15 son el período de prueba reservado de la partición 2A. Este cotejo abre sus observaciones de PM₂,₅ (E13 ya se había abierto en el cotejo anterior).

## Resultado principal

- Núcleo urbano, E01–E15 (3 120 h): medias de 9,69 (observada) y 10,31 (simulada), RMSE 22,38, r = 0,113 y rho = 0,538. En E01–E10, sesgo −0,60 y r = 0,391; en E11–E15, sesgo +2,23 y r = 0,071.
- E12 incluye, el 30/08, valores simulados de hasta 560 en el núcleo, con unos 9 observados. Sin las 9 horas simuladas por encima de 100, las medias de E12 en el núcleo son 11,3 (simulada) y 10,3 (observada).
- Ciclo medio total del núcleo: el observado tiene su máximo a las 20 h (13,3) y su mínimo a las 14 h (6,3); el simulado, su máximo a las 14 h (13,9) y su mínimo a las 03 h (7,5). La mediana simulada varía poco (6,1–8,3) frente a la observada (4,8–11,4).
- Cerrito: la media observada llega a 22 entre las 04 y las 06 h; la simulada no pasa de 12.
- Máximo diario del núcleo (130 días): observado entre 20 y 09 h en 95 días y entre 12 y 19 h en 32; simulado, en 79 y 37.
- Humedad (núcleo, E01–E15): con HR > 80 %, 13,33 observado y 7,97 simulado; con HR ≤ 80 %, 8,97 y 10,83.
- Exigir 30 minutos de extensión cambia 66 de las 257 cifras de `tab:res_chimere_fiuna`; ninguna del núcleo urbano de E10.

## Operador y convenciones

- Celda más próxima, capa inferior; valor horario simulado igual a la media de los estados t y t+1.
- Valor observado: media de la hora UTC con al menos 6 lecturas de 5 minutos.
- Núcleo urbano: mediana de las estaciones 2–10 con al menos 5. Cerrito (11) aparte.
- Primeras 24 h de cada episodio excluidas. Con esa exclusión, el 12/09/2019 queda contado una sola vez (en E03).
- Hora local: hora civil de Asunción. Es UTC−4 en E01–E05, E11, E12 y casi todo E13; UTC−3 en E06–E10, E14, E15 y desde el 04/10/2020. Los agregados mezclan ambos desfases.
- En los ciclos, media y mediana se calculan sobre las mismas horas emparejadas; n es el número de horas.
- Humedad relativa: campo `rhum` de Meteostat, estación OMM 86218 (aeropuerto), a la hora UTC de inicio del intervalo. Su temperatura coincide con la serie DINAC usada antes. Es el archivo de Meteostat, no el registro primario de DINAC.
- `r col` y `rho col`: correlación de la masa columnar simulada con la observación superficial, como en la tabla publicada. «Desf.» es el desfase de máxima correlación (±6 h), con la función de la evaluación publicada.

## 1. Cotejo E01–E15

**Reproducción de `tab:res_chimere_fiuna`:** 257 cifras comparadas con el `.tex` y 704 con las tablas TSV que la alimentan, sin diferencias.

### Núcleo urbano
{t_amb("nucleo")}

### Cerrito
{t_amb("11")}

### Por estación, E01–E10
{t_est("E01-E10")}

### Por estación, E11–E15
{t_est("E11-E15")}

### Por estación, E01–E15
{t_est("E01-E15")}

El detalle de cada episodio y estación está en `salidas/01_estadisticos_E01_E15.tsv`.

## 2. Ciclo diario (media / mediana por hora local)

![Ciclo total](salidas/figuras/ciclo_total.png)

### Núcleo urbano
{t_ciclo("nucleo")}

### Cerrito
{t_ciclo("11")}

### Por estación, E01–E15: medias (observada / simulada)
{t_ciclo_est("media")}

### Por estación, E01–E15: medianas (observada / simulada)
{t_ciclo_est("mediana")}

Las estaciones 2, 4, 5, 6 y 7 comparten celda; sus series simuladas solo difieren por las horas con observación. El ciclo por episodio y estación está en `salidas/02_ciclo_diario.tsv`, y hay una figura por episodio:

{figs}

Cada episodio de 7 días aporta solo unas 6 horas a cada hora del día.

## 3. Hora del máximo diario

Días civiles con al menos 20 horas emparejadas. «20–09» comprende las horas que empiezan entre las 20 y las 09; «12–19», entre las 12 y las 19. Quedan aparte las 10 y las 11. Con empate se toma la primera hora.

### Núcleo urbano
{t_max("nucleo")}

### Cerrito
{t_max("11")}

Por estación: `salidas/03_conteo_hora_maximo.tsv`; día por día: `salidas/03_hora_maximo_por_dia.tsv`.

## 4. Ciclo según la humedad relativa

{t_hr_res()}

![Ciclo por humedad](salidas/figuras/ciclo_total_por_humedad.png)

En HR > 80 % las horas de la tarde tienen pocos casos (mínimo 6 en una hora del día), de modo que esos promedios dependen de pocos valores.

### Núcleo urbano, E01–E15 (media / mediana)
{t_hr_ciclo("nucleo", "E01-E15")}

### Cerrito, E01–E15 (media / mediana)
{t_hr_ciclo("11", "E01-E15")}

E01–E10, E11–E15, cada episodio y cada estación: `salidas/04_ciclo_por_humedad.tsv`.

## 5. Sensibilidad: extensión mínima de 30 minutos (E01–E10)

Además de las 6 lecturas, se exige que entre la primera y la última de la hora pasen 30 minutos o más. En negrita, **publicada → con el requisito**.

### Panel (a)
{panel_a}

### Panel (b)
{panel_b}

### Pares que se pierden en cada episodio
{t_perd}

En E11–E13, todas las horas que no llegan a 30 minutos tienen 6 lecturas seguidas (25 minutos entre la primera y la última). Si «extensión de 30 minutos» se entiende como seis posiciones de la retícula de 5 minutos, el requisito se cumple con las 6 lecturas y no cambia ninguna cifra. La redacción de la Metodología admite las dos lecturas y conviene precisarla.

### Otro criterio de la Metodología que el código no aplica

La misma frase pide al menos 48 pares y el 50 % de la cobertura prevista por estación y episodio. La tabla publicada no lo aplica. Estas combinaciones con datos no lo cumplen:

{t_cov}

No recalculé la tabla con ese filtro. Detalle: `salidas/05_cobertura_estacion_episodio.tsv`.

## Datos y código

- Código reutilizado: `/home/dbaez/cotejo_E13_20261228/scripts` (celda, operador y agregación horaria) y las funciones de métricas, desfase y columna de `02_evaluar_chimere_E01_E10_y_202409.py`.
- La extracción nueva coincide con las series de E10 y E13 del cotejo anterior.
- Salidas de CHIMERE: `/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/`, en `cluster` y en `compute-0-0`.
- Para repetir: `scripts/extraer.sh`, `scripts/02_analizar.py` y `scripts/03_informe.py`.

## Archivos

{paths}
"""
(OUT / "INFORME.md").write_text(txt, encoding="utf-8")
