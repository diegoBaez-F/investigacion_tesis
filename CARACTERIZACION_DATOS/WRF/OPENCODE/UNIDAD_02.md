# UNIDAD 02 — Caracterización temporal y espacial de las simulaciones WRF

**Corte:** 2026-12-08.
**Nodos:** `cluster` (acceso y coordinación) y `compute-0-0` (datos de simulación).
**Ámbito:** los 15 episodios canónicos E01–E15 de `06_wrf/WRF_EPISODIC_2019_2020`.
**Carácter:** solo lectura. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron archivos entre nodos y no se hizo commit.
**Antecedente:** este documento continúa `UNIDAD_01.md`. No se repite el inventario físico, de volúmenes, duplicados ni de distribución por nodo; aquí se caracteriza la dimensión temporal y la geometría del dominio.

**Etiquetas:** **[V]** verificado directamente en esta unidad; **[D]** recuperado de documentación previa; **[I]** inferencia explícita, no comprobada individualmente.

---

## 1. Resumen ejecutivo

1. **Cobertura efectiva completa:** los 15 episodios conservan exactamente el periodo nominal de `episodes.csv`. El primer estado global es `2019-07-19 00 UTC` (E01) y el último, `2020-11-27 00 UTC` (E15) **[V]**.
2. **Frecuencia de salida horaria:** `history_interval = 60` minutos y `frames_per_outfile = 24`. Cada archivo diario contiene 24 estados horarios, salvo el archivo del extremo final, que contiene un único estado a las 00 UTC del día de cierre **[V]**.
3. **160 archivos diarios únicos y 3.495 estados horarios** en el conjunto de los 15 episodios. La diferencia entre 160 archivos y 145 días de simulación se explica por los 15 archivos de cierre de un solo estado **[V]**.
4. **Continuidad interna perfecta:** en los 15 episodios todos los intervalos entre estados consecutivos son de 1,0 h; no se encontraron faltantes, duplicados ni saltos. La secuencia de E12 también es continua pese a que los días 28–31 fueron reconstruidos después **[V]**.
5. **Un solo dominio d01 de 9 km:** malla escalonada 220 × 200, 219 × 199 celdas de masa, proyección Lambert Conformal, centro en `(-23,5; -58,5)`, paralelos verdaderos `-15` y `-30`, meridiano central `-58,5` **[V]**.
6. **Extensión geográfica:** caja envolvente aproximada `31,55°S–15,16°S` y `68,80°W–48,20°W`; cubre Paraguay, norte de Argentina, sur de Brasil, Uruguay, sectores de Bolivia y el borde del Atlántico Sur. La celda más cercana a Asunción se ubica en `(-25,293; -57,598)`, con terreno de 101,5 m **[V]**.
7. **Diferencias entre episodios:** solo cambian la duración y el número de estados. La grilla, la proyección, la resolución y la frecuencia de salida son idénticas en los 15 episodios. E10 (17 días) y E13 (33 días) son los episodios largos; el resto dura entre 7 y 10 días **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura de la dimensión `Time` y del vector `Times` de **todos** los `wrfout_d01_*` utilizables: 160 archivos. Se excluyeron el archivo `.partial` de E12 y las copias internas de `rebuild/`, que no son productos independientes.
- Uso de `netCDF4` en `cluster` para los episodios con salida en ese nodo y de `ncdump -v Times` en `compute-0-0` para los episodios con salida allí. En ambos casos se leyó solo el vector de tiempos, de 24 × 19 caracteres por archivo.
- Lectura de cabeceras NetCDF (`ncdump -h`) de un archivo representativo por episodio para dimensiones, atributos globales y geometría.
- Lectura de `XLAT` y `XLONG` para el cálculo de la caja envolvente y de la celda más cercana a Asunción. En `compute-0-0` se verificó además la grilla de E01; en `cluster` se usó E08.
- Lectura de `HGT`, `PSFC` y `LANDMASK` de E08 para contextualizar el relieve y la fracción de tierra del dominio.
- Uso de `config/namelist.input` y de los atributos globales del `wrfout` para confirmar frecuencia y dominio.

