# UNIDAD 02 — Cobertura espacial y temporal, resolución y estructura de los archivos

**Corte:** 9 de diciembre de 2026.
**Ámbito:** GFAS crudo local (GRIB 2019–2020), producto intermedio `EMISf` y diagnóstico `_fem` de CHIMERE.
**Carácter:** solo lectura; no se descargó, simuló ni modificó nada.

**Etiquetas:** **[V]** verificado directamente; **[D]** documentación/inventario previo; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **Cobertura temporal completa:** 2019-01-01 a 2020-12-31, 731 días consecutivos, en 24 archivos mensuales por colección. **[V]**
2. **Resolución espacial cruda:** malla regular de 0,1° × 0,1°, 310 × 265 = **82.150 celdas**, latitud −10,15…−36,55°, longitud −73,95…−43,05°. **[V]**
3. **Frecuencia cruda:** un campo **diario** por variable, promedio `0–24 h`; no hay subdiario en el GRIB. **[V]**
4. **Dominio:** cubre Sudamérica, el Atlántico sur adyacente y parte del Pacífico oriental; es más amplio que el dominio CHIMERE de Paraguay. **[V]**
5. **Producto `EMISf`:** 219 × 199 celdas, 24 horas, 42 especies, entre 42.710 y 42.719 “sources” según nodo, 54 variables. **[D]**
6. **Producto `_fem`:** 219 × 199 × 15 niveles, 24 estados horarios por día, 42 especies y 50 variables. **[D]/[V]**
7. **Cobertura episódica:** 144 días únicos de `EMISf` y de `_fem` para E01–E15; E03 aporta 6 días (comparte el 2019-09-12 con E04) y E13 aporta 33 días. **[D]**
8. **E13:** el inventario de septiembre mostraba 25 días de `_fem`; la verificación CHIMERE de diciembre reporta 33 días completos. Se prioriza la verificación más reciente. **[D]/[V]**
9. **La materia prima es diaria, pero la emisión que usa CHIMERE es horaria:** emiFIRES copia el valor diario a las 24 horas y aplica un perfil diurno. **[V]**
10. **No hay niveles verticales en el GRIB ni en `EMISf`:** la verticalización ocurre dentro de CHIMERE con `ifirevprof=1`. **[V]/[I]**

---

## 2. Cobertura espacial

### 2.1 Malla cruda

| Elemento | Valor | Etiqueta |
|---|---|---|
| Proyección | latitud/longitud regular (`regular_ll`) | [V] |
| `Ni` | 310 | [V] |
| `Nj` | 265 | [V] |
| Resolución | 0,1° × 0,1° | [V] |
| Latitud primera | −10,15° | [V] |
| Latitud última | −36,55° | [V] |
| Longitud primera | −73,95° | [V] |
| Longitud última | −43,05° | [V] |
| Celdas | 82.150 | [V] |
| Área solicitada a ADS | N −10,1; W −74,0; S −36,6; E −43,0 | [D] |

**Lectura [V]:** el recorte de ADS deja una malla algo más amplia que el rectángulo solicitado en los bordes (0,05° por lado). No es un error: es la malla nativa de GFAS v1.2 recortada al área.

### 2.2 Relación con el dominio CHIMERE

| Dominio | Celdas | Resolución | Proyección | Fuente |
|---|---:|---|---|---|
| GFAS crudo | 310 × 265 | 0,1° | regular lat/lon | [V] |
| CHIMERE | 219 × 199 × 15 | ≈9 km | Lambert conformal | [D]/[V] |

El dominio CHIMERE es mucho más pequeño que el dominio GFAS. La cadena emiFIRES recorta, remuestrea y asigna las emisiones de la malla de 0,1° a la malla de 219×199 usando pesos de uso del suelo. **[V]/[I]**

---

## 3. Cobertura temporal

### 3.1 Colección cruda

