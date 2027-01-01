from datetime import datetime, timedelta, timezone
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
import pandas as pd
from malla import OUT, CELLS, cell_id, lat, lon, polygons

firms = pd.read_csv(OUT/"firms_detecciones.csv")
gfas = pd.read_csv(OUT/"gfas_diario_por_celda.csv")
hourly = pd.read_csv(OUT/"perfil_horario_aplicado.csv")
report = pd.read_csv(OUT/"resumen_horario.csv")
assert len(firms)==735 and len(gfas)==24 and len(hourly)==576 and len(report)==11
assert set(firms.celda)=={cell_id(c) for c in CELLS}

ids = pd.DataFrame([
    {"numero_mapa":index,"celda":cell_id(c),"fila_desde_cero":c[0],"columna_desde_cero":c[1],
     "lat_centro":lat[c],"lon_centro":lon[c],"area_km2":polygons[c].area/1e6}
    for index,c in enumerate(CELLS,1)
])
ids.to_csv(OUT/"celdas_emisoras.csv",index=False,float_format="%.8g")
mass = gfas.pivot(index="celda",columns="dia_utc",values="PM25_GFAS_kg_dia_utc").div(1000)
count = firms.groupby(["celda","fecha_local"]).size().unstack(fill_value=0)
joined = ids[["numero_mapa","celda"]].set_index("celda").join(
    mass.rename(columns={x:f"GFAS {str(x)[-2:]} UTC (t/d)" for x in mass.columns})
).join(count.rename(columns={x:f"FIRMS {x[-2:]} local" for x in count.columns}))
joined.to_csv(OUT/"resumen_GFAS_FIRMS_por_celda.csv",float_format="%.3f")

lines=[
    "E12 · Penacho simulado sobre Asunción · 30 de agosto de 2020",
    "",
    "ATLAS Y SERIE HORARIA",
    "El PDF tiene 11 páginas, una por media horaria local de 08–09 a 18–19 h.",
    "PM2,5 de CHIMERE y viento WRF se promediaron entre los estados guardados que delimitan cada hora.",
    "Las flechas de WRF representan el flujo a 10 m. Se rotaron los componentes a este y norte con los campos de la malla.",
    "La superficie de CHIMERE corresponde a la capa inferior, representada por celda. La escala de color es común.",
    "El corte pasa por el centro ponderado de las ocho celdas emisoras (25,79330° S, 57,47147° O) y la celda de Asunción, a 56,88 km.",
    "El corte se extiende 20 km al sur del bloque y 28 km al norte de Asunción para mostrar la continuidad del campo.",
    "Las interfaces de CHIMERE se ubicaron por interpolación logarítmica de presión entre niveles WRF. Alturas sobre el terreno de cada punto.",
    "El corte interpola horizontalmente por capa y la línea de trazos y puntos muestra la altura de capa límite archivada.",
    "Los máximos del mapa y del corte corresponden solo al sector y a las alturas representadas. No son máximos del dominio completo.",
    "Los mapas muestran la evolución de la concentración simulada. No se rastreó una pluma etiquetada por fuente.",
    "",
    "Hora local    CHIMERE en Asunción    Núcleo observado    Cerrito observado",
]
for row in report.itertuples():
    lines.append(f"{row.hora_local[11:16]} {row.PM25_Asuncion_CHIMERE_ug_m3:>19.2f} {row.PM25_nucleo_observado_ug_m3:>20.2f} {row.PM25_Cerrito_observado_ug_m3:>20.2f}")