### 2.2 Criterios

- **Episodio:** E01–E15 de `episodes.csv`; los experimentos `WRF_E13_*` no canónicos quedan fuera de esta unidad.
- **Archivo diario único:** combinación episodio + timestamp del nombre. Las copias entre nodos y las copias de `rebuild/` no crean estados nuevos.
- **Estado temporal:** cada registro de la dimensión `Time`. El archivo de cierre contiene el estado 00 UTC del día final, que es el extremo superior del intervalo nominal.
- **Continuidad:** diferencia entre timestamps consecutivos, ordenados, dentro de cada episodio. Se comprobó la rejilla horaria completa entre el primer y el último estado.
- **Días:** diferencia en días entre el primer y el último timestamp; no es el número de archivos.

### 2.3 Límites

- No se evaluó la calidad física ni la validez científica de los campos; solo la estructura temporal y geométrica.
- No se abrieron los 160 archivos completos: se leyeron `Times` y metadatos, no las variables tridimensionales.
- La verificación de `XLAT`/`XLONG` se hizo en E08 y E01. La uniformidad del resto se apoya en atributos globales y `namelist` idénticos **[I]**.
- No se calcularon hashes de archivos completos. La continuidad se refiere a los timestamps almacenados, no a una validación byte a byte de las copias.
- No se estudia aquí la factibilidad de una simulación anual, por indicación expresa.

---

## 3. Cobertura temporal efectiva

La cobertura observada coincide con el periodo nominal de `episodes.csv` en los 15 casos. La columna «Días» es la diferencia entre el primer y el último estado; «Archivos» cuenta solo los `wrfout` diarios utilizables, sin `.partial` ni duplicados de `rebuild/`.

| Ep. | Periodo nominal UTC (fin exclusivo) | Primer estado | Último estado | Días | Archivos diarios | Estados horarios |
|---|---|---|---:|---:|---:|---:|
| E01 | 2019-07-19 → 2019-07-26 | 2019-07-19 00:00 | 2019-07-26 00:00 | 7 | 8 | 169 |
| E02 | 2019-08-19 → 2019-08-29 | 2019-08-19 00:00 | 2019-08-29 00:00 | 10 | 11 | 241 |
| E03 | 2019-09-06 → 2019-09-13 | 2019-09-06 00:00 | 2019-09-13 00:00 | 7 | 8 | 169 |
| E04 | 2019-09-12 → 2019-09-20 | 2019-09-12 00:00 | 2019-09-20 00:00 | 8 | 9 | 193 |
| E05 | 2019-09-27 → 2019-10-04 | 2019-09-27 00:00 | 2019-10-04 00:00 | 7 | 8 | 169 |
| E06 | 2019-10-30 → 2019-11-06 | 2019-10-30 00:00 | 2019-11-06 00:00 | 7 | 8 | 169 |
| E07 | 2019-12-17 → 2019-12-24 | 2019-12-17 00:00 | 2019-12-24 00:00 | 7 | 8 | 169 |
| E08 | 2019-12-28 → 2020-01-04 | 2019-12-28 00:00 | 2020-01-04 00:00 | 7 | 8 | 169 |
| E09 | 2020-02-05 → 2020-02-12 | 2020-02-05 00:00 | 2020-02-12 00:00 | 7 | 8 | 169 |
| E10 | 2020-03-02 → 2020-03-19 | 2020-03-02 00:00 | 2020-03-19 00:00 | 17 | 18 | 409 |
| E11 | 2020-07-27 → 2020-08-03 | 2020-07-27 00:00 | 2020-08-03 00:00 | 7 | 8 | 169 |
| E12 | 2020-08-24 → 2020-08-31 | 2020-08-24 00:00 | 2020-08-31 00:00 | 7 | 8 | 169 |
| E13 | 2020-09-02 → 2020-10-05 | 2020-09-02 00:00 | 2020-10-05 00:00 | 33 | 34 | 793 |
| E14 | 2020-10-11 → 2020-10-18 | 2020-10-11 00:00 | 2020-10-18 00:00 | 7 | 8 | 169 |
| E15 | 2020-11-20 → 2020-11-27 | 2020-11-20 00:00 | 2020-11-27 00:00 | 7 | 8 | 169 |
| **Total** | — | **2019-07-19 00:00** | **2020-11-27 00:00** | **145** | **160** | **3.495** |

