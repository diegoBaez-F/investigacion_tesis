# UNIDAD 03 — Estructura vertical y contenido informacional de las simulaciones WRF

**Corte:** 2026-12-08.
**Nodos:** `cluster` y `compute-0-0`.
**Ámbito:** los 15 episodios canónicos E01–E15 de `06_wrf/WRF_EPISODIC_2019_2020`.
**Carácter:** solo lectura. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron archivos entre nodos y no se hizo commit.
**Antecedente:** continúa `UNIDAD_01.md` y `UNIDAD_02.md`. No se repite el inventario físico ni la caracterización temporal/espacial.

**Etiquetas:** **[V]** verificado directamente; **[D]** recuperado de documentación previa; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **44 niveles verticales de masa y 45 niveles escalonados** (`e_vert=45`, `bottom_top=44`, `bottom_top_stag=45`). La coordenada es híbrida sigma-presión (`hybrid_opt=2`, forma cúbica de Klemp) con techo en `p_top = 5.000 Pa` **[V]**.
2. **El nivel de masa más bajo está a ~26,6 m AGL** en la columna de Asunción y el más alto a ~20.113 m AGL, con ~54,2 hPa de presión. La primera capa tiene ~53 m de espesor; la resolución vertical se estira con la altura (`dzstretch_s=1,1`) **[V]**.
3. **La coordenada vertical no es una grilla z fija:** `ZNU`/`ZNW` son constantes en el tiempo, pero las alturas geopotenciales de los niveles varían con la presión de superficie y el terreno. En la columna de Asunción, el nivel 1 cambia ~0,4 m entre el primer y el último estado del día; el tope cambia ~3 m **[V]**.
4. **Hay 4 capas de suelo** en `ZS = 0,05; 0,25; 0,70; 1,50 m`, con espesores `0,10; 0,30; 0,60; 1,00 m` **[V]**.
5. **Los 15 episodios contienen exactamente el mismo conjunto de 218 variables**, con los mismos nombres, dimensiones, tipos, unidades, descripciones y orden. Solo cambian los atributos globales de fecha y la longitud de `Time`. No hay diferencias estructurales entre episodios canónicos **[V]**.
6. **El archivo contiene información de dominio completo**, no solo variables extraídas sobre estaciones: 16 variables 3D atmosféricas pronósticas, 28 variables 3D diagnósticas, 4 variables 3D de suelo, 9 variables 2D de superficie/estado, 44 variables 2D de superficie diagnósticas, 12 acumuladas, 44 estáticas, 4 de masa/columna, 45 coordenadas/constantes, 6 de forzamiento SCM y 6 semillas estocásticas **[V]**.
7. **La estructura vertical y el inventario permiten estudiar la atmósfera regional completa**, incluida la columna sobre Asunción y el resto del dominio, sin reducir el análisis a las estaciones FIUNA ni a un conjunto de predictores **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura de cabeceras NetCDF (`ncdump -h`) de un `wrfout` representativo por episodio: 15 cabeceras. Se extrajeron dimensiones, atributos globales y, para cada variable, nombre, tipo, dimensiones, `units`, `description`, `stagger`, `FieldType`, `MemoryOrder` y `coordinates`.
- Comparación automática de las 15 cabeceras: conjunto y orden de variables, dimensiones, tipos y metadatos de cada variable; atributos globales.
- Lectura de `ZNU`, `ZNW`, `ZS`, `DZS`, `P_TOP`, `ZETATOP`, `HGT` y de una columna vertical de `PH`, `PHB`, `P` y `PB` en E08, en la celda de masa más cercana a Asunción `(77, 119)`. No se cargaron campos 3D completos de los 15 episodios.
- Contraste de constancia temporal de un conjunto de campos 2D de E08 (primer vs. último `Time`) para separar estáticos de actualizados por el modelo de superficie.
- Uso del `README.namelist` de WRF V4.3.3 para traducir los códigos numéricos de los esquemas y opciones, cuando fue necesario.

### 2.2 Criterios de clasificación

La clasificación es funcional y no exclusiva. Un campo puede ser, a la vez, 2D y estático, o 3D y diagnóstico. La columna «Categoría» indica la clase principal usada en este documento:

- **3D atmósfera pronóstica:** variables de estado atmosférico que evolucionan con el modelo.
- **3D diagnóstica:** campos derivados, tendencias, flujos, coeficientes o hidrometeoros diagnósticos.
- **3D suelo:** variables de las cuatro capas de suelo.
- **2D superficie/estado:** estado de superficie o de la interfaz suelo-atmósfera.
- **2D superficie diagnóstica:** flujos, albedo, emisividad, radiación, índices y diagnósticos de superficie.
- **2D acumulada:** acumulaciones desde el inicio de la simulación o desde el último reinicio.
- **2D estática:** geografía, máscaras, índices de uso de suelo, factores de mapa, Coriolis y propiedades de la grilla que no cambian entre estados.
- **2D masa/columna:** masa de aire por columna y sus componentes base/perturbación.
- **Coordenada/constante:** coordenada vertical, pesos, constantes de la base de referencia, índices temporales y métricas de la grilla.
- **Forzamiento SCM:** campos de forzamiento ideal del modelo de columna única; no se usan en esta configuración de datos reales.
- **Semilla estocástica:** semillas de perturbaciones estocásticas para reinicio.

### 2.3 Límites

- No se evaluó la calidad física de los campos ni se calcularon estadísticas de valores.
- La clasificación se basa en metadatos y en la semántica WRF; no se inspeccionó cada variable en cada episodio.
- La constancia temporal se comprobó en E08 para un subconjunto de campos 2D; no se repitió en los 15 episodios.
- La columna vertical de ejemplo es la de Asunción. Las alturas cambian con el terreno y la presión de superficie en el resto del dominio.
- No se estudiaron los experimentos E13 no canónicos ni se compararon sus variables con las de los 15 episodios.

