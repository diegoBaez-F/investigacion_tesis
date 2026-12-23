# UNIDAD 03 — Estructura vertical y contenido informacional de las simulaciones CHIMERE

**Corte:** 2026-12-09.
**Nodos:** `cluster` y `compute-0-0`.
**Ámbito:** los 15 episodios canónicos E01–E15 de `08_chimere_runs_2019_2020`, con énfasis en la columna de Asunción y en el dominio regional completo.
**Carácter:** solo lectura sobre los datos de simulación. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron datos de simulación entre nodos (solo configuración de texto y cabeceras a un área temporal local para comparación) y no se hizo commit.
**Antecedente:** continúa `UNIDAD_01.md` y `UNIDAD_02.md`. No se repite el inventario físico ni la caracterización temporal/espacial.

**Etiquetas:** **[V]** verificado directamente; **[D]** recuperado de documentación previa; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **15 niveles verticales** en coordenada híbrida sigma-presión, con **primera interfaz en 998 hPa** y **techo en 300 hPa** (`pres_top1lev=998`, `pres_topdom=300`, `nlevels=15`) **[V]**.
2. **La columna de Asunción tiene 15 capas:** la primera termina a **17.6 m AGL** y la decimoquinta a **9 608 m AGL** en el estado final de E13 (`2020-10-04 00:00`) **[V]**. El espesor crece de **17.6 m** en la capa 1 a **1 767 m** en la capa 15 **[V]**.
3. **La coordenada vertical es fija en coeficientes pero no en alturas:** `a_vcoord` y `b_vcoord` son idénticos en los 15 episodios, mientras que `hlay` varía entre **17.5 y 18.4 m** en la primera capa y entre **9 449 y 9 608 m** en la superior, según la presión de superficie **[V]**.
4. **El archivo `_out` contiene 141 variables:** 20 de coordenadas/estáticas, 58 especies gaseosas, 7 familias gaseosas, 13 componentes aerosol por bin, 13 diagnósticos aerosol integrados, 6 diagnósticos de PM, 1 concentración numérica por bin, 3 ópticas, 19 meteorológicas/de superficie y 1 régimen químico **[V]**.
5. **El aerosol se resuelve en 10 bins y 13 componentes** (`BCAR`, `DUST`, `OCAR`, `PPM`, `AnA1D`, `AnBmP`, `BiA1D`, `BiBmP`, `ISOPA1`, `H2SO4`, `HNO3`, `NH3`, `WATER`), con diámetros de corte de 0.01 a 40 µm **[V]**.
6. **Hay diagnósticos de PM2.5 y PM10, y su descomposición en biogénico/antropogénico** (`PM25`, `PM25bio`, `PM25ant`, `PM10`, `PM10bio`, `PM10ant`), todos en µg/m³ y con dimensión vertical **[V]**.
7. **La información no se limita a la superficie ni a PM2.5:** el `_out` contiene 65 campos 3D de gases (58 especies + 7 familias), 13 campos de aerosol resueltos por bin (4D: tiempo, bin, nivel, y, x) y 13 campos de aerosol integrados (3D), además de 19 campos 2D de meteorología y superficie. Permite estudiar transporte, química y deposición en toda la columna **[V]**.
8. **Los auxiliares aportan el lado de las fuentes y los sumideros:** `aem` 26 especies antropogénicas, `bem` 14 biogénicas, `dem` polvo, `fem` 42 especies de fuego, `dep` velocidades y flujos secos/húmedos **[V]**.
9. **Los `end` contienen 193 especies internas** (59 gases + 130 bins de aerosol + `M`, `O2`, `N2`, `H2O`) y `hlay`; son el estado interno del modelo, no el producto público **[V]**.
10. **Los `_start` son instantáneas sin eje temporal** (134 variables, dimensiones `(bottom_top, y, x)`); sirven para reiniciar, no para analizar series **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura de `a_vcoord`, `b_vcoord`, `pres_topdom`, `pres_top1lev` y `nlevels` en los archivos de configuración y en las cabeceras `_out`.
- Lectura selectiva de `hlay` en la columna `(j=77, i=119)` de todos los archivos `end.` disponibles (E13, E02, E06, E08, E10, E12), sin cargar el campo 3D completo.
- Lectura de `cut_off_diameters`, `mmd`, `wavelength`, `HGT_M`, `nav_lat`, `nav_lon`.
- Lectura de las 141 variables de `_out`, 134 de `_start`, 202 de `end.`, 120 de `_dep`, y de las auxiliares `_aem`, `_bem`, `_dem`, `_fem`, con nombre, dimensiones, tipo, unidades y `long_name`.
- Lectura del vector `species` de 193 nombres del `end.`
- Contraste con la estructura vertical WRF (44 niveles) descrita en `CARACTERIZACION_DATOS/WRF/OPENCODE/UNIDAD_03.md`.