lines.extend([
    "Concentraciones en µg/m³.",
    "A las 08 h la concentración superficial simulada en Asunción era de 42,34 µg/m³ y el corte mostraba una franja elevada.",
    "El máximo en el sector del mapa se mantuvo al sur de Asunción hasta las 15 h. La concentración en Asunción alcanzó 560,13 µg/m³ a las 14 h.",
    "Desde las 16 h el máximo superficial del sector pasó al norte de la ciudad. A las 18 h, Asunción registró 105,78 µg/m³ en la simulación.",
    "",
    "GFAS Y FIRMS",
    "El resumen por celda usa masas GFAS en toneladas de PM2,5 por día UTC y conteos FIRMS por día civil local.",
    "GFAS v1.2, flujo pm2p5fire del GRIB de agosto. Se integra cada flujo nativo de 0,1° sobre el área solapada con cada polígono CHIMERE y durante 86 400 s.",
    "Esta asignación geométrica del inventario es independiente del preprocesamiento de especies que recibió CHIMERE.",
    "FIRMS, tres archivos históricos del servidor (MODIS Terra y Aqua, VIIRS S-NPP y NOAA-20). Se asignó por el centro de cada detección dentro del polígono.",
    "Se conservaron los tipos y niveles de confianza del catálogo, incluida una detección de tipo 3 y las de baja confianza. Los registros no equivalen a incendios únicos.",
    "",
    joined.round(1).to_string(),
    "",
    "PERFIL APLICADO",
    "El PDF y los CSV del perfil usan las emisiones preprocesadas guardadas de las ocho celdas. Cubren los días UTC del 29 al 31.",
    "La hora local abarca desde las 20 h del día 28 hasta las 19 h del 31. Las líneas verticales marcan las medianoches UTC internas.",
    "El preprocesador modula el flujo diario con un perfil gaussiano en hora solar local, centrado a las 13,5 h solares, desviación de 2 h y fracción uniforme de 0,2.",
    "Para cada especie reactiva, el factor es 0,2 + 0,8 × 24/(2√(2π)) × exp(−0,5 × ((h_solar − 13,5)/2)²).",
    "Las tasas se reconstruyeron sumando los modos de carbono orgánico, carbono negro, material primario y sulfato que usa el diagnóstico archivado, con su fracción inferior a 2,5 µm.",
    "Se comprobó el total horario del diagnóstico archivado para los días 29 y 30. El máximo del bloque del día 30 fue de 369,42 t/h a las 13 h locales.",
    "La tasa horaria preprocesada y la tasa diaria nativa GFAS tienen operadores distintos. Se informan por separado.",
    "",
    "FUENTES",
    "CHIMERE, chim_paraguay_fnl_cams_gfas_2020083000_24_out.nc",
    "WRF, E12_20200824_20200831/run/wrfout_d01_2020-08-30_00:00:00",
    "Emisiones, EMISf_PARAGUAY_20200829.nc a EMISf_PARAGUAY_20200831.nc y diagnóstico origen_penacho_E12",
    "Los archivos del manuscrito y las simulaciones guardadas se usaron en solo lectura.",
])
(OUT/"LEEME.txt").write_text("\n".join(lines)+"\n")
zone=timezone(timedelta(hours=-3))
end=datetime.now(zone)
log=OUT/"tiempos.txt"
begin=datetime.strptime(log.read_text().splitlines()[0].split(" ",1)[1],"%Y-%m-%d %H:%M:%S %z")
with log.open("a") as f:
    f.write(f"fin {end:%Y-%m-%d %H:%M:%S %z}\n")
    elapsed=int((end-begin).total_seconds())
    f.write(f"duracion {elapsed//60} min {elapsed%60:02d} s\n")
names=[
    "LEEME.txt","tiempos.txt","recorrido_e12_30-08-2020.pdf","resumen_horario.csv",
    "celdas_emisoras.csv","firms_detecciones.csv","firms_resumen_por_celda_y_satelite.csv",
    "gfas_diario_por_celda.csv","gfas_pixeles_y_solapes.csv","resumen_GFAS_FIRMS_por_celda.csv",
    "perfil_horario_aplicado.pdf","perfil_horario_aplicado.csv","perfil_horario_total_bloque.csv",
]
with ZipFile(OUT/"recorrido_E12_y_emisiones.zip","w",ZIP_DEFLATED) as archive:
    for name in names:
        archive.write(OUT/name,name)
with ZipFile(OUT/"recorrido_E12_y_emisiones.zip") as archive:
    assert archive.testzip() is None
print(log.read_text(), end="")