---

## 3. Coordenadas y niveles verticales

### 3.1 Configuración vertical

| Elemento | Valor | Evidencia |
|---|---|---|
| Niveles de masa | 44 | `bottom_top=44` **[V]** |
| Niveles escalonados (w) | 45 | `bottom_top_stag=45` **[V]** |
| `e_vert` | 45 | `namelist.input` **[V]** |
| Coordenada | híbrida sigma-presión | `hybrid_opt=2` **[V]** |
| Techo | `p_top = 5.000 Pa` | `namelist.input`, `P_TOP` **[V]** |
| Estiramiento vertical | `dzstretch_s=1,1` | `namelist.input` **[V]** |
| Primera capa | `dzbot=50 m` | atributo global `DZBOT` **[V]** |
| Opción de niveles automáticos | `auto_levels_opt=2` | atributo global **[V]** |
| `ZETATOP` | 0,0 | variable escalar **[V]** |

La coordenada vertical se almacena en:

- `ZNU(Time, bottom_top)`: valores de eta en los niveles de masa (44).
- `ZNW(Time, bottom_top_stag)`: valores de eta en los niveles completos o w (45).
- `DN`, `DNW`, `RDN`, `RDNW`, `FNM`, `FNP`: espesores, inversos y pesos de la coordenada híbrida.
- `C1H`, `C2H`, `C1F`, `C2F`, `C3H`, `C4H`, `C3F`, `C4F`: coeficientes de la coordenada híbrida.

En E08, `ZNU` va de `0,99691` en el nivel 1 a `0,004424` en el nivel 44; `ZNW` va de `1,0` a `0,0`. Estos valores son idénticos en los 24 estados del archivo: la coordenada eta no cambia en el tiempo; lo que cambia es la altura física de cada nivel por la presión de superficie **[V]**.

### 3.2 Alturas y presiones de referencia en Asunción

La siguiente tabla se calculó con `z = (PH + PHB)/g` y `p = (P + PB)/100` en la celda `(77, 119)` en indexación 0-based, para el primer estado de E08 (`2019-12-28 00:00 UTC`). La altura es AGL, restando `HGT = 101,47 m`. No es una tabla universal: es una columna de referencia para interpretar la vertical del modelo.

| Nivel | ZNU (η) | Altura AGL (m) | Presión (hPa) |
|---:|---:|---:|---:|
| 1 | 0.99691 | 26.6 | 995.9 |
| 2 | 0.99043 | 82.5 | 989.7 |
| 3 | 0.98336 | 144.1 | 982.9 |
| 4 | 0.97563 | 212.0 | 975.5 |
| 5 | 0.96720 | 286.7 | 967.4 |
| 6 | 0.95800 | 368.7 | 958.6 |
| 7 | 0.94798 | 458.7 | 949.1 |
| 8 | 0.93708 | 557.3 | 938.6 |
| 9 | 0.92522 | 665.4 | 927.3 |
| 10 | 0.91234 | 784.0 | 915.0 |
| 11 | 0.89837 | 913.8 | 901.7 |
| 12 | 0.88323 | 1056.0 | 887.2 |
| 13 | 0.86686 | 1211.6 | 871.6 |
| 14 | 0.84918 | 1381.8 | 854.7 |
| 15 | 0.83013 | 1568.0 | 836.6 |
| 16 | 0.80964 | 1771.5 | 817.1 |
| 17 | 0.78765 | 1993.8 | 796.1 |
| 18 | 0.76411 | 2236.5 | 773.7 |
| 19 | 0.73898 | 2501.6 | 749.8 |
| 20 | 0.71223 | 2790.9 | 724.4 |
| 21 | 0.68385 | 3106.8 | 697.5 |
| 22 | 0.65385 | 3451.8 | 669.1 |
| 23 | 0.62226 | 3828.2 | 639.2 |
| 24 | 0.58914 | 4238.1 | 607.9 |
| 25 | 0.55460 | 4683.8 | 575.3 |
| 26 | 0.51874 | 5168.3 | 541.5 |
| 27 | 0.48175 | 5694.5 | 506.6 |
| 28 | 0.44382 | 6265.4 | 470.8 |
| 29 | 0.40521 | 6884.5 | 434.4 |
| 30 | 0.36620 | 7556.2 | 397.5 |
| 31 | 0.32713 | 8283.0 | 360.5 |
| 32 | 0.28835 | 9066.5 | 323.8 |
| 33 | 0.25027 | 9908.2 | 287.7 |
| 34 | 0.21328 | 10808.8 | 252.6 |
| 35 | 0.17779 | 11768.9 | 218.9 |
| 36 | 0.14515 | 12757.5 | 187.9 |
| 37 | 0.11668 | 13729.4 | 160.8 |
| 38 | 0.09231 | 14673.3 | 137.7 |
| 39 | 0.07145 | 15595.4 | 117.9 |
| 40 | 0.05360 | 16502.4 | 100.9 |
| 41 | 0.03831 | 17400.5 | 86.4 |
| 42 | 0.02522 | 18296.3 | 74.0 |
| 43 | 0.01402 | 19198.1 | 63.3 |
| 44 | 0.00442 | 20113.5 | 54.2 |

**Lectura [V]:** la primera capa de masa está a 26,6 m AGL y la capa 44 a 20.113,5 m AGL. La presión pasa de 995,9 hPa en superficie a 54,2 hPa en el tope. El espaciamiento vertical crece de ~53 m en la primera capa a ~1.000 m en los niveles altos, consistente con `dzstretch_s=1,1`.

### 3.3 Niveles de suelo

