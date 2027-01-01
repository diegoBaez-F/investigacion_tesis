"""Arma INFORME.md a partir de las salidas de 02 y 03."""
from pathlib import Path
import pandas as pd

OUT = Path(__file__).resolve().parents[1]; S = OUT / "salidas"
rd = lambda n: pd.read_csv(S / n, sep="\t")
t, t30, m, v, h = (rd(n) for n in ["tabla_estadisticos_E13.tsv", "sensibilidad_extension_30min.tsv",
                                   "maximos_02_10_por_estacion.tsv", "entrada_viento_sur.tsv", "horas_subidas_discordantes.tsv"])
def md(df):
    out = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    return "\n".join(out + ["| " + " | ".join(str(x) for x in r) + " |" for r in df.itertuples(index=False)])
def fmt(df, dec):
    df = df.copy()
    for c, k in dec.items():
        df[c] = df[c].map(lambda x: "—" if pd.isna(x) else f"{x:.{k}f}".replace("-", "−"))
    return df
D = dict(n=0, media_obs=1, media_sim=1, sesgo=1, MAE=1, RMSE=1, r=2, rho=2)
cab = ["Ámbito", "n", "Obs.", "Sim.", "Sesgo", "MAE", "RMSE", "r", "rho"]
def tb(per, src=t):
    q = fmt(src[src.periodo == per].drop(columns="periodo"), D); q.columns = cab; return md(q)

mm = fmt(m, {c: 1 for c in ["max_obs", "max_5min", "max_sim", "sim_en_hora_max_obs"]})
mm = mm[["estacion", "nombre", "hora_max_obs_local", "max_obs", "max_5min", "sim_en_hora_max_obs", "hora_max_sim_local", "max_sim"]]
mm.columns = ["Est.", "Nombre", "Hora máx. obs.", "Máx. horario obs.", "Máx. 5 min", "Sim. a esa hora", "Hora máx. sim.", "Máx. sim."]
cols = ["pm_12_16", "pm_16_20", "pm_20_00", "pm_00_04", "temp_17h", "temp_22h", "hum_17h", "hum_22h", "pres_17h", "pres_22h"]
e = fmt(m, {c: 1 for c in cols})[["estacion", "nombre"] + cols]
e.columns = ["Est.", "Nombre", "PM 12–16", "PM 16–20", "PM 20–00", "PM 00–04", "T 17h", "T 22h", "HR 17h", "HR 22h", "P 17h", "P 22h"]
w = fmt(v.drop(columns="datetime_utc"), dict(temperature_c=1, wind_speed_kmh=1, wind_direction_deg=0, pressure_hpa=1, pm_obs_nucleo=1,
        n_est=0, pm_sim_nucleo=1, wrf_dir=0, wrf_rapidez_ms=1, wrf_t=1))
w.columns = ["Hora local", "T DINAC", "Viento km/h", "Dir. DINAC", "Presión", "PM obs.", "n", "PM sim.", "Dir. WRF", "WRF m/s", "T WRF"]

def lista(caso):
    q = h[h.caso == caso]
    lines = []
    for r in q.itertuples():
        x = f"- {r.hora_local[8:10]}/{r.hora_local[5:7]} {r.hora_local[11:16]} · obs. {r.obs:.1f} ({r.d_obs:+.1f}) · sim. {r.sim:.1f} ({r.d_sim:+.1f})"
        lines.append((x + (" · sentido opuesto o sin cambio" if r.opuesto == "si" else "")).replace("-0.0)", "0.0)"))
    return len(q), "\n".join(lines)
n1, l1 = lista("sube_obs_no_modelo"); n2, l2 = lista("sube_modelo_no_obs")

s30 = t30[t30.ambito == "nucleo_urbano"]
s30 = fmt(s30, D); s30.columns = ["Ámbito", "Periodo"] + cab[1:]