### 2.2 Criterios

- **Altura AGL:** `hlay` se interpreta como altura sobre el suelo porque la primera capa vale ~17.6 m y la superior ~9.6 km, coherente con un terreno de 101 m y un techo de 300 hPa. La interpretación AGL se marca **[V]/[I]**.
- **Espesor:** diferencia entre techos consecutivos de `hlay`.
- **Componente aerosol:** una de las 13 especies con dimensión `naero`.
- **Bin:** uno de los 10 intervalos de tamaño con dimensión `nbins`.
- **Etiquetas:** **[V]**, **[D]**, **[I]**.

### 2.3 Límites

- No se cargaron perfiles 3D completos de los 15 episodios; `hlay` se leyó en una columna y en los `end` disponibles.
- No se calcularon presiones de capa ni densidades; solo alturas.
- No se evaluó la calidad de la vertical ni el cierre de masa.
- No se generaron figuras ni mapas.
- No se estudiaron las variables internas de los `end` más allá de su inventario y estructura.

---

## 3. Estructura vertical

### 3.1 Coordenada y parámetros

| Atributo | Valor | Etiqueta |
|---|---|---|
| Número de capas | 15 | [V] |
| Tipo | Híbrida sigma-presión | [V]/[D] |
| Primera interfaz | 998 hPa | [V] |
| Techo | 300 hPa | [V] |
| `nlevels` | 15 | [V] |
| Coeficientes `a_vcoord` | 15 valores | [V] |
| Coeficientes `b_vcoord` | 15 valores | [V] |

**Coeficientes [V]:**

```
a_vcoord = [0, 0.00135, 0.00347, 0.00680, 0.01202, 0.02023, 0.03311,
            0.05334, 0.08510, 0.12092, 0.15673, 0.19255, 0.22837,
            0.26418, 0.30000]

b_vcoord = [0.99800, 0.99351, 0.98646, 0.97539, 0.95801, 0.93071, 0.88786,
            0.82056, 0.71490, 0.59575, 0.47660, 0.35745, 0.23830,
            0.11915, 0.00000]
```

Los coeficientes son **idénticos en todos los episodios** (mismo hash de `a_vcoord` y `b_vcoord` en las muestras de los 15 episodios) **[V]**. La coordenada no cambia entre E01 y E15.

### 3.2 Alturas sobre Asunción

Perfil de `hlay` en la celda `(j=77, i=119)` para el estado final de E13 (`end.2020100400`, `2020-10-04 00:00`). Alturas interpretadas como AGL **[V]/[I]**.

| Capa | Techo (m AGL) | Espesor (m) | Presión aproximada |
|---:|---:|---:|---|
| 1 | 17.6 | 17.6 | ~998 hPa |
| 2 | 45.4 | 27.8 | — |
| 3 | 89.1 | 43.7 | — |
| 4 | 158.0 | 68.9 | — |
| 5 | 267.0 | 109.0 | — |
| 6 | 440.1 | 173.1 | — |
| 7 | 717.3 | 277.2 | — |
| 8 | 1 170.1 | 452.8 | — |
| 9 | 1 942.7 | 772.6 | — |
| 10 | 2 885.3 | 942.6 | — |
| 11 | 3 910.8 | 1 025.5 | — |
| 12 | 5 050.4 | 1 139.6 | — |
| 13 | 6 344.7 | 1 294.3 | — |
| 14 | 7 840.6 | 1 495.9 | — |
| 15 | 9 608.1 | 1 767.5 | ~300 hPa |