| Capa | `ZS` (m) | `DZS` (m) |
|---:|---:|---:|
| 1 | 0,05 | 0,10 |
| 2 | 0,25 | 0,30 |
| 3 | 0,70 | 0,60 |
| 4 | 1,50 | 1,00 |

**Lectura [V]:** son cuatro capas de suelo con centros en 5, 25, 70 y 150 cm. La profundidad total representada es de 2,0 m. Las variables `TSLB`, `SMOIS`, `SH2O` y `SMCREL` usan esta dimensión.

### 3.4 Variación temporal de la vertical

En la columna de Asunción, entre el primer y el último estado de E08:

- el nivel de masa 1 pasó de 26,6 a 27,0 m AGL;
- el tope pasó de 20.113,5 a 20.110,3 m AGL;
- la presión del nivel 1 pasó de 995,9 a 993,4 hPa;
- la presión del tope se mantuvo en 54,2 hPa.

La variación es pequeña y consistente con un modelo de coordenada híbrida: los niveles son superficies de eta y su altura geopotencial depende de la presión de superficie. Para comparaciones entre episodios o entre puntos del dominio, conviene calcular la altura geopotencial de cada columna y no asumir una grilla z común **[V]**.

---

## 4. Inventario de variables

### 4.0 Dimensiones

| Dimensión NetCDF | Tamaño | Uso |
|---|---:|---|
| `Time` | ilimitada (24 o 1) | estados temporales |
| `DateStrLen` | 19 | longitud de `Times` |
| `west_east` | 219 | celdas de masa en x |
| `south_north` | 199 | celdas de masa en y |
| `bottom_top` | 44 | niveles de masa |
| `bottom_top_stag` | 45 | niveles w |
| `soil_layers_stag` | 4 | capas de suelo |
| `west_east_stag` | 220 | celdas escalonadas en x |
| `south_north_stag` | 200 | celdas escalonadas en y |
| `seed_dim_stag` | 8 | semillas estocásticas |

En las tablas siguientes, la columna «Dim.» usa la leyenda: `t` = `Time`, `d` = `DateStrLen`, `z` = `bottom_top`, `z*` = `bottom_top_stag`, `y` = `south_north`, `x` = `west_east`, `y*` = `south_north_stag`, `x*` = `west_east_stag`, `s` = `soil_layers_stag`, `seed` = `seed_dim_stag`. Se omite `Time` solo cuando la variable no lo tiene.

### 4.1 Uniformidad estructural

Las 15 cabeceras tienen **218 variables** cada una. La comparación automática dio:

- mismo conjunto y orden de variables;
- mismas dimensiones y tipos;
- mismas unidades, descripciones, `stagger`, `FieldType`, `MemoryOrder` y `coordinates`;
- mismos atributos globales de física y dinámica;
- diferencias solo en `START_DATE`, `SIMULATION_START_DATE`, `JULDAY` y `JULYR`.

**Conclusión [V]:** no hay diferencias estructurales en el contenido informacional entre los 15 episodios canónicos. La estructura de E12 reconstruido es la misma; la de los experimentos E13 no canónicos no se compara aquí.

### 4.2 Inventario completo por categoría

#### 4.2.1 Resumen por categoría

| Categoría | Variables |
|---|---:|
| 3D atmósfera pronóstica | 16 |
| 3D diagnóstica | 28 |
| 3D suelo | 4 |
| 2D superficie/estado | 9 |
| 2D superficie diagnóstica | 44 |
| 2D acumulada | 12 |
| 2D estática | 44 |
| 2D masa/columna | 4 |
| Coordenada/constante | 45 |
| Forzamiento SCM | 6 |
| Semilla estocástica | 6 |
| **Total** | **218** |

##### 3D atmósfera pronóstica (16)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `U` | z,y,x* | m s-1 | x-wind component |
| `V` | z,y*,x | m s-1 | y-wind component |
| `W` | z*,y,x | m s-1 | z-wind component |
| `PH` | z*,y,x | m2 s-2 | perturbation geopotential |
| `PHB` | z*,y,x | m2 s-2 | base-state geopotential |
| `T` | z,y,x | K | perturbation potential temperature theta-t0 |
| `THM` | z,y,x | K | either 1) pert moist pot temp=(1+Rv/Rd Qv)*(theta)-T0, or 2) pert dry pot temp=t |
| `TKE` | z,y,x | m2 s-2 | TURBULENCE KINETIC ENERGY |
| `P` | z,y,x | Pa | perturbation pressure |
| `PB` | z,y,x | Pa | BASE STATE PRESSURE |
| `QVAPOR` | z,y,x | kg kg-1 | Water vapor mixing ratio |
| `QCLOUD` | z,y,x | kg kg-1 | Cloud water mixing ratio |
| `QRAIN` | z,y,x | kg kg-1 | Rain water mixing ratio |
| `QICE` | z,y,x | kg kg-1 | Ice mixing ratio |
| `QSNOW` | z,y,x | kg kg-1 | Snow mixing ratio |
| `QGRAUP` | z,y,x | kg kg-1 | Graupel mixing ratio |