**Lectura [V]:** la cobertura es episódica, no continua. La suma de días de simulación es 145; el intervalo calendario entre el primer y el último estado es mayor porque hay huecos entre episodios. E03 y E04 comparten el estado `2019-09-12 00:00`, pero son simulaciones independientes y no se fusionan; por eso la suma por episodio cuenta dos veces ese día y los días calendario únicos son 144.

---

## 4. Frecuencia de salida y cantidad de estados

### 4.1 Configuración

| Parámetro | Valor | Fuente |
|---|---|---|
| `history_interval` | 60 minutos | `config/namelist.input` **[V]** |
| `frames_per_outfile` | 24 | `config/namelist.input` **[V]** |
| `io_form_history` | 2 (NetCDF clásico) | `config/namelist.input` **[V]** |
| `Time` por archivo diario | 24 (archivo completo) | `ncdump` / `netCDF4` **[V]** |
| `Time` por archivo de cierre | 1 | `ncdump` / `netCDF4` **[V]** |
| Estados por episodio | `24 × días + 1` | derivado de los timestamps **[V]** |

### 4.2 Distribución observada

- **160 archivos diarios**, de los cuales **145 tienen 24 estados** y **15 tienen 1 estado** (el cierre de cada episodio) **[V]**.
- **3.495 estados horarios** en total. La fórmula `24 × 145 + 15 = 3.495` se cumple exactamente **[V]**.
- E13 concentra 793 estados (22,7 % del total); E10 aporta 409 (11,7 %). Los 13 episodios restantes aportan entre 169 y 241 estados cada uno **[V]**.
- El archivo de cierre no es un archivo truncado: es el último registro del tramo y contiene el estado 00 UTC del día final, como se documentó en UNIDAD_01 **[V]**.

---

## 5. Continuidad temporal dentro de cada episodio

Se ordenaron todos los timestamps de cada episodio y se compararon consecutivos. El resultado es homogéneo:

| Ep. | Estados | Intervalos de 1 h | Faltantes | Duplicados | Secuencia |
|---|---:|---:|---:|---:|---|
| E01 | 169 | 168 | 0 | 0 | 2019-07-19 00 → 07-26 00 |
| E02 | 241 | 240 | 0 | 0 | 2019-08-19 00 → 08-29 00 |
| E03 | 169 | 168 | 0 | 0 | 2019-09-06 00 → 09-13 00 |
| E04 | 193 | 192 | 0 | 0 | 2019-09-12 00 → 09-20 00 |
| E05 | 169 | 168 | 0 | 0 | 2019-09-27 00 → 10-04 00 |
| E06 | 169 | 168 | 0 | 0 | 2019-10-30 00 → 11-06 00 |
| E07 | 169 | 168 | 0 | 0 | 2019-12-17 00 → 12-24 00 |
| E08 | 169 | 168 | 0 | 0 | 2019-12-28 00 → 2020-01-04 00 |
| E09 | 169 | 168 | 0 | 0 | 2020-02-05 00 → 02-12 00 |
| E10 | 409 | 408 | 0 | 0 | 2020-03-02 00 → 03-19 00 |
| E11 | 169 | 168 | 0 | 0 | 2020-07-27 00 → 08-03 00 |
| E12 | 169 | 168 | 0 | 0 | 2020-08-24 00 → 08-31 00 |
| E13 | 793 | 792 | 0 | 0 | 2020-09-02 00 → 10-05 00 |
| E14 | 169 | 168 | 0 | 0 | 2020-10-11 00 → 10-18 00 |
| E15 | 169 | 168 | 0 | 0 | 2020-11-20 00 → 11-27 00 |