**Lectura [V]:** la resolución vertical es fina en la capa límite (17.6 m en la primera capa, 28 m en la segunda, 44 m en la tercera) y se estira hacia la estratosfera (1.0–1.8 km en las capas 11–15). Es una vertical adecuada para estudiar la mezcla y el transporte en la baja troposfera, pero **no resuelve la estructura fina de la capa límite**: la primera capa de 17.6 m es más delgada que muchas observaciones de superficie, y la capa 2 ya está a 45 m.

### 3.3 Variación entre fechas y episodios

`hlay` no es constante porque depende de la presión de superficie. Rango observado en los `end` disponibles **[V]**:

| Fuente | Fecha | Capa 1 (m) | Capa 15 (m) |
|---|---|---:|---:|
| E13 | 2020-09-25 | 18.1 | 9 566.3 |
| E13 | 2020-09-26 | 18.2 | 9 522.8 |
| E13 | 2020-09-28 | 17.5 | 9 484.2 |
| E13 | 2020-10-04 | 17.6 | 9 608.1 |
| E02 | 2019-08-28 | 17.9 | 9 504.8 |
| E06 | 2019-11-05 | 18.4 | 9 506.8 |
| E08 | 2020-01-03 | 18.1 | 9 572.5 |
| E10 | 2020-03-18 | 18.2 | 9 608.3 |
| E12 | 2020-08-30 | 18.1 | 9 520.5 |

- Rango de la capa 1: **17.5–18.4 m** (amplitud ~0.9 m).
- Rango de la capa 15: **9 449–9 608 m** (amplitud ~159 m).
- La variación es pequeña y consistente con cambios de presión de superficie, no con cambios de configuración **[V]/[I]**.

### 3.4 Comparación con WRF

| Aspecto | WRF d01 | CHIMERE |
|---|---|---|
| Niveles | 44 masa (+1 escalonado) | 15 |
| Tipo | Híbrida sigma-presión (Klemp) | Híbrida sigma-presión |
| Techo | `p_top = 5 000 Pa` (50 hPa) | 300 hPa |
| Primera capa | ~26.6 m AGL | ~17.6 m AGL |
| Nivel superior | ~20 113 m AGL | ~9 608 m AGL |
| Resolución | Estirada | Estirada |

**Lectura [V]/[I]:** CHIMERE **no usa los 44 niveles WRF directamente**. Interpola la meteorología WRF a sus 15 capas, con un techo mucho más bajo (300 hPa frente a 50 hPa). Esto reduce el dominio vertical a la troposfera (hasta ~9.6 km sobre Asunción) y descarta la estratosfera. Para el estudio de PM y gases reactivos en la baja troposfera es suficiente; para procesos de transporte estratosférico, no.

### 3.5 Consecuencias para el análisis

- **La columna de Asunción tiene 15 capas, no 44.** Cualquier comparación con WRF debe agregar o interpolar.
- **La primera capa es muy fina (17.6 m).** Un promedio de las capas 1–2 representa aproximadamente los primeros 45 m, no los primeros 100 m.
- **El techo es 300 hPa.** La columna no incluye la estratosfera; no sirve para estudiar intercambio estratosfera-troposfera.
- **La vertical es fija en coeficientes pero variable en altura.** Para cálculos de masa o flujos hay que usar `hlay` del estado correspondiente, no una tabla fija.

---

## 4. Inventario de variables de `_out.nc`

### 4.1 Conteo por categoría

| Categoría | Variables | Dimensión principal | Unidades |
|---|---:|---|---|
| Coordenadas y estáticas | 20 | `(y,x)`, `(bottom_top)`, `(nbins)`, `(wavelengths)` | varias |
| Gases (especies) | 58 | `(t, z, y, x)` | ppb vol |
| Gases (familias/diagnósticos) | 7 | `(t, z, y, x)` | ppb vol |
| Aerosol por bin | 13 | `(t, nbins, z, y, x)` | µg/m³ |
| Aerosol integrado | 13 | `(t, z, y, x)` | µg/m³ |
| PM | 6 | `(t, z, y, x)` | µg/m³ |
| Número por bin | 1 | `(t, nbins, z, y, x)` | #/cm³ |
| Ópticas | 3 | `(t, λ, …)` | adimensional |
| Meteorología/superficie | 19 | `(t, y, x)` | varias |
| Régimen químico | 1 | `(t, z, y, x)` | ratio |
| **Total** | **141** | | |