##### 3D diagnóstica (28)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `ALT` | z,y,x | m3 kg-1 | inverse density |
| `P_HYD` | z,y,x | Pa | hydrostatic pressure |
| `RE_CLOUD` | z,y,x | m | Effective radius cloud water |
| `RE_ICE` | z,y,x | m | Effective radius cloud ice |
| `QNICE` | z,y,x |   kg-1 | Ice Number concentration |
| `QNRAIN` | z,y,x |   kg(-1) | Rain Number concentration |
| `EXCH_H` | z*,y,x | m2 s-1 | SCALAR EXCHANGE COEFFICIENTS |
| `EXCH_M` | z*,y,x | m2 s-1 | EXCHANGE COEFFICIENTS |
| `DTAUX3D` | z,y,x | m s-1 | LOCAL U GWDO STRESS |
| `DTAUY3D` | z,y,x | m s-1 | LOCAL V GWDO STRESS |
| `TKE_PBL` | z*,y,x | m2 s-2 | TKE from PBL |
| `EL_PBL` | z*,y,x | m | Length scale from PBL |
| `AOD_400` | z,y,x | ? | Aerosol optical depth from CHIMERE 400 nm |
| `SSA_400` | z,y,x | ? | Aerosol single-scattering albedo from CHIMERE 400 nm |
| `G_400` | z,y,x | ? | Aerosol assymetry parameter from CHIMERE 400 nm |
| `RAINRATE` | z,y,x | s-1 | TOTAL RAIN PRODUCTION RATE |
| `EVAPRATE` | z,y,x | s-1 | RAIN EVAPORATION RATE |
| `H_DIABATIC` | z,y,x | K s-1 | MICROPHYSICS LATENT HEATING |
| `QV_DIABATIC` | z,y,x | g g-1 s-1 | MICROPHYSICS QV TENDENCY |
| `QC_DIABATIC` | z,y,x | g g-1 s-1 | MICROPHYSICS QC TENDENCY |
| `QC_CU` | z,y,x | kg kg-1 | CLOUD WATER MIXING RATIO FROM A CU SCHEME |
| `QI_CU` | z,y,x | kg kg-1 | CLOUD ICE MIXUNG RATIO FROM A CU SCHEME |
| `RTHFTEN` | z,y,x | K s-1 | TOTAL ADVECTIVE POTENTIAL TEMPERATURE TENDENCY |
| `RQVFTEN` | z,y,x | kg kg-1 s-1 | TOTAL ADVECTIVE MOISTURE TENDENCY |
| `RTHRATLW` | z,y,x | K s-1 | UNCOUPLED THETA TENDENCY DUE TO LONG WAVE RADIATION |
| `RTHRATSW` | z,y,x | K s-1 | UNCOUPLED THETA TENDENCY DUE TO SHORT WAVE RADIATION |
| `CLDFRA` | z,y,x | — | CLOUD FRACTION |
| `XKHV` | z,y,x | m2 s-1 | VERTICAL EDDY DIFFUSIVITY OF HEAT |

##### 3D suelo (4)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `TSLB` | s,y,x | K | SOIL TEMPERATURE |
| `SMOIS` | s,y,x | m3 m-3 | SOIL MOISTURE |
| `SH2O` | s,y,x | m3 m-3 | SOIL LIQUID WATER |
| `SMCREL` | s,y,x | — | RELATIVE SOIL MOISTURE |

##### 2D superficie/estado (9)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `SEAICE` | y,x | — | SEA ICE FLAG |
| `XICEM` | y,x | — | SEA ICE FLAG (PREVIOUS STEP) |
| `SNOW` | y,x | kg m-2 | SNOW WATER EQUIVALENT |
| `SNOWH` | y,x | m | PHYSICAL SNOW DEPTH |
| `CANWAT` | y,x | kg m-2 | CANOPY WATER |
| `SSTSK` | y,x | K | SKIN SEA SURFACE TEMPERATURE |
| `TSK` | y,x | K | SURFACE SKIN TEMPERATURE |
| `SST` | y,x | K | SEA SURFACE TEMPERATURE |
| `SST_INPUT` | y,x | K | SEA SURFACE TEMPERATURE FROM WRFLOWINPUT FILE |

##### 2D superficie diagnóstica (44)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `Q2` | y,x | kg kg-1 | QV at 2 M |
| `T2` | y,x | K | TEMP at 2 M |
| `TH2` | y,x | K | POT TEMP at 2 M |
| `PSFC` | y,x | Pa | SFC PRESSURE |
| `U10` | y,x | m s-1 | U at 10 M |
| `V10` | y,x | m s-1 | V at 10 M |
| `GRDFLX` | y,x | W m-2 | GROUND HEAT FLUX |
| `COSZEN` | y,x | dimensionless | COS of SOLAR ZENITH ANGLE |
| `LAI` | y,x | m-2/m-2 | LEAF AREA INDEX |
| `U10E` | y,x | m s-1 | Special U at 10 M from MYJSFC |
| `V10E` | y,x | m s-1 | Special V at 10 M from MYJSFC |
| `DUSFCG` | y,x | Pa m s-1 | COLUMN-INTEGRATED U GWDO STRESS |
| `DVSFCG` | y,x | Pa m s-1 | COLUMN-INTEGRATED V GWDO STRESS |
| `SWDOWN` | y,x | W m-2 | DOWNWARD SHORT WAVE FLUX AT GROUND SURFACE |
| `GLW` | y,x | W m-2 | DOWNWARD LONG WAVE FLUX AT GROUND SURFACE |
| `SWNORM` | y,x | W m-2 | NORMAL SHORT WAVE FLUX AT GROUND SURFACE (SLOPE-DEPENDENT) |
| `SWUPT` | y,x | W m-2 | INSTANTANEOUS UPWELLING SHORTWAVE FLUX AT TOP |
| `SWUPTC` | y,x | W m-2 | INSTANTANEOUS UPWELLING CLEAR SKY SHORTWAVE FLUX AT TOP |
| `SWDNT` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING SHORTWAVE FLUX AT TOP |
| `SWDNTC` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING CLEAR SKY SHORTWAVE FLUX AT TOP |
| `SWUPB` | y,x | W m-2 | INSTANTANEOUS UPWELLING SHORTWAVE FLUX AT BOTTOM |
| `SWUPBC` | y,x | W m-2 | INSTANTANEOUS UPWELLING CLEAR SKY SHORTWAVE FLUX AT BOTTOM |
| `SWDNB` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING SHORTWAVE FLUX AT BOTTOM |
| `SWDNBC` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING CLEAR SKY SHORTWAVE FLUX AT BOTTOM |
| `LWUPT` | y,x | W m-2 | INSTANTANEOUS UPWELLING LONGWAVE FLUX AT TOP |
| `LWUPTC` | y,x | W m-2 | INSTANTANEOUS UPWELLING CLEAR SKY LONGWAVE FLUX AT TOP |
| `LWDNT` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING LONGWAVE FLUX AT TOP |
| `LWDNTC` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING CLEAR SKY LONGWAVE FLUX AT TOP |
| `LWUPB` | y,x | W m-2 | INSTANTANEOUS UPWELLING LONGWAVE FLUX AT BOTTOM |
| `LWUPBC` | y,x | W m-2 | INSTANTANEOUS UPWELLING CLEAR SKY LONGWAVE FLUX AT BOTTOM |
| `LWDNB` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING LONGWAVE FLUX AT BOTTOM |
| `LWDNBC` | y,x | W m-2 | INSTANTANEOUS DOWNWELLING CLEAR SKY LONGWAVE FLUX AT BOTTOM |
| `OLR` | y,x | W m-2 | TOA OUTGOING LONG WAVE |
| `ALBEDO` | y,x | - | ALBEDO |
| `ALBBCK` | y,x | — | BACKGROUND ALBEDO |
| `EMISS` | y,x | — | SURFACE EMISSIVITY |
| `NOAHRES` | y,x | W m{-2} | RESIDUAL OF THE NOAH SURFACE ENERGY BUDGET |
| `UST` | y,x | m s-1 | U* IN SIMILARITY THEORY |
| `PBLH` | y,x | m | PBL HEIGHT |
| `HFX` | y,x | W m-2 | UPWARD HEAT FLUX AT THE SURFACE |
| `QFX` | y,x | kg m-2 s-1 | UPWARD MOISTURE FLUX AT THE SURFACE |
| `LH` | y,x | W m-2 | LATENT HEAT FLUX AT THE SURFACE |
| `SNOWC` | y,x | — | FLAG INDICATING SNOW COVERAGE (1 FOR SNOW COVER) |
| `SR` | y,x | - | fraction of frozen precipitation |

