# UNIDAD 03 — Variables, especies emitidas, unidades, potencia radiativa y alturas de inyección

**Corte:** 9 de diciembre de 2026.
**Ámbito:** GFAS crudo (GRIB 2019–2020), producto `EMISf` y diagnóstico `_fem` de CHIMERE.
**Carácter:** solo lectura; no se descargó, simuló ni modificó nada.

**Etiquetas:** **[V]** verificado directamente; **[D]** documentación/inventario previo; **[I]** inferencia.

---

## 1. Resumen ejecutivo

1. **GFAS crudo contiene 43 variables:** 19 en la colección original y 24 en la complementaria. **[V]**
2. **La cadena emiFIRES usa 39:** 33 especies químicas, `cfire` no reactivo y 5 diagnósticos (`offire`, `frpfire`, `crfire`, `apt`, `mami`). **[V]**
3. **Quedan fuera 4 variables:** `tcfire`, `nmhcfire`, `injh` y `apb`. **[V]**
4. **Todas las variables de flujo están en `kg m⁻² s⁻¹`**, salvo `frpfire` (`W m⁻²`), las alturas (`m`) y `offire` (etiquetada `dimensionless`, pero con valores de porcentaje). **[V]**
5. **El producto `EMISf` contiene 42 especies modelo** y 7 diagnósticos, en `molecule/cm²/s`; las dos especies de carbono “bulk” (`BBBCAR_fin`, `BBOCAR_fin`) salen en `g/m²/s` en `_fem`. **[D]/[V]**
6. **La FRP no escala directamente las emisiones:** se usa para derivar una superficie de fuego (`relsurf`) y una superficie quemada acumulada (`cumburntarea`). **[V]**
7. **Hay cuatro campos de altura:** `apt` (tope de pluma), `mami` (altura media de máxima inyección), `injh` (altura de inyección) y `apb` (base de pluma). Solo `apt` y `mami` llegan al `EMISf`. **[V]**
8. **La verticalización no está en GFAS ni en `EMISf`:** ocurre en CHIMERE con `ifirevprof=1` y produce `_fem` en 15 niveles. **[V]/[I]**
9. **Máximos observados:** FRP 52,27 W m⁻², PM2,5 2,01 × 10⁻⁷ kg m⁻² s⁻¹, `apt` 8.300 m y `mami` 5.378 m en los días analizados. **[V]**
10. **`offire` tiene una etiqueta ambigua:** GRIB dice `dimensionless`, pero los valores 0–5,7 y el producto `EMISf` (`percent`) indican porcentaje. **[V]/[I]**

---

## 2. Variables crudas de GFAS

### 2.1 Colección original (19 variables)

| `shortName` | Nombre | Unidades | Uso en emiFIRES |
|---|---|---|---|
| `pm2p5fire` | Wildfire flux of Particulate Matter PM2.5 | kg m⁻² s⁻¹ | Sí (PM25) |
| `tpmfire` | Wildfire flux of Total Particulate Matter | kg m⁻² s⁻¹ | Sí (TPM) |
| `bcfire` | Wildfire flux of Black Carbon | kg m⁻² s⁻¹ | Sí (BC) |
| `ocfire` | Wildfire flux of Organic Carbon | kg m⁻² s⁻¹ | Sí (OC) |
| `tcfire` | Wildfire flux of Total Carbon in Aerosols | kg m⁻² s⁻¹ | **No** |
| `cofire` | Wildfire flux of Carbon Monoxide | kg m⁻² s⁻¹ | Sí (CO) |
| `co2fire` | Wildfire flux of Carbon Dioxide | kg m⁻² s⁻¹ | Sí (CO2) |
| `ch4fire` | Wildfire flux of Methane | kg m⁻² s⁻¹ | Sí (CH4) |
| `noxfire` | Wildfire flux of Nitrogen Oxides NOx | kg m⁻² s⁻¹ | Sí (nox) |
| `nh3fire` | Wildfire Flux of Ammonia (NH3) | kg m⁻² s⁻¹ | Sí (NH3) |
| `so2fire` | Wildfire flux of Sulfur Dioxide | kg m⁻² s⁻¹ | Sí (SO2) |
| `nmhcfire` | Wildfire flux of Non-Methane Hydro-Carbons | kg m⁻² s⁻¹ | **No** |
| `frpfire` | Wildfire radiative power | W m⁻² | Sí (diagnóstico) |
| `crfire` | Wildfire combustion rate | kg m⁻² s⁻¹ | Sí (diagnóstico) |
| `offire` | Wildfire fraction of area observed | dimensionless* | Sí (diagnóstico) |
| `injh` | Injection height (from IS4FIRES) | m | **No** |
| `apb` | Plume bottom height above surface | m | **No** |
| `apt` | Altitude of plume top | m | Sí (diagnóstico) |
| `mami` | Mean altitude of maximum injection | m | Sí (diagnóstico) |