| Elemento | Valor |
|---|---|
| Inicio | 2019-01-01 |
| Fin | 2020-12-31 |
| Días | 731 (365 + 366) |
| Archivos mensuales | 24 por colección |
| Frecuencia | diaria |
| `stepRange` | `0-24` |
| `stepType` | `avg` |
| `dataType` | `ga` |
| Meses faltantes | 0 |
| Días faltantes | 0 |

**Lectura [V]:** cada archivo mensual contiene exactamente los días del mes. Febrero de 2019 tiene 532 mensajes (28×19) y febrero de 2020 tiene 551 (29×19); el resto sigue el calendario. No hay huecos.

### 3.2 Cobertura de los productos derivados

| Producto | Días únicos | Periodo | Observación |
|---|---:|---|---|
| `EMISf` | 144 | 2019-07-19 → 2020-11-26 | Cubre la unión de E01–E15 |
| `_fem` | 144 | 2019-07-19 → 2020-11-26 | 42 especies, 24 h/día |
| `_out` | 144 | 2019-07-19 → 2020-11-26 | Salida principal CHIMERE |

> Los 144 días son la unión de los episodios, no un año continuo. E01–E15 son ventanas episódicas de 6 a 33 días.

### 3.3 Cobertura por episodio

| Episodio | Inicio | Fin exclusivo | Días nominales | `EMISf` | `_fem` | `_out` | Estado |
|---|---|---:|---:|---:|---:|---:|---|
| E01 | 2019-07-19 | 2019-07-26 | 7 | 7 | 7 | 7 | completo |
| E02 | 2019-08-19 | 2019-08-29 | 10 | 10 | 10 | 10 | completo |
| E03 | 2019-09-06 | 2019-09-13 | 7 | 6 | 6 | 6 | parcial nominal; comparte 2019-09-12 con E04 |
| E04 | 2019-09-12 | 2019-09-20 | 8 | 8 | 8 | 8 | completo |
| E05 | 2019-09-27 | 2019-10-04 | 7 | 7 | 7 | 7 | completo |
| E06 | 2019-10-30 | 2019-11-06 | 7 | 7 | 7 | 7 | completo |
| E07 | 2019-12-17 | 2019-12-24 | 7 | 7 | 7 | 7 | completo |
| E08 | 2019-12-28 | 2020-01-04 | 7 | 7 | 7 | 7 | completo; cruza el año |
| E09 | 2020-02-05 | 2020-02-12 | 7 | 7 | 7 | 7 | completo |
| E10 | 2020-03-02 | 2020-03-19 | 17 | 17 | 17 | 17 | completo |
| E11 | 2020-07-27 | 2020-08-03 | 7 | 7 | 7 | 7 | completo |
| E12 | 2020-08-24 | 2020-08-31 | 7 | 7 | 7 | 7 | completo |
| E13 | 2020-09-02 | 2020-10-05 | 33 | 33 | 33 | 33 | completo; snapshot previo mostraba 25 |
| E14 | 2020-10-11 | 2020-10-18 | 7 | 7 | 7 | 7 | completo |
| E15 | 2020-11-20 | 2020-11-27 | 7 | 7 | 7 | 7 | completo; 7 días en el producto |

**Lectura [D]/[V]:** la cobertura nominal de E01–E15 está completa salvo E03, que aporta 6 de 7 días porque el 2019-09-12 se atribuye a E04. E13 está completa con 33 días según la verificación CHIMERE de diciembre; el inventario de septiembre era una instantánea con 25 días.

---

## 4. Estructura del GRIB crudo

### 4.1 Organización de mensajes

Cada archivo mensual contiene, por cada día y cada variable, un mensaje GRIB. Ejemplo de enero de 2019:

| Colección | Variables | Días | Mensajes | Tamaño |
|---|---:|---:|---:|---:|
| Original | 19 | 31 | 589 | 191.062.362 B |
| Complementaria | 24 | 31 | 744 | 244.558.752 B |

Cada mensaje tiene:

| Campo | Valor |
|---|---|
| `shortName` | p. ej. `pm2p5fire`, `frpfire`, `apt` |
| `name` | nombre largo GFAS |
| `units` | `kg m**-2 s**-1`, `W m**-2`, `m`, `dimensionless` |
| `paramId` | 210xxx |
| `dataDate` | YYYYMMDD |
| `stepRange` | 0-24 |
| `stepType` | avg |
| `typeOfLevel` | surface |
| `level` | 0 |
| `gridType` | regular_ll |
| `Ni`, `Nj` | 310, 265 |

### 4.2 Muestras de actividad

Se leyeron cuatro días completos para comprobar que el campo no está vacío y que las variables auxiliares son coherentes:

| Día | Celdas con PM2,5 > 0 | PM2,5 máx (kg m⁻² s⁻¹) | FRP máx (W m⁻²) | `apt` máx (m) | `mami` máx (m) |
|---|---:|---:|---:|---:|---:|
| 2019-08-19 | 1.211 | 5,27 × 10⁻⁸ | 13,68 | 6.700 | 4.909 |
| 2019-09-12 | 1.258 | 7,76 × 10⁻⁸ | 8,93 | 8.300 | 5.378 |
| 2020-09-02 | 620 | 2,01 × 10⁻⁷ | 52,27 | 4.482 | 3.773 |
| 2020-09-15 | 885 | 1,80 × 10⁻⁷ | 20,72 | 5.700 | 4.671 |

**Lectura [V]:** GFAS tiene señal de quema en los días analizados. Las celdas con PM2,5 positivo son cientos a pocos miles, mientras que `offire` cubre decenas de miles de celdas porque representa la fracción del área observada, no el área quemada. La FRP máxima de 52,27 W m⁻² en 2020-09-02 es coherente con un evento intenso.

### 4.3 Estacionalidad mensual

El barrido de los 731 días de `pm2p5fire` muestra que **todos los meses tienen al menos una celda positiva** en el dominio amplio, pero la actividad se concentra de agosto a octubre:

| Periodo | Días con PM2,5 > 0 | Celdas positivas/mes | PM2,5 máx (kg m⁻² s⁻¹) |
|---|---:|---:|---:|
| 2019-01 a 2019-04 | 120/120 | 3.916–6.922 | 3,0–6,4 × 10⁻⁸ |
| 2019-08 | 31/31 | 39.889 | 3,88 × 10⁻⁷ |
| 2019-09 | 30/30 | **48.215** | 2,84 × 10⁻⁷ |
| 2020-08 | 31/31 | 31.609 | 6,69 × 10⁻⁷ |
| 2020-09 | 30/30 | 25.426 | **5,66 × 10⁻⁷** |
| 2020-10 | 31/31 | 22.069 | 2,22 × 10⁻⁷ |

**Lectura [V]:** el máximo mensual de celdas positivas ocurre en septiembre de 2019; el máximo de intensidad puntual, en septiembre de 2020. La tabla mensual completa está en `tablas/actividad_mensual_pm25.tsv`. “Día con fuego” aquí significa al menos una celda positiva en todo el dominio sudamericano, no un incendio local en Paraguay.

---

## 5. Estructura del producto `EMISf`

### 5.1 Dimensiones y variables

| Elemento | Valor |
|---|---|
| Formato | NetCDF4 |
| Dimensiones | `west_east=219`, `south_north=199`, `hours=24`, `sources=42.710` o `42.719`, `nemisf=42`, `SpStrLen=23` |
| Variables | 54 |
| Especies | 42 |
| Diagnósticos | `cumburntarea`, `mami`, `offire`, `frpfire`, `apt`, `cfire`, `crfire` |
| Coordenadas | `lon`, `lat`, `ilatsources`, `ilonsources`, `species` |
| Frecuencia | 24 valores horarios por día |
| Entrada cruda | diaria (`raw input data time frequency: daily`) |

### 5.2 Atributos globales