##### 2D acumulada (12)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `SFROFF` | y,x | mm | SURFACE RUNOFF |
| `UDROFF` | y,x | mm | UNDERGROUND RUNOFF |
| `ACGRDFLX` | y,x | J m-2 | ACCUMULATED GROUND HEAT FLUX |
| `ACSNOM` | y,x | kg m-2 | ACCUMULATED MELTED SNOW |
| `RAINC` | y,x | mm | ACCUMULATED TOTAL CUMULUS PRECIPITATION |
| `RAINSH` | y,x | mm | ACCUMULATED SHALLOW CUMULUS PRECIPITATION |
| `RAINNC` | y,x | mm | ACCUMULATED TOTAL GRID SCALE PRECIPITATION |
| `SNOWNC` | y,x | mm | ACCUMULATED TOTAL GRID SCALE SNOW AND ICE |
| `GRAUPELNC` | y,x | mm | ACCUMULATED TOTAL GRID SCALE GRAUPEL |
| `HAILNC` | y,x | mm | ACCUMULATED TOTAL GRID SCALE HAIL |
| `ACHFX` | y,x | J m-2 | ACCUMULATED UPWARD HEAT FLUX AT THE SURFACE |
| `ACLHF` | y,x | J m-2 | ACCUMULATED UPWARD LATENT HEAT FLUX AT THE SURFACE |

##### 2D estática (44)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `XLAT` | y,x | degree_north | LATITUDE, SOUTH IS NEGATIVE |
| `XLONG` | y,x | degree_east | LONGITUDE, WEST IS NEGATIVE |
| `LU_INDEX` | y,x | — | LAND USE CATEGORY |
| `VAR_SSO` | y,x | m2 | variance of subgrid-scale orography |
| `SHDMAX` | y,x | — | ANNUAL MAX VEG FRACTION |
| `SHDMIN` | y,x | — | ANNUAL MIN VEG FRACTION |
| `SNOALB` | y,x | — | ANNUAL MAX SNOW ALBEDO IN FRACTION |
| `IVGTYP` | y,x | — | DOMINANT VEGETATION CATEGORY |
| `ISLTYP` | y,x | — | DOMINANT SOIL CATEGORY |
| `VEGFRA` | y,x | — | VEGETATION FRACTION |
| `VAR` | y,x | — | OROGRAPHIC VARIANCE |
| `CON` | y,x | — | OROGRAPHIC CONVEXITY |
| `OA1` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OA2` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OA3` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OA4` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OL1` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OL2` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OL3` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `OL4` | y,x | — | OROGRAPHIC DIRECTION ASYMMETRY FUNCTION |
| `MAPFAC_M` | y,x | — | Map scale factor on mass grid |
| `MAPFAC_U` | y,x* | — | Map scale factor on u-grid |
| `MAPFAC_V` | y*,x | — | Map scale factor on v-grid |
| `MAPFAC_MX` | y,x | — | Map scale factor on mass grid, x direction |
| `MAPFAC_MY` | y,x | — | Map scale factor on mass grid, y direction |
| `MAPFAC_UX` | y,x* | — | Map scale factor on u-grid, x direction |
| `MAPFAC_UY` | y,x* | — | Map scale factor on u-grid, y direction |
| `MAPFAC_VX` | y*,x | — | Map scale factor on v-grid, x direction |
| `MF_VX_INV` | y*,x | — | Inverse map scale factor on v-grid, x direction |
| `MAPFAC_VY` | y*,x | — | Map scale factor on v-grid, y direction |
| `F` | y,x | s-1 | Coriolis sine latitude term |
| `E` | y,x | s-1 | Coriolis cosine latitude term |
| `SINALPHA` | y,x | — | Local sine of map rotation |
| `COSALPHA` | y,x | — | Local cosine of map rotation |
| `HGT` | y,x | m | Terrain Height |
| `XLAT_U` | y,x* | degree_north | LATITUDE, SOUTH IS NEGATIVE |
| `XLONG_U` | y,x* | degree_east | LONGITUDE, WEST IS NEGATIVE |
| `XLAT_V` | y*,x | degree_north | LATITUDE, SOUTH IS NEGATIVE |
| `XLONG_V` | y*,x | degree_east | LONGITUDE, WEST IS NEGATIVE |
| `CLAT` | y,x | degree_north | COMPUTATIONAL GRID LATITUDE, SOUTH IS NEGATIVE |
| `TMN` | y,x | K | SOIL TEMPERATURE AT LOWER BOUNDARY |
| `XLAND` | y,x | — | LAND MASK (1 FOR LAND, 2 FOR WATER) |
| `LANDMASK` | y,x | — | LAND MASK (1 FOR LAND, 0 FOR WATER) |
| `LAKEMASK` | y,x | — | LAKE MASK (1 FOR LAKE, 0 FOR NON-LAKE) |