\* Etiqueta GRIB; los valores observados y el `EMISf` indican porcentaje.

### 2.2 Colección complementaria (24 variables)

| `shortName` | Nombre | Unidades | Uso |
|---|---|---|---|
| `c2h4ofire` | Acetaldehyde (C2H4O) | kg m⁻² s⁻¹ | Sí |
| `c3h6ofire` | Acetone (C3H6O) | kg m⁻² s⁻¹ | Sí |
| `c6h6fire` | Benzene (C6H6) | kg m⁻² s⁻¹ | Sí |
| `c7h8fire` | Toluene (C7H8) | kg m⁻² s⁻¹ | Sí |
| `c4h10fire` | Butanes (C4H10) | kg m⁻² s⁻¹ | Sí |
| `c4h8fire` | Butenes (C4H8) | kg m⁻² s⁻¹ | Sí |
| `c2h6sfire` | Dimethyl sulfide (DMS) | kg m⁻² s⁻¹ | Sí |
| `c2h6fire` | Ethane (C2H6) | kg m⁻² s⁻¹ | Sí |
| `c2h5ohfire` | Ethanol (C2H5OH) | kg m⁻² s⁻¹ | Sí |
| `c2h4fire` | Ethene (C2H4) | kg m⁻² s⁻¹ | Sí |
| `ch2ofire` | Formaldehyde (CH2O) | kg m⁻² s⁻¹ | Sí |
| `c7h16fire` | Heptane (C7H16) | kg m⁻² s⁻¹ | Sí |
| `c6h14fire` | Hexanes (C6H14) | kg m⁻² s⁻¹ | Sí |
| `c6h12fire` | Hexene (C6H12) | kg m⁻² s⁻¹ | Sí |
| `c5h8fire` | Isoprene (C5H8) | kg m⁻² s⁻¹ | Sí |
| `ch3ohfire` | Methanol (CH3OH) | kg m⁻² s⁻¹ | Sí |
| `c8h16fire` | Octene (C8H16) | kg m⁻² s⁻¹ | Sí |
| `c5h12fire` | Pentanes (C5H12) | kg m⁻² s⁻¹ | Sí |
| `c5h10fire` | Pentenes (C5H10) | kg m⁻² s⁻¹ | Sí |
| `c3h8fire` | Propane (C3H8) | kg m⁻² s⁻¹ | Sí |
| `c3h6fire` | Propene (C3H6) | kg m⁻² s⁻¹ | Sí |
| `terpenesfire` | Terpenes (C5H8)n | kg m⁻² s⁻¹ | Sí |
| `c8h10fire` | Xylene (C8H10) | kg m⁻² s⁻¹ | Sí |
| `cfire` | Wildfire overall flux of burnt Carbon | kg m⁻² s⁻¹ | Sí (diagnóstico) |

### 2.3 Variables excluidas

| Variable | Motivo |
|---|---|
| `tcfire` | No está en `CAMS_specieslist.txt`; la masa de aerosol se construye con TPM, PM2,5, OC y BC. |
| `nmhcfire` | No está en la lista; la especiación explícita de 23 COV la sustituye. |
| `injh` | No está en la lista; la altura de inyección se representa con `apt` y `mami`. |
| `apb` | No está en la lista; solo se conserva el tope de pluma (`apt`). |

**Lectura [V]:** la exclusión no es un fallo de descarga: las cuatro variables están en el GRIB, pero `CAMS_specieslist.txt` —la lista que lee emiFIRES— no las incluye. El `EMISf` no las contiene.

---

## 3. Unidades y semántica

| Magnitud | Unidad cruda | Unidad `EMISf` | Unidad `_fem` |
|---|---|---|---|
| Flujo de especies | kg m⁻² s⁻¹ | molecule cm⁻² s⁻¹ | molecules cm⁻² s⁻¹ |
| Carbono “bulk” BB | kg m⁻² s⁻¹ | molecule cm⁻² s⁻¹ | **g m⁻² s⁻¹** |
| FRP | W m⁻² | W m⁻² | no se escribe |
| Combustión | kg m⁻² s⁻¹ | kg m⁻² s⁻¹ | no se escribe |
| Alturas | m | m | no se escriben |
| Fracción observada | dimensionless* | percent | no se escribe |
| Superficie quemada | — | [0:1] | no se escribe |