### 4.2 Coordenadas y variables estáticas (20)

| Variable | Dimensiones | Unidades | Función |
|---|---|---|---|
| `cutoff` | `(cutoff)` | — | Índice/etiqueta de cortes |
| `bottom_top` | `(bottom_top)` | — | Índice vertical |
| `nbins` | `(nbins)` | — | Índice de bin |
| `wavelengths` | `(wavelengths)` | — | Índice de longitud de onda |
| `nav_lat` | `(y,x)` | degrees_north | Latitud |
| `nav_lon` | `(y,x)` | degrees_east | Longitud |
| `naero` | `(naero)` | — | Nombres de componentes |
| `time_instant` | `(t)` | s since 1900 | Tiempo instantáneo |
| `time_instant_bounds` | `(t,2)` | — | Bordes |
| `time_counter` | `(t)` | s since 1900 | Tiempo |
| `time_counter_bounds` | `(t,2)` | — | Bordes |
| `time_centered` | `(t)` | s since 1900 | Tiempo centrado |
| `time_centered_bounds` | `(t,2)` | — | Bordes |
| `cut_off_diameters` | `(cutoff)` | m | Diámetros de corte |
| `a_vcoord` | `(bottom_top)` | — | Coeficiente A |
| `b_vcoord` | `(bottom_top)` | — | Coeficiente B |
| `mmd` | `(nbins)` | m | Diámetro medio de masa |
| `wavelength` | `(wavelengths)` | nm | Longitudes de onda |
| `HGT_M` | `(y,x)` | m | Topografía |
| `Times` | `(t)` | — | Fecha/hora |

### 4.3 Gases (58 especies)

Todas con dimensiones `(time_counter, bottom_top, y, x)` y unidades **ppb vol** (volumen de mezcla) **[V]**.

```
APINEN, AnA1D, AnBmP, BPINEN, BiA1D, BiBmP, C2H4, C2H6, C3H6, C5H8,
CARNIT, CH3CHO, CH3COE, CH3COO, CH3COY, CH3O2H, CH4, CO, GLYOX, H2O2,
H2SO4, H2SO4AQ, HCHO, HNO3, HO2, HONO, HUMULE, ISNI, ISOPA1, LIMONE,
MAC, MEMALD, MGLYOX, MVK, N2O5, NC4H10, NH3, NO, NO2, NO3, O3, OCIMEN,
OH, OXYL, PAN, PANH, PPA, SO2, TERPEN, TMB, TOL, oPAN, oRN1, oRO2,
oROOH, obio, obioH, toPAN
```

Cobertura funcional:

- **Ozono y óxidos de nitrógeno:** `O3`, `NO`, `NO2`, `NO3`, `N2O5`, `HONO`, `HNO3`.
- **Radicales y oxidantes:** `OH`, `HO2`, `H2O2`, `CH3O2H`.
- **Compuestos orgánicos volátiles biogénicos:** `C5H8` (isopreno), `APINEN`, `BPINEN`, `LIMONE`, `TERPEN`, `OCIMEN`, `HUMULE`.
- **COV antropogénicos y aromáticos:** `C2H4`, `C2H6`, `C3H6`, `NC4H10`, `CH4`, `TOL`, `TMB`, `OXYL`.
- **Productos de oxidación:** `HCHO`, `CH3CHO`, `CH3COE`, `GLYOX`, `MGLYOX`, `MEMALD`, `MVK`, `MAC`, `PAN`, `oPAN`, `toPAN`, `PANH`, `PPA`.
- **Azufre:** `SO2`, `H2SO4`, `H2SO4AQ`.
- **Amoniaco:** `NH3`.
- **Trazadores de edad/transporte:** `CARNIT`, `ISNI`, `oRN1`, `oRO2`, `oROOH`, `obio`, `obioH`, `CH3COO`, `CH3COY`.

### 4.4 Familias y diagnósticos gaseosos (7)