##### 2D masa/columna (4)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `MU` | y,x | Pa | perturbation dry air mass in column |
| `MUB` | y,x | Pa | base state dry air mass in column |
| `PCB` | y,x | Pa | base state dry air mass in column |
| `PC` | y,x | Pa | perturbation dry air mass in column |

##### Coordenada/constante (45)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `Times` | d | — | — |
| `ZNU` | z | — | eta values on half (mass) levels |
| `ZNW` | z* | — | eta values on full (w) levels |
| `ZS` | s | m | DEPTHS OF CENTERS OF SOIL LAYERS |
| `DZS` | s | m | THICKNESSES OF SOIL LAYERS |
| `NEST_POS` | y,x | - | - |
| `FNM` | z | — | upper weight for vertical stretching |
| `FNP` | z | — | lower weight for vertical stretching |
| `RDNW` | z | — | inverse d(eta) values between full (w) levels |
| `RDN` | z | — | inverse d(eta) values between half (mass) levels |
| `DNW` | z | — | d(eta) values between full (w) levels |
| `DN` | z | — | d(eta) values between half (mass) levels |
| `CFN` | t | — | extrapolation constant |
| `CFN1` | t | — | extrapolation constant |
| `THIS_IS_AN_IDEAL_RUN` | t | - | T/F flag: this is an ARW ideal simulation |
| `RDX` | t | m-1 | INVERSE X GRID LENGTH |
| `RDY` | t | m-1 | INVERSE Y GRID LENGTH |
| `AREA2D` | y,x | m2 | Horizontal grid cell area, using dx, dy, and map factors |
| `DX2D` | y,x | m | Horizontal grid distance: sqrt(area2d) |
| `RESM` | t | — | TIME WEIGHT CONSTANT FOR SMALL STEPS |
| `ZETATOP` | t | — | ZETA AT MODEL TOP |
| `CF1` | t | — | 2nd order extrapolation constant |
| `CF2` | t | — | 2nd order extrapolation constant |
| `CF3` | t | — | 2nd order extrapolation constant |
| `ITIMESTEP` | t | — | — |
| `XTIME` | t | minutes since 2019-12-28 00:00:00 | minutes since 2019-12-28 00:00:00 |
| `P_TOP` | t | Pa | PRESSURE TOP OF THE MODEL |
| `GOT_VAR_SSO` | t | — | whether VAR_SSO was included in WPS output (beginning V3.4) |
| `T00` | t | K | BASE STATE TEMPERATURE |
| `P00` | t | Pa | BASE STATE PRESSURE |
| `TLP` | t | — | BASE STATE LAPSE RATE |
| `TISO` | t | K | TEMP AT WHICH THE BASE T TURNS CONST |
| `TLP_STRAT` | t | K | BASE STATE LAPSE RATE (DT/D(LN(P)) IN STRATOSPHERE |
| `P_STRAT` | t | Pa | BASE STATE PRESSURE AT BOTTOM OF STRATOSPHERE |
| `MAX_MSFTX` | t | — | Max map factor in domain |
| `MAX_MSFTY` | t | — | Max map factor in domain |
| `SAVE_TOPO_FROM_REAL` | t | flag | 1=original topo from real/0=topo modified by WRF |
| `C1H` | z | Dimensionless | half levels, c1h = d bf / d eta, using znw |
| `C2H` | z | Pa | half levels, c2h = (1-c1h)*(p0-pt) |
| `C1F` | z* | Dimensionless | full levels, c1f = d bf / d eta, using znu |
| `C2F` | z* | Pa | full levels, c2f = (1-c1f)*(p0-pt) |
| `C3H` | z | Dimensionless | half levels, c3h = bh |
| `C4H` | z | Pa | half levels, c4h = (eta-bh)*(p0-pt), using znu |
| `C3F` | z* | Dimensionless | full levels, c3f = bf |
| `C4F` | z* | Pa | full levels, c4f = (eta-bf)*(p0-pt), using znw |

##### Forzamiento SCM (6)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `HFX_FORCE` | t | W m-2 | SCM ideal surface sensible heat flux |
| `LH_FORCE` | t | W m-2 | SCM ideal surface latent heat flux |
| `TSK_FORCE` | t | W m-2 | SCM ideal surface skin temperature |
| `HFX_FORCE_TEND` | t | W m-2 s-1 | SCM ideal surface sensible heat flux tendency |
| `LH_FORCE_TEND` | t | W m-2 s-1 | SCM ideal surface latent heat flux tendency |
| `TSK_FORCE_TEND` | t | W m-2 s-1 | SCM ideal surface skin temperature tendency |

##### Semilla estocástica (6)

| Variable | Dim. | Unidades | Descripción (metadatos WRF) |
|---|---|---|---|
| `ISEEDARR_SPPT` | seed | — | Array to hold seed for restart, SPPT |
| `ISEEDARR_SKEBS` | seed | — | Array to hold seed for restart, SKEBS |
| `ISEEDARR_RAND_PERTURB` | seed | — | Array to hold seed for restart, RAND_PERT |
| `ISEEDARRAY_SPP_CONV` | seed | — | Array to hold seed for restart, RAND_PERT2 |
| `ISEEDARRAY_SPP_PBL` | seed | — | Array to hold seed for restart, RAND_PERT3 |
| `ISEEDARRAY_SPP_LSM` | seed | — | Array to hold seed for restart, RAND_PERT4 |

### 4.3 Lectura funcional de las categorías

- **Superficiales (2D):** 9 de superficie/estado + 44 diagnósticas + 12 acumuladas + 44 estáticas + 4 de masa/columna = **113 variables 2D**. Incluyen temperatura y humedad a 2 m, viento a 10 m, presión de superficie, piel, flujos, radiación, albedo, emisividad, nieve, SST, máscaras y propiedades de la superficie.
- **Tridimensionales (3D):** 16 pronósticas + 28 diagnósticas + 4 de suelo = **48 variables 3D**. Incluyen viento, geopotencial, temperatura potencial, presión, masa, humedad, hidrometeoros, TKE, nubes, tendencias, coeficientes de intercambio, aerosol y variables de suelo.
- **Estáticas:** 44 variables 2D etiquetadas como estáticas, más varias coordenadas/constantes. HGT, XLAT, XLONG, LU_INDEX, IVGTYP, ISLTYP, MAPFAC_*, F, E, SINALPHA, COSALPHA, LANDMASK y LAKEMASK se mantuvieron constantes en E08. VEGFRA, SHDMAX, SHDMIN, SNOALB y TMN también resultaron constantes en esa muestra. LAI, ALBEDO, ALBBCK y EMISS **sí variaron** y por eso se clasificaron como diagnósticas de superficie.
- **Acumuladas:** 12 campos. `RAINC`, `RAINSH`, `RAINNC`, `SNOWNC`, `GRAUPELNC`, `HAILNC` son precipitación acumulada; `ACGRDFLX`, `ACSNOM`, `ACHFX`, `ACLHF` son flujos o nieve acumulados; `SFROFF` y `UDROFF` son escorrentía acumulada. Son acumulaciones desde el inicio de la simulación (o desde el reinicio), no tasas instantáneas.
- **Diagnósticas:** 44 de superficie + 28 de atmósfera = **72 variables**. Incluyen flujos radiativos, `PBLH`, `UST`, `HFX`, `QFX`, `LH`, `OLR`, `CLDFRA`, `EXCH_H/M`, `TKE_PBL`, `EL_PBL`, tendencias (`RTHFTEN`, `RQVFTEN`, `RTHRATLW`, `RTHRATSW`), tendencias de microfísica, tasas de lluvia/evaporación, estrés orográfico y aerosol.
- **Coordenadas/constantes:** 45 variables. No son campos físicos de pronóstico; incluyen `ZNU`, `ZNW`, `ZS`, `DZS`, `DN`, `DNW`, coeficientes híbridos, `P_TOP`, `T00`, `P00`, `TLP`, factores de mapa, áreas y constantes de extrapolación.
- **Forzamiento SCM:** `HFX_FORCE`, `LH_FORCE`, `TSK_FORCE` y sus tendencias. Pertenecen a la infraestructura de columna única; en esta configuración de datos reales no son el forzamiento meteorológico.
- **Semillas estocásticas:** seis arreglos `ISEEDARR_*` / `ISEEDARRAY_*` de dimensión `seed_dim_stag=8`, usados para reinicio de perturbaciones estocásticas. No son variables físicas.

### 4.4 Variables clave y advertencias de uso

- **Superficie 2 m / 10 m:** `T2`, `Q2`, `TH2`, `PSFC`, `U10` y `V10` son diagnósticos de salida, no variables de estado; se calculan a partir del nivel más bajo del modelo y de la superficie. `TSK` es la temperatura de piel y `SST` la temperatura superficial del mar.
- **Viento:** `U`, `V`, `W`. `U` está en la grilla escalonada en x (`x*`), `V` en y (`y*`) y `W` en z (`z*`). Para comparar con estaciones o con otras salidas hay que interpolar a la grilla de masa.
- **Geopotencial:** `PH` (perturbación) + `PHB` (base). La altura se obtiene como `(PH + PHB)/g`. `PH` y `PHB` están en niveles `z*`.
- **Temperatura:** `T` es temperatura potencial de perturbación (`theta - T0`); `THM` es temperatura potencial húmeda de perturbación. Para temperatura absoluta hay que sumar la base correspondiente y, si se requiere, convertir a temperatura real.
- **Presión:** `P` (perturbación) + `PB` (base); `P_HYD` es la presión hidrostática. La presión total es `P + PB`.
- **Masa:** `MU` + `MUB` en 2D; `PC` + `PCB` en 2D. `MU`/`MUB` son masa de aire seco por columna; `P`/`PB` son presión.
- **Humedad e hidrometeoros:** `QVAPOR`, `QCLOUD`, `QRAIN`, `QICE`, `QSNOW`, `QGRAUP`; `QNICE` y `QNRAIN` son concentraciones numéricas. Las unidades de `QNICE`/`QNRAIN` en los metadatos son `kg-1` y `kg(-1)`, no `kg kg-1`.
- **Aerosol:** `AOD_400`, `SSA_400`, `G_400` son profundidad óptica, albedo de dispersión simple y parámetro de asimetría a 400 nm, declarados como provenientes de CHIMERE. Son 3D y diagnósticos/entrada de acoplamiento; sus unidades aparecen como `?` en los metadatos, por lo que no deben asumirse sin consultar la fuente.
- **Acumulados:** para obtener una tasa entre dos salidas, hay que diferenciar `RAINC`, `RAINNC`, etc. No deben promediarse como si fueran instantáneos. En E12, la reconstrucción de días puede afectar la interpretación de acumulados si se mezclan archivos de distinta procedencia.
- **Radiación:** los sufijos `T` y `B` indican tope y fondo; `C` indica cielo claro. Por ejemplo, `SWUPTC` es flujo ascendente de onda corta en el tope, cielo claro. No es una acumulación.
- **Estáticos repetidos:** WRF escribe muchos campos estáticos en cada `Time`; no deben tratarse como variables que cambian. HGT, máscaras, factores de mapa y coordenadas son ejemplos.
- **Campos de superficie actualizados:** LAI, ALBEDO, ALBBCK y EMISS variaron en E08. No deben clasificarse como estáticos sin verificar el episodio.

---

## 5. Diferencias estructurales entre episodios

1. **No hay diferencias en el conjunto de variables ni en sus metadatos** entre E01–E15 **[V]**. Todos tienen 218 variables y las mismas dimensiones y atributos.
2. **No hay diferencias en la vertical:** todos usan 44 niveles de masa, 45 niveles w, `p_top=5.000 Pa`, `hybrid_opt=2` y la misma configuración de estiramiento **[V]** (verificado en las cabeceras y en el `namelist` común).
3. **No hay diferencias en las capas de suelo:** 4 capas con los mismos espesores **[V]**.
4. **La única diferencia estructural es la longitud de `Time`:** 24 estados por archivo diario y 1 en el cierre, con episodios de 169 a 793 estados según su duración **[V]**.
5. **E12:** la reconstrucción de los días 28–31 no cambió la estructura del archivo; el conjunto de variables y la vertical son los mismos. La diferencia es de procedencia y de historia de ejecución, no de esquema de salida **[V]**.
6. **Experimentos E13 no canónicos:** no forman parte de esta comparación. UNIDAD_01 documentó que usan configuraciones distintas (obs-nudging y AOD) y no deben tratarse como réplicas de E13 **[D]**.

---

## 6. Lo comprobado, lo inferido y lo pendiente

### 6.1 Comprobado directamente

- 44 niveles de masa y 45 escalonados; `p_top=5.000 Pa`; `hybrid_opt=2`.
- Alturas y presiones de la columna de Asunción: 26,6 m AGL y 995,9 hPa en el nivel 1; 20.113,5 m AGL y 54,2 hPa en el nivel 44.
- Cuatro capas de suelo con centros en 5, 25, 70 y 150 cm.
- 218 variables idénticas en nombre, dimensiones, tipos, unidades y descripciones en los 15 episodios.
- 16 variables 3D pronósticas, 28 3D diagnósticas, 4 3D de suelo, 9 2D de superficie/estado, 44 2D de superficie diagnósticas, 12 acumuladas, 44 estáticas, 4 de masa/columna, 45 coordenadas/constantes, 6 de forzamiento SCM y 6 semillas.
- LAI, ALBEDO, ALBBCK y EMISS varían en E08; HGT, máscaras, factores de mapa y coordenadas no varían.

### 6.2 Inferido

- La constancia de la estructura vertical en los 15 episodios, a partir de `namelist` y atributos globales idénticos y de la verificación en E08.
- La constancia temporal de los campos etiquetados como estáticos en episodios distintos de E08. No se repitió la comprobación en los 15.
- La interpretación física de algunas variables se apoya en la documentación WRF y en la semántica de los nombres; los metadatos no siempre incluyen unidades explícitas (p. ej. aerosol `?`).

### 6.3 Pendiente

- Verificar la constancia temporal de los campos 2D estáticos en cada episodio si se va a construir una máscara o un catálogo de variables invariantes.
- Documentar las unidades reales de `AOD_400`, `SSA_400` y `G_400` a partir de la fuente CHIMERE, porque los metadatos WRF no las resuelven.
- Revisar la interpretación de acumulados en E12 si se usan los días reconstruidos.
- Si se comparan episodios, decidir si se usará `T`/`THM` o una temperatura absoluta derivada, y si se usará `P+PB` o `P_HYD`.

---

## 7. Anexo: comandos de reproducción

```bash
# Cabecera completa de un wrfout (sin datos)
ncdump -h /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS

# Variables, dimensiones, unidades y descripción
ncdump -h /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | \
  sed -n '/^variables:/,/^\/\/ global attributes:/p'

# Coordenada vertical y niveles de suelo
ncdump -v ZNU,ZNW,ZS,DZS /ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS | sed -n '/^data:/,$p'

# Columna vertical de Asunción (netCDF4, solo una columna)
python3 - <<'PY'
from netCDF4 import Dataset
import numpy as np
f='/ruta/wrfout_d01_YYYY-MM-DD_HH:MM:SS'
d=Dataset(f)
lat=d.variables['XLAT'][0]; lon=d.variables['XLONG'][0]
j,i=np.unravel_index(np.argmin((lat+25.28)**2+(lon+57.63)**2), lat.shape)
ph=d.variables['PH'][0,:,j,i]; phb=d.variables['PHB'][0,:,j,i]
p=d.variables['P'][0,:,j,i]; pb=d.variables['PB'][0,:,j,i]
z=(ph+phb)/9.81; zm=0.5*(z[:-1]+z[1:])
hgt=float(d.variables['HGT'][0,j,i]); pres=(p+pb)/100
print('indice',j,i,'HGT',hgt)
for k in range(44):
    print(k+1, float(zm[k]-hgt), float(pres[k]))
d.close()
PY
```