\* Etiqueta GRIB; semántica real de porcentaje.

### 3.1 Conversión documentada

La cadena emiFIRES aplica, en este orden:

1. **Crudo → ascii filtrado:** sin cambio de unidades; se conserva `kg m⁻² s⁻¹`.
2. **Ascii → `FiresFlux`:** conversión `kg m⁻² s⁻¹ → g cm⁻² s⁻¹` con factor **0,1** (`kgm2TOgcm2=0.1`).
3. **`FiresFlux` → `EMISf`:** agregación a especies CHIMERE; cada coeficiente se multiplica por `6,023 × 10²³ / masa_molar` y por un factor de reactividad `(1 − exp(−k_r)) / (1 − exp(−k_m))`.
4. **`EMISf` → `_fem`:** CHIMERE conserva la unidad molecular para 40 especies y convierte las dos especies “bulk” de carbono a `g m⁻² s⁻¹`.

**Lectura [V]:** la conversión a moléculas no es un simple cambio de unidad; incluye la masa molar de la especie modelo y un factor de envejecimiento químico. Por eso el coeficiente de agregación no conserva la masa literal.

---

## 4. Especies emitidas en `EMISf` y `_fem`

`EMISf` y `_fem` contienen **las mismas 42 especies**, en el mismo orden:

| Grupo | Especies |
|---|---|
| Carbono orgánico/elemental y HAP | `BBBCAR_fin`, `BBOCAR_fin`, `BCAR_fin`, `OCAR_fin`, `BaP_fin`, `BbF_fin`, `BkF_fin` |
| Material particulado | `PPM_big`, `PPM_coa`, `PPM_fin`, `TPPM_coa`, `TPPM_fin` |
| Gases inorgánicos | `NO`, `NO2`, `HONO`, `CO`, `SO2`, `H2SO4_fin`, `NH3`, `CH4`, `CO2` |
| COV y oxigenados | `TOL`, `TMB`, `C2H6`, `NC4H10`, `C2H4`, `C3H6`, `APINEN`, `C5H8`, `OXYL`, `HCHO`, `CH3CHO`, `CH3COE`, `CH3OH`, `C2H5OH`, `DMS`, `ALK4`, `ALK5`, `ARO1`, `ARO2`, `OLE1`, `OLE2` |

**Total:** 7 + 5 + 9 + 21 = **42 especies**.

### 4.1 Diagnósticos de `EMISf`

| Variable | Unidad | Papel |
|---|---|---|
| `cumburntarea` | [0:1] | Superficie de fuego/quemada acumulada |
| `mami` | m | Altura media de máxima inyección |
| `offire` | percent | Fracción de área observada |
| `frpfire` | W m⁻² | Potencia radiativa |
| `apt` | m | Altitud del tope de pluma |
| `cfire` | kg m⁻² s⁻¹ | Flujo total de carbono quemado |
| `crfire` | kg m⁻² s⁻¹ | Tasa de combustión |

**Lectura [D]:** los 7 diagnósticos están en `EMISf`, pero **no** en `_fem`; CHIMERE los usa internamente para la inyección y solo escribe las 42 especies.

### 4.2 Masa molar y reactividad

El archivo `tablas/variables_emisf_fem.tsv` contiene, para cada especie, su masa molar y su tasa de reacción según `AGGREGATION_melchior`. Los valores van de 16 (CH4) a 252 (HAP) y las tasas de 0,001 a 15,14. No se reproducen las 42 filas aquí para no duplicar la tabla; se consultan en el TSV. **[V]**

---

## 5. Mapeo GFAS → especies CHIMERE

### 5.1 Reglas principales