| Variable | Unidades | Contenido |
|---|---|---|
| `TOTPAN` | ppb vol | PAN total |
| `NOX` | ppb vol | NO + NO2 |
| `OX` | ppb vol | O3 + NO2 (oxidantes) |
| `HOX` | ppb vol | OH + HO2 |
| `NOY` | ppb vol | Nitrógeno reactivo total |
| `ROOH` | ppb vol | Hidroperóxidos orgánicos |
| `HCNM` | ppb vol | HCN + CH3CN |

### 4.5 Aerosoles: 13 componentes × 10 bins

Cada componente `b<comp>` tiene dimensiones `(time_counter, nbins, bottom_top, y, x)` y unidades **µg/m³**; representa la concentración másica en cada bin **[V]**.

| Código | Componente | Origen principal |
|---|---|---|
| `bBCAR` | Carbono negro | Combustión/fuegos |
| `bDUST` | Polvo mineral | GOCART |
| `bOCAR` | Carbono orgánico | Combustión/fuegos |
| `bPPM` | Materia particulada primaria | Antropogénico/fuegos |
| `bAnA1D` | Aerosol orgánico antropogénico (fracción) | SOA antropogénico |
| `bAnBmP` | Aerosol orgánico antropogénico (fracción) | SOA antropogénico |
| `bBiA1D` | Aerosol orgánico biogénico (fracción) | SOA biogénico |
| `bBiBmP` | Aerosol orgánico biogénico (fracción) | SOA biogénico |
| `bISOPA1` | Aerosol de isopreno | SOA biogénico |
| `bH2SO4` | Sulfato | Oxidación de SO2 |
| `bHNO3` | Nitrato | Partición HNO3/NH3 |
| `bNH3` | Amonio | Partición NH3 |
| `bWATER` | Agua aerosol | Higroscopicidad |

**Bins [V]:** 10 intervalos con diámetros de corte (m) `1e-8, 2.2e-8, 4.84e-8, 1.07e-7, 2.35e-7, 5.16e-7, 1.14e-6, 2.5e-6, 5.0e-6, 1.0e-5, 4.0e-5`, equivalentes a **0.01–40 µm**. El diámetro medio de masa (`mmd`) va de `1.48e-8` a `2.0e-5 m` **[V]**.

### 4.6 Aerosoles integrados por componente (13)

Cada `p<comp>` tiene dimensiones `(time_counter, bottom_top, y, x)` y unidades **µg/m³**; es la suma sobre los 10 bins del componente correspondiente **[V]**:

```
pBCAR, pDUST, pOCAR, pPPM, pAnA1D, pAnBmP, pBiA1D, pBiBmP,
pISOPA1, pH2SO4, pHNO3, pNH3, pWATER
```

### 4.7 Diagnósticos de PM (6)

| Variable | Dimensiones | Unidades | Contenido |
|---|---|---|---|
| `PM25` | `(t,z,y,x)` | µg/m³ | PM2.5 total |
| `PM25bio` | `(t,z,y,x)` | µg/m³ | Fracción biogénica de PM2.5 |
| `PM25ant` | `(t,z,y,x)` | µg/m³ | Fracción antropogénica de PM2.5 |
| `PM10` | `(t,z,y,x)` | µg/m³ | PM10 total |
| `PM10bio` | `(t,z,y,x)` | µg/m³ | Fracción biogénica de PM10 |
| `PM10ant` | `(t,z,y,x)` | µg/m³ | Fracción antropogénica de PM10 |

**Nota [V]:** `PM25` y `PM10` son diagnósticos 3D, no solo superficiales. Permiten estudiar la distribución vertical de PM y no reducen el análisis a la capa 1.

### 4.8 Número y ópticas (4)

| Variable | Dimensiones | Unidades | Contenido |
|---|---|---|---|
| `bnum` | `(t, nbins, z, y, x)` | #/cm³ | Concentración numérica por bin |
| `optdaero_ps` | `(t, λ, naero, y, x)` | adimensional | AOD por componente y longitud de onda |
| `optdaero` | `(t, λ, y, x)` | adimensional | AOD total |
| `wavelength` | `(λ)` | nm | 200, 300, 400, 600, 999 |

### 4.9 Meteorología y superficie (19)

Todas con dimensiones `(time_counter, y, x)` **[V]**:

| Variable | Unidades | Contenido |
|---|---|---|
| `pblh` | m | Altura de la capa límite planetaria |
| `u10m` | m/s | Viento zonal a 10 m |
| `v10m` | m/s | Viento meridional a 10 m |
| `ws10m` | m/s | Velocidad del viento a 10 m |
| `usta` | m/s | Velocidad de fricción u* |
| `wsta` | m/s | Velocidad convectiva w* |
| `tem2` | K | Temperatura a 2 m |
| `soim` | m³/m³ | Humedad del suelo |
| `sreh` | % | Humedad relativa superficial |
| `sshf` | W/m² | Flujo turbulento de calor sensible |
| `slhf` | W/m² | Flujo turbulento de calor latente |
| `lspc` | mm | Precipitación de gran escala |
| `topc` | mm | Precipitación total |
| `aerr` | s/m | Resistencia aerodinámica |
| `atte` | [0-1] | Factor de atenuación radiativa |
| `swrd` | W/m² | Radiación de onda corta |
| `albedo` | — | Albedo superficial |
| `copc` | mm | Precipitación convectiva |
| `lastrain` | h | Tiempo desde la última lluvia |

### 4.10 Régimen químico (1)

| Variable | Dimensiones | Unidades | Contenido |
|---|---|---|---|
| `chem_regime` | `(t,z,y,x)` | ratio | Indicador de régimen químico (p. ej., NOx/VOC) |

**Nota [I]:** el `long_name` es «Chemical regime» y la unidad «ratio»; el significado exacto del cociente no está documentado en el archivo. No se interpreta aquí como una clasificación única.

---

## 5. Contenido de los archivos auxiliares

### 5.1 `_aem` — emisiones antropogénicas (34 variables)

26 especies, dimensiones `(t, z, y, x)`, unidades **molecules/cm²/s** **[V]**:

```
APINEN, C2H4, C2H6, C3H6, C5H8, CH3CHO, CH3COE, CH4, CO, HCHO,
HONO, NC4H10, NH3, NO, NO2, OXYL, SO2, H2SO4_fin, TOL, TMB,
OCAR_fin, BCAR_fin, PPM_fin, OCAR_coa, BCAR_coa, PPM_coa
```

Los sufijos `_fin` y `_coa` distinguen fracciones de aerosol (fina y gruesa) **[V]/[I]**.

### 5.2 `_bem` — emisiones biogénicas (21 variables)

14 especies, dimensiones `(t, y, x)`, unidades **g/m²/s** **[V]**:

```
C5H8, APINEN, BPINEN, LIMONE, TERPEN, OCIMEN, HUMULE, NO, CO,
CH3OH, C2H4, CH3CHO, CH3COE, MEMALD
```

### 5.3 `_dem` — polvo (13 variables)

| Variable | Dimensiones | Unidades |
|---|---|---|
| `DUST` | `(t,y,x)` | g/m²/s |
| `eDUST` | `(t,nbins,y,x)` | g/m²/s |

### 5.4 `_fem` — emisiones de fuego (50 variables)

42 especies, dimensiones `(t,z,y,x)`, en **molecules/cm²/s** salvo `BBBCAR_fin` y `BBOCAR_fin` en **g/m²/s** **[V]**:

- **Aerosoles carbonosos:** `BBBCAR_fin`, `BBOCAR_fin`, `BCAR_fin`, `OCAR_fin`, `PPM_fin`, `PPM_coa`, `PPM_big`, `TPPM_fin`, `TPPM_coa`.
- **HAP:** `BaP_fin`, `BbF_fin`, `BkF_fin`.
- **Gases:** `NO`, `NO2`, `HONO`, `CO`, `SO2`, `H2SO4_fin`, `NH3`, `CH4`, `CO2`.
- **COV:** `TOL`, `TMB`, `C2H6`, `NC4H10`, `C2H4`, `C3H6`, `APINEN`, `C5H8`, `OXYL`, `HCHO`, `CH3CHO`, `CH3COE`, `CH3OH`, `C2H5OH`, `DMS`, `ALK4`, `ALK5`, `ARO1`, `ARO2`, `OLE1`, `OLE2`.

### 5.5 `_dep` — deposición (120 variables)