txt = f"""# Cotejo de PM₂,₅ simulado (E13, 02/09–05/10/2020) con la red LME–FIUNA

Fecha: 28/12/2026. Solo lectura de las salidas de CHIMERE y WRF. No se corrió ninguna simulación ni se entrenó o ajustó ningún modelo.

E13 pertenece al período de prueba reservado de la partición 2A. Este cotejo abre las observaciones de PM₂,₅ de septiembre y comienzos de octubre de 2020, y conviene registrarlo si esas horas se usan luego como prueba del modelo predictivo.

## Resultado principal

- Núcleo urbano, episodio completo: medias de 12,6 (observada) y 11,8 µg/m³ (simulada), r = 0,17 y rho = 0,54. Sin el 02/10, r = 0,21 y el RMSE baja de 17,7 a 13,6.
- El máximo simulado del 02/10 (179 µg/m³ a las 16:00) no aparece en las estaciones, que a esa hora miden unos 17 µg/m³.
- Las estaciones sí tienen un máximo el 02/10, por la mañana (09:00–10:00), de 33 a 160 µg/m³ según la estación.
- El máximo observado del episodio en el núcleo es el 18/09 a las 05:00 (184 µg/m³, simulado 14).

## Operador y datos

- Celda más próxima (la distancia en grados y la geodésica dan la misma en las 11 estaciones), capa inferior.
- Valor horario simulado: media de los estados t y t+1 (ec. `eq:media_horaria_simulada`).
- Valor observado: media de la hora UTC con al menos 6 lecturas de 5 minutos.
- Núcleo urbano: mediana de las estaciones 2–10, con al menos 5, sobre pares observación–modelo.
- Primeras 24 h excluidas: horas del 03/09 00:00 al 04/10 23:00 UTC (768 h).
- Horas civiles en UTC−4. A partir del 04/10 04:00 UTC las columnas de hora local de las series pasan a UTC−3; las figuras de detalle usan UTC−4 en todo el intervalo.
- «Sin el 02/10» excluye el día civil. La variante que excluye el día UTC está en la tabla TSV.
- Las estaciones 2, 4, 5, 6 y 7 comparten celda, por lo que su serie simulada es idéntica.
- Control: el mismo código reproduce la fila publicada de E10 en el núcleo urbano (n = 384, sesgo −0,83, MAE 4,67, RMSE 7,51, r 0,5796, rho 0,2429).

## Cambio de régimen horario

En los archivos originales, cada estación pasa de UTC−4 a UTC−3 con un salto de +65 min en la marca escrita y la UTC continúa sin hueco:

- estación 9: 02/10 (05:45 → 06:50);
- estación 8: 02/10 (23:00 → 00:05 del 03/10);
- estaciones 1–7 y 10: 04/10, a distintas horas;
- Cerrito (11): 06/10, fuera de E13.

La comparación de temperatura con DINAC da, por estación, un desfase de 10–40 min antes y de 15–45 min después del cambio (la estación adelanta). La diferencia entre ambos es de unos 5 min, no de una hora, así que el cambio está bien aplicado. El desfase constante es menor que una hora y no se corrigió. En la ventana corta del 02 al 06/10 llega a 20–60 min, con pocos datos. Detalle en `salidas/control_reloj_temperatura.tsv`.

## 1. Estadísticos (µg/m³)

### Episodio completo
{tb("completo")}

### Sin el 02/10
{tb("sin_02_10_local")}

### Sensibilidad: exigir además 30 min de extensión dentro de la hora

La sección de verificación de la Metodología menciona este requisito, pero el código de la comparación anterior no lo aplica. En E10 no cambia ninguna cifra del núcleo. En E13 quita 137 horas del núcleo y 2 325 pares estación-hora (8 446 → 6 121). Conviene conciliar el texto con el código.

{md(s30)}

## 2. Series

- Figura del episodio: `salidas/fig_serie_nucleo_E13.png` (y PDF). Datos: `salidas/serie_horaria_nucleo_E13.csv`.
- Figura del 01 al 04/10 por estación: `salidas/fig_detalle_01_04_oct_estaciones.png` (y PDF). Datos: `salidas/detalle_01_04_oct_por_estacion.csv`.
- Todas las horas y estaciones: `salidas/pares_horarios_estacion_E13.csv`.

La simulación termina en la hora del 04/10 23:00 UTC, y el detalle llega hasta allí.

![Serie del núcleo urbano](salidas/fig_serie_nucleo_E13.png)

![Detalle del 01 al 04/10](salidas/fig_detalle_01_04_oct_estaciones.png)

## 3. El 02/10

### Máximo del día civil en cada estación
{md(mm)}

### Entrada del viento sur

En DINAC (aeropuerto, datos de Meteostat) el viento pasa a 180° a las 16:00, se intensifica desde las 17:00–18:00 y la temperatura cae de 37 a 24 °C entre las 16:00 y las 21:00. La presión sube desde las 18:00. En WRF el giro pleno al sur llega a las 20:00.

{md(w)}

Al entrar el sur, la mediana observada del núcleo no sube. Pasa de 17–21 µg/m³ (15:00–17:00) a 11 a las 20:00 y 5 a la 01:00. La excepción es la estación 8 (Centro), con valores de hasta unos 45 µg/m³ entre las 19:00 y las 23:00. Cerrito desciende de forma sostenida desde el mediodía.

### Por estación (medias de PM₂,₅ por bloque de 4 h; meteorología de la propia estación a las 17:00 y 22:00)
{md(e)}

Cerrito no tiene sensores meteorológicos válidos.

## 4. Subidas discordantes (núcleo urbano)

Definición propia (el umbral es una elección): una serie «sube» si aumenta 5 µg/m³ o más respecto de la hora anterior. La otra «no sube» si aumenta menos de 5. Se marca aparte cuando además se mantiene o baja. Entre paréntesis va el cambio horario. La lista estricta se obtiene filtrando la columna `opuesto` de `salidas/horas_subidas_discordantes.tsv`, y `salidas/cambios_horarios_nucleo.csv` permite aplicar otro umbral.

### Sube la observación y no el modelo ({n1} horas)
{l1}

### Sube el modelo y no la observación ({n2} horas)
{l2}

## Fuentes y código localizados

- Comparación de E10 usada como referencia: `/home/dbaez/investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE/scripts/02_evaluar_chimere_E01_E10_y_202409.py` y su tabla `tablas/03_chimere_fiuna_E01_E10_resumen.tsv`.
- Existe además el reanálisis de E10 para el artículo (en `/tmp/pm25/`, no persistente), que usa otra red y arranca desde el inicio en frío. No se usó.
- Observaciones: `/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/`.
- Salidas de E13: `compute-0-0:/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/`.
- Viento observado: `/home/dbaez/pm25_ml_experiment/03_data_curated/dinac_meteostat_asu_hourly.parquet`.
- WRF en Asunción: `/home/dbaez/entrega_meteo_E01_E15/E13/serie_horaria_asuncion.csv`.
"""
(OUT / "INFORME.md").write_text(txt, encoding="utf-8")