| GFAS | Especie(s) modelo | Coeficiente | Observación |
|---|---|---|---|
| `tpmfire` (TPM) | `PPM_coa`, `TPPM_coa` | 1, 1 | PM total grueso |
| `pm2p5fire` (PM2,5) | `PPM_fin` +1; `PPM_coa` −1; `TPPM_fin` +1; `TPPM_coa` −1 | ±1 | Separa fino de grueso |
| `ocfire` (OC) | `BBOCAR_fin` 1,6; `OCAR_fin` 1,6; `PPM_fin` −1,6 | 1,6 | Ajuste de carbono orgánico |
| `bcfire` (BC) | `BBBCAR_fin` 1; `BCAR_fin` 1; `PPM_fin` −1 | 1 | Ajuste de carbono negro |
| `so2fire` | `SO2` | 1 | — |
| `cofire` | `CO` | 1 | — |
| `ch4fire` | `CH4` | 1 | k = 0,001 |
| `nh3fire` | `NH3` | 1 | — |
| `noxfire` | `NO` 90 %, `NO2` 10 % | 1 | Reparto fijo |
| `co2fire` | `CO2` | 1 | — |
| `c2h4ofire` | `CH3CHO` | 1 | Acetaldehído |
| `c3h6ofire` | `CH3COE` | 1 | Acetona |
| `c6h6fire` | `TOL` 0,5; `TMB` 0,5; `OXYL` 1 | 0,5/0,5/1 | Benceno |
| `c7h8fire` | `TOL` 1; `OXYL` 1; `ARO1` 1 | 1/1/1 | Tolueno |
| `c8h10fire` | `TMB` 1; `OXYL` 1; `ARO2` 1 | 1/1/1 | Xileno |
| `c2h4fire` | `C2H4` | 1 | Eteno |
| `c3h6fire` | `C3H6`; `OLE1` | 1; 1 | Propeno |
| `c5h8fire` | `C5H8`; `TOL` 0,5; `TMB` 0,5 | 1; 0,5; 0,5 | Isopreno |
| `terpenesfire` | `APINEN` | 1 | Terpenos |
| `cfire` | `cfire` | 1 | Pasa directo, no reactivo |
| `offire` | `offire` | 1 | Pasa directo |
| `frpfire` | `frpfire` | 1 | Pasa directo |
| `crfire` | `crfire` | 1 | Pasa directo |
| `apt` | `apt` | 1 | Pasa directo |
| `mami` | `mami` | 1 | Pasa directo |

**Lectura [V]:** el mapeo completo, con los 42 productos y los coeficientes sin redondear, está en `tablas/mapeo_gfas_emisf.tsv`. Las filas `hialkans`, `hialkens` y `toluene` del archivo de agregación son legado y no corresponden a variables GFAS v1.2; no se usan.

### 5.2 Cobertura del mapeo

| Concepto | Valor |
|---|---:|
| Variables crudas | 43 |
| Variables usadas | 39 |
| Variables excluidas | 4 |
| Especies crudas con agregación | 33 |
| Especies modelo | 42 |
| Filas del TSV de mapeo (incluye diagnósticos y exclusiones) | 68 |

**Lectura [V]:** 33 especies crudas se reparten en 42 especies modelo; varias variables alimentan más de una especie (PM, OC, BC, NOx, aromáticos). El número de filas de mapeo es mayor que el de variables porque una variable puede tener varios productos.

---

## 6. Potencia radiativa (FRP)

### 6.1 Disponibilidad

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Variable cruda | `frpfire` | [V] |
| Unidad | W m⁻² | [V] |
| Frecuencia | diaria | [V] |
| En `EMISf` | `frpfire`, W m⁻² | [D] |
| En `_fem` | no se escribe | [D] |

### 6.2 Uso en la cadena

En `src2chimere4fires.F90`:

1. Se lee `FiresFilt_frpfire_*`.
2. Se calcula `loc_frpsurf = FRP × ymax / xmax`, con `xmax=10` y `ymax=1`.
3. Se acumula `relsurfhrc` por celda, con tope 1.
4. Se escribe `FiresFlux_relsurf_*`.
5. `sectoremis_cams` lo publica como `cumburntarea` ([0:1]).

**Lectura [V]:** la FRP no multiplica las emisiones. Solo construye una **superficie de fuego/quemada** usada como diagnóstico y, probablemente, como proxy de área. La emisión de cada especie viene de su propio flujo GFAS.

### 6.3 Discrepancia de factor

El comentario del código dice “FRPmax=50 W m⁻² representa 100 %”, pero el código usa `xmax=10`, `ymax=1`: **10 W m⁻² = 100 %**. Es un factor 5 entre comentario y código. No se corrigió; se documenta. **[V]**

### 6.4 Valores observados

| Día | FRP máx (W m⁻²) | Suma FRP | Celdas con FRP > 0 |
|---|---:|---:|---:|
| 2019-08-19 | 13,68 | 294,5 | 1.211 |
| 2019-09-12 | 8,93 | 334,3 | 1.258 |
| 2020-09-02 | 52,27 | 380,3 | 620 |
| 2020-09-15 | 20,72 | 371,0 | 885 |