| Grupo | N.º | Dimensiones | Unidades |
|---|---:|---|---|
| `*_gasVd` | 29 | `(t,y,x)` | cm/s |
| `*_gasDRY` | 29 | `(t,y,x)` | g/cm²/6 h |
| `*_gasWET` | 20 | `(t,y,x)` | g/cm²/6 h |
| `*_aerbinDRY` | 13 | `(t,nbins,y,x)` | g/cm²/6 h |
| `*_aerbinWET` | 13 | `(t,nbins,y,x)` | g/cm²/6 h |
| `vsed` | 1 | `(t,nbins,z,y,x)` | cm/s |
| `vaero` | 1 | `(t,nbins,y,x)` | cm/s |
| `aerr` | 1 | `(t,y,x)` | s/m |
| `topc` | 1 | `(t,y,x)` | mm |

**Lectura [V]:** la deposición no se limita a un campo agregado: distingue velocidad seca, flujo seco, flujo húmedo y sedimentación por bin. Permite estudiar el sumidero de cada especie y tamaño.

---

## 6. Archivos `_start` y `end.`

### 6.1 `_start` — instantánea de reinicio

| Atributo | Valor |
|---|---|
| Variables | 134 |
| Eje temporal | **no tiene** (dimensiones `(bottom_top, y, x)`) |
| Contenido | Gases, aerosoles, PM, meteorología, régimen químico |
| Uso | Condición inicial de un tramo |
| Tamaño típico | ~0.6 GB |

**Lectura [V]:** `_start` no es una serie; es una foto del estado. No debe promediarse ni concatenarse como si tuviera tiempo. Su `time_counter` está declarado pero vacío (`0 currently`); las variables no llevan dimensión temporal.

### 6.2 `end.` — estado interno

| Atributo | Valor |
|---|---|
| Variables | 202 |
| Especies internas | 193 |
| Eje temporal | `Time`, 5 registros/día (6 h) |
| Contenido | Concentraciones internas en molecules/cm³, `hlay`, `lat`, `lon`, `m_drad2d`, `m_dtem2d`, `species` |
| Uso | Restart y auditoría |

**Especies internas (193) [V]:**

- **59 gases:** los 58 de `_out` más `CH3O2`.
- **130 bins de aerosol:** `p01…p10` × 13 componentes (`BCAR`, `DUST`, `OCAR`, `PPM`, `AnA1D`, `AnBmP`, `BiA1D`, `BiBmP`, `ISOPA1`, `H2SO4`, `HNO3`, `NH3`, `WATER`).
- **4 especies base:** `M`, `O2`, `N2`, `H2O`.

**Diferencia clave [V]:** `_out` usa **ppb vol** y **µg/m³**; `end` usa **molecules/cm³**. No son intercambiables sin conversión. `_out` es el producto público; `end` es el estado interno del modelo.

### 6.3 Variables exclusivas de `end`

| Variable | Dimensiones | Unidades | Contenido |
|---|---|---|---|
| `hlay` | `(Time, z, y, x)` | m | Altura del techo de capa |
| `lat`, `lon` | `(y,x)` | degrees | Coordenadas |
| `m_drad2d` | `(Time, 240, y, x)` | W/m² | Radiación media diaria/horaria |
| `m_dtem2d` | `(Time, 240, y, x)` | K | Temperatura media |
| `species` | `(193, 23)` | — | Nombres de especies |

### 6.4 Variables exclusivas de `_out`

`_out` añade los diagnósticos que no están en `end`: `PM25`, `PM10`, `PM25bio`, `PM25ant`, `PM10bio`, `PM10ant`, los `b*` en µg/m³, los `p*` integrados, `bnum`, `optdaero`, `optdaero_ps`, `chem_regime`, `pblh`, vientos, radiación, flujos y precipitación. Son productos derivados para análisis, no estados internos **[V]**.

---

## 7. Uniformidad estructural entre episodios