**Conclusión [V]:** no hay huecos ni duplicados dentro de ningún episodio. Todos los intervalos son exactamente de 1,0 h. La continuidad es independiente de la procedencia física de cada archivo.

### 5.1 Casos que requieren lectura particular

- **E12:** la continuidad horaria es completa (169 estados), aunque UNIDAD_01 documentó que los días 28–31 se completaron después mediante `rebuild/`. La reconstrucción no dejó huecos en `Times`. El archivo `.partial` de 1,39 GB no se contó y no forma parte de la secuencia válida **[V]**.
- **E03/E04:** ambos episodios son continuos por separado. Comparten el timestamp `2019-09-12 00:00`, pero no se concatenan ni se corrigen entre sí **[V]**.
- **E14/E15:** la continuidad se verificó en el destino `/opt/data` de `compute-0-0`, no en el enlace `run` de `/opt/apps` **[V]**.

---

## 6. Extensión geográfica, dimensiones y proyección

### 6.1 Geometría del dominio

| Atributo | Valor | Evidencia |
|---|---|---|
| Dominio | `d01` único | cabeceras y UNIDAD_01 **[V]** |
| Malla escalonada | 220 × 200 | `WEST-EAST_GRID_DIMENSION=220`, `SOUTH-NORTH_GRID_DIMENSION=200` **[V]** |
| Celdas de masa | 219 × 199 | `west_east=219`, `south_north=199` **[V]** |
| Resolución nominal | `DX = DY = 9000 m` | atributos globales **[V]** |
| Proyección | Lambert Conformal | `MAP_PROJ=1`, `MAP_PROJ_CHAR="Lambert Conformal"` **[V]** |
| Centro del dominio | `-23,50002; -58,5` | `CEN_LAT`, `CEN_LON`, `MOAD_CEN_LAT` **[V]** |
| Paralelos verdaderos | `-15` y `-30` | `TRUELAT1`, `TRUELAT2` **[V]** |
| Meridiano central | `-58,5` | `STAND_LON` **[V]** |
| Polo | `90; 0` | `POLE_LAT`, `POLE_LON` **[V]** |

### 6.2 Caja envolvente y esquinas

La malla Lambert no tiene bordes de latitud constante: el punto más austral aparece en el centro del borde sur, no en las esquinas. Por eso la caja envolvente es algo mayor que el rectángulo definido por las cuatro esquinas.

| Elemento | Latitud | Longitud |
|---|---:|---:|
| Mínimo de `XLAT` | -31,54585 | — |
| Máximo de `XLAT` | -15,16423 | — |
| Mínimo de `XLONG` | — | -68,79596 |
| Máximo de `XLONG` | — | -48,20404 |
| Esquina SW | -31,24254 | -68,79596 |
| Esquina SE | -31,24254 | -48,20404 |
| Esquina NW | -15,16423 | -67,65112 |
| Esquina NE | -15,16423 | -49,34888 |

**Lectura [V]:** el dominio abarca el centro-sur de Sudamérica. Incluye Paraguay, el norte de Argentina, el sur de Brasil, Uruguay, sectores de Bolivia y el extremo occidental del Atlántico Sur. No es un dominio centrado exclusivamente en Asunción.

### 6.3 Resolución efectiva y relieve

- La resolución nominal es 9 km. La distancia geodésica entre centros de celda adyacentes es de aproximadamente **9,08 km en el centro** y **8,97 km en el suroeste**, consistente con una proyección Lambert conforme **[V]**.
- El terreno del dominio varía entre **0 m** y **5.596 m**, con media de **743 m**; la fracción de celdas de tierra es **97,4 %** en E08 **[V]**. La presencia de relieve andino en el borde occidental es relevante para la estructura vertical y para cualquier uso regional de las salidas.
- La celda de masa más cercana a Asunción es la `(77, 119)` en indexación 0-based de la malla 199 × 219, en `(-25,29287; -57,59796)`, con `HGT = 101,47 m` **[V]**.

### 6.4 Uniformidad entre episodios