**Lectura [V]:** la FRP es intensa en septiembre de 2020, coherente con el episodio E13. La suma es sobre la malla completa y no debe interpretarse como energía total sin integrar el área y el tiempo.

---

## 7. Alturas de inyección

### 7.1 Campos disponibles

| Campo | Nombre | Unidad | ¿Llega a `EMISf`? | ¿Llega a `_fem`? |
|---|---|---|---|---|
| `apt` | Altitud del tope de pluma | m | Sí | No (solo especies) |
| `mami` | Altura media de máxima inyección | m | Sí | No (solo especies) |
| `injh` | Altura de inyección (IS4FIRES) | m | **No** | No |
| `apb` | Base de pluma sobre la superficie | m | **No** | No |

### 7.2 Valores observados

| Día | `apt` máx (m) | `mami` máx (m) | Celdas con `apt` > 0 |
|---|---:|---:|---:|
| 2019-08-19 | 6.700 | 4.909 | 465 |
| 2019-09-12 | 8.300 | 5.378 | 665 |
| 2020-09-02 | 4.482 | 3.773 | 227 |
| 2020-09-15 | 5.700 | 4.671 | 421 |

**Lectura [V]:** no todas las celdas con fuego tienen altura de pluma. En los días analizados, las celdas con `apt` positivo son 227–665, frente a 620–1.258 celdas con PM2,5 positivo. La cobertura vertical es parcial.

### 7.3 Uso en CHIMERE

| Parámetro CHIMERE | Valor | Etiqueta |
|---|---|---|
| `iuse_firemis` | 1 | [V] |
| `ifirevprof` | 1 | [V] |
| `ifire2dust` | 1 | [V] |
| `ifire2lai` | 0 | [V] |
| `ifire2drydep` | 0 | [V] |
| Niveles de salida | 15 | [D] |

**Lectura [V]/[I]:** `ifirevprof=1` activa un perfil vertical; `EMISf` aporta `apt` y `mami` como información de altura. La forma exacta del perfil no está documentada en los archivos locales; se infiere que CHIMERE distribuye la emisión superficial entre las 15 capas usando esas alturas. `injh` y `apb` no están disponibles en `EMISf`, por lo que la cadena no puede usar la base de pluma ni la altura IS4FIRES.

---

## 8. Disponibilidad efectiva

| Nivel | Especies | Diagnósticos | Vertical | Estado |
|---|---:|---:|---|---|
| GRIB crudo | 33 especies + `cfire` | `offire`, `frpfire`, `crfire`, `apt`, `mami`; `injh`/`apb` excluidos | No | Completo 2019–2020 |
| `EMISf` | 42 | 7 | No (2D por fuente) | 144 días |
| `_fem` | 42 | 0 | 15 niveles | 144 días |

**Lectura [V]/[D]:** la información de especies está completa en los tres niveles. La información de altura existe en el crudo y en `EMISf`, pero no se conserva como variable en `_fem`; solo se ve su efecto en la distribución vertical de las 42 especies.

---

## 9. Límites

- No se auditaron los valores de las 43 variables en los 731 días; los rangos presentados son de cuatro días y de la muestra de 2019-01-01.
- No se verificó la coherencia de masa entre TPM, PM2,5, OC y BC; los coeficientes de agregación pueden no conservar masa.
- No se conoce la versión exacta del código que generó el `EMISf` (metadato v2022 vs paquete v2023r2).
- No se conoce la forma exacta del perfil vertical de CHIMERE; solo el flag `ifirevprof=1`.
- La etiqueta de `offire` es ambigua y no se corrigió.
- No se evaluó la calidad científica de la FRP ni de las alturas.

---

## 10. Síntesis

GFAS ofrece **43 variables**: 19 originales y 24 complementarias. La cadena emiFIRES usa **39** y descarta `tcfire`, `nmhcfire`, `injh` y `apb`. Las emisiones se convierten de `kg m⁻² s⁻¹` a `g cm⁻² s⁻¹` y luego a `molecule cm⁻² s⁻¹`, con agregación química a **42 especies**. La FRP se usa para derivar superficie quemada, no para escalar emisiones. Las alturas `apt` y `mami` llegan a `EMISf`; `injh` y `apb` no. CHIMERE verticaliza con `ifirevprof=1` y escribe `_fem` en 15 niveles, sin conservar los diagnósticos de altura.