| Comprobación | Resultado | Etiqueta |
|---|---|---|
| Mismo conjunto de 141 variables en `_out` | Sí, en la muestra de 15 | [V] |
| Mismo orden de variables | Sí | [V] |
| Mismas dimensiones | Sí: 219×199×15, 10 bins, 5 λ, 13 aero | [V] |
| Mismos tipos | Sí | [V] |
| Mismas unidades | Sí | [V] |
| Mismos atributos científicos | Sí (`CHIMERE_version`, timesteps, `Labchem`) | [V] |
| Mismos `a_vcoord`/`b_vcoord` | Sí | [V] |
| Misma frecuencia | Sí (24/día) | [V] |
| Mismo dominio | Sí | [V] |

**Conclusión [V]:** no hay diferencias estructurales entre episodios canónicos. Las diferencias son temporales (fechas, duración), de emisiones (2019 vs 2020) y operativas (reinicios, procesos), no de esquema de salida.

---

## 8. Valor informacional para el estudio regional

### 8.1 Lo que el archivo permite

- **Transporte 3D:** vientos a 10 m y campos 3D de especies, con 15 capas hasta 300 hPa.
- **Química:** 58 gases, familias (`NOX`, `OX`, `HOX`, `NOY`), radicales (`OH`, `HO2`), ozono y precursores.
- **Aerosoles:** 13 componentes en 10 bins, PM2.5/PM10 y fracciones bio/ant.
- **Deposición:** velocidades y flujos secos/húmedos por gas y por bin.
- **Emisiones:** antropogénicas, biogénicas, fuego y polvo, por especie y hora.
- **Meteorología de soporte:** PBLH, viento, temperatura, humedad, radiación, precipitación.
- **Óptica:** AOD total y por componente en 5 longitudes de onda.

### 8.2 Lo que no permite

- **No resuelve la estratosfera:** techo 300 hPa.
- **No resuelve la capa límite fina:** primera capa 17.6 m, pero solo 15 niveles.
- **No es un modelo de estación:** es una malla regional; la comparación con FIUNA requiere extraer la celda y representar el área.
- **No contiene observaciones:** todo es simulación.
- **No contiene incertidumbre formal:** no hay ensambles ni intervalos de confianza en `_out`.

### 8.3 Lectura científica

El sistema **no se reduce a PM2.5 superficial en FIUNA**. La estructura permite:

1. Analizar la **columna vertical** sobre Asunción y su evolución.
2. Distinguir **transporte regional** (bordes laterales, vientos, capas altas) de **emisión local**.
3. Separar **fracciones biogénicas y antropogénicas** de PM.
4. Estudiar **deposición** como sumidero.
5. Evaluar **AOD** y su relación con la columna de aerosol.
6. Rastrear **penachos de fuego** mediante `fem` y las especies carbonosas.

---

## 9. Síntesis de hallazgos

1. **15 capas sigma-presión**, techo 300 hPa, primera interfaz 998 hPa.
2. **Columna de Asunción:** 17.6 m a 9 608 m AGL; espesores de 17.6 m a 1 767 m.
3. **Coeficientes verticales idénticos** en todos los episodios; alturas varían <1 m en superficie y <160 m en el tope.
4. **141 variables de salida** con cobertura de gases, aerosoles, PM, óptica, meteorología y régimen químico.
5. **10 bins × 13 componentes** de aerosol, con PM2.5/PM10 y fracciones bio/ant.
6. **Auxiliares completos:** emisiones (antropogénicas, biogénicas, fuego, polvo) y deposición (seca/húmeda, por bin).
7. **`end` con 193 especies internas** en molecules/cm³; `_out` en ppb/µg/m³.
8. **`_start` sin eje temporal**, instantánea de reinicio.
9. **Sin diferencias estructurales entre episodios**; la variabilidad es temporal y de fuentes.
10. **El contenido permite un estudio regional 3D**, no solo superficial.

---

## 10. Limitaciones

- No se cargaron campos 3D completos ni se calcularon perfiles medios por episodio.
- La interpretación AGL de `hlay` es consistente pero no está declarada explícitamente en el atributo; se marca [V]/[I].
- No se convirtieron unidades internas (`molecules/cm³`) a µg/m³ ni se verificó la consistencia masa-especie.
- No se auditó la calidad de los diagnósticos de PM ni de la AOD.
- No se estudió la sensibilidad de la vertical a la presión de superficie más allá de los `end` disponibles.
- No se generaron figuras, no se transfirieron datos de simulación, no se modificaron datos y no se hizo commit.