| Atributo | Valor |
|---|---|
| `Title` | `emifireCAMS for CHIMERE v2022` |
| `Sub-title` | `Hourly fire emissions for all species per day` |
| `Chimere_type` | `EMISSIONS` |
| `Generating_process` | `emifiresCAMS` |
| `Conventions` | `CAMS` |
| `Domain` | `PARAGUAY` |
| `Emission_version` | `v2022` |
| `Year_of_data`, `Month_of_data`, `Day_of_data` | fecha del archivo |
| `history` | `unknown` |
| `raw input data time frequency:` | `daily` |

**Lectura [D]:** el producto se declara “emifireCAMS v2022”, aunque el código disponible es `emiFIRES_CAMSv2023r2`. La diferencia de versión se documenta como incertidumbre; no se corrige.

### 5.3 Dos variantes de `sources`

| Nodo | `sources` | Episodios donde aparece |
|---|---:|---|
| `cluster` | 42.710 | Todos los episodios con emisión en ese nodo |
| `compute-0-0` | 42.719 | E03, E04, E07, E09, E11, E13, E14, E15 |

La diferencia de **9 celdas** no está explicada por la documentación local. Puede deberse a una máscara de uso del suelo o a una versión distinta del paso de remuestreo. No se resolvió; se conserva como discrepancia. **[V]/[I]**

---

## 6. Estructura del diagnóstico `_fem`

| Elemento | Valor |
|---|---|
| Formato | NetCDF4 |
| Dimensiones | `x=219`, `y=199`, `bottom_top=15`, `time_counter=24`, `axis_nbounds=2` |
| Variables | 50 |
| Especies | 42 |
| Coordenadas/tiempo | `nav_lat`, `nav_lon`, `bottom_top`, `time_instant`, `time_instant_bounds`, `time_counter`, `time_counter_bounds`, `Times` |
| Niveles | 15 |
| Frecuencia | 24 estados por día |
| `CHIMERE_version` | `chimere_v2023r3` |
| `Domain` | `PARAGUAY` |
| `CHIMERE_type` | `out` |
| `Physical_timestep` | 20 (minutos, según la caracterización CHIMERE) |
| `Chemical_timestep` | 20 (minutos) |

**Lectura [D]/[V]:** `_fem` es la emisión ya verticalizada por CHIMERE. No contiene los diagnósticos `apt`, `mami`, `frpfire`, etc.; solo las 42 especies. La verticalización se estudia en la UNIDAD 04.

---

## 7. Alineación temporal y límites

### 7.1 Alineación

- **Crudo:** fecha diaria `D`, promedio `D 00:00–24:00`.
- **`EMISf`:** archivo diario `D`, 24 valores horarios; el valor diario se copia y se modula con un perfil diurno.
- **`_fem`:** archivo diario `D`, 24 estados; el estado `01` corresponde a `D 01:00` y el `24` a `D+1 00:00`, según la convención CHIMERE documentada.
- **Episodios:** cada ventana usa los días `inicio` a `fin_exclusivo − 1`.

### 7.2 Límites

- No se auditó la continuidad interna de todos los campos; se verificaron conteos, fechas y muestras.
- No se comprobó la correspondencia exacta entre el GRIB local y los NetCDF diarios que usó emiFIRES; la colección local es una reconstrucción compatible, no necesariamente el archivo de entrada original.
- No se verificó la calidad de los valores ni la coherencia entre especies.
- No se dispone de los `EMISf`/`_fem` locales; su estructura se toma de cabeceras e inventarios previos.

---

## 8. Síntesis

GFAS crudo cubre **731 días continuos** en una malla de **0,1° (310×265)** y frecuencia **diaria**. El producto `EMISf` lo traduce a **219×199, 24 h y 42 especies**; CHIMERE lo verticaliza a **15 niveles** en `_fem`. La cobertura episódica es de **144 días únicos**: completa para E01–E15, con E03 en 6/7 días por el día compartido con E04 y E13 en 33 días según la verificación CHIMERE. Las diferencias de `sources` y de versión quedan documentadas como incertidumbres.