Los atributos globales de los 15 `wrfout` son idénticos en `DX`, `DY`, `CEN_LAT`, `CEN_LON`, `TRUELAT1`, `TRUELAT2`, `STAND_LON`, `MAP_PROJ` y dimensiones; solo cambian los atributos de fecha (`START_DATE`, `SIMULATION_START_DATE`, `JULDAY`, `JULYR`) **[V]**. La grilla de E01 en `compute-0-0` reproduce los mismos mínimos y máximos de `XLAT`/`XLONG` que E08 en `cluster` **[V]**. Por tanto, no hay diferencias espaciales entre episodios; la uniformidad para todos los archivos se infiere de estos controles **[I]**.

---

## 7. Diferencias relevantes entre episodios

1. **Duración:** E10 (17 días, 409 estados) y E13 (33 días, 793 estados) son los únicos episodios largos. E02 dura 10 días y E04 8 días; los demás duran 7 días **[V]**.
2. **Número de archivos:** varía en la misma proporción que la duración (8–34 archivos por episodio) **[V]**.
3. **Continuidad:** no hay diferencias; todos los episodios son horarios y continuos **[V]**.
4. **Grilla y proyección:** no hay diferencias; el dominio es el mismo d01 de 9 km en todos los casos **[V]**.
5. **Procedencia de archivos:** E12 tiene una historia de reconstrucción y E14/E15 residen en `/opt/data`; son diferencias operativas, no temporales ni geométricas **[V]**.

---

## 8. Lo comprobado, lo inferido y lo pendiente

### 8.1 Comprobado directamente

- Los 15 episodios cubren su periodo nominal.
- 160 archivos diarios y 3.495 estados horarios.
- 24 estados por archivo diario y 1 en el archivo de cierre.
- Intervalos de 1 h sin faltantes ni duplicados en los 15 episodios.
- Dominio único d01, 220 × 200 escalonado, 219 × 199 celdas de masa, 9 km, Lambert Conformal.
- Caja envolvente y celda de Asunción.
- E12 continuo pese al rebuild; `.partial` excluido.
- Frecuencia horaria en los 160 archivos, verificada leyendo `Times` en todos ellos.

### 8.2 Inferido

- La constancia exacta de `XLAT`/`XLONG` en los 15 archivos, a partir de atributos globales y `namelist` idénticos y de la verificación en E08 y E01.

### 8.3 Pendiente

- Si se requiere una trazabilidad byte a byte, calcular hashes de los archivos duplicados E09/E11/E13; no se hizo por costo de lectura.
- Si se usará E12 como serie única, documentar la secuencia exacta del rebuild y conservar el `namelist` de la ejecución que produjo los días 28–31.
- Si se concatenarán episodios, definir un criterio explícito para el solapamiento E03/E04 del 2019-09-12.

---

## 9. Anexo: comandos de reproducción

```bash
# Dimensión Time y vector de tiempos de un archivo
ncdump -h  /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | head -20
ncdump -v Times /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | sed -n '/^data:/,$p'

# Conteo de estados por episodio (netCDF4 en cluster)
python3 - <<'PY'
from netCDF4 import Dataset
from datetime import datetime
import glob, os
for e in ['E08','E09','E10','E11','E12','E13']:
    d=glob.glob(f'/opt/apps/chimere/projects/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/{e}_*')[0]
    files=sorted(f for f in glob.glob(d+'/run/wrfout_d01_*') if not f.endswith('.partial'))
    ts=[]
    for f in files:
        with Dataset(f) as ds:
            ts += [datetime.strptime(b''.join(r).decode(),'%Y-%m-%d_%H:%M:%S') for r in ds.variables['Times'][:]]
    print(e, len(files), len(ts), ts[0], ts[-1])
PY

# Geometría y atributos globales
ncdump -h /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | \
  grep -E ':(DX|DY|MAP_PROJ|CEN_LAT|CEN_LON|TRUELAT1|TRUELAT2|STAND_LON|WEST-EAST_GRID_DIMENSION|SOUTH-NORTH_GRID_DIMENSION)'
```

**Rutas de referencia:** las de UNIDAD_01, sección 13. E14/E15 se leen en `/opt/data/chimere/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/`.
