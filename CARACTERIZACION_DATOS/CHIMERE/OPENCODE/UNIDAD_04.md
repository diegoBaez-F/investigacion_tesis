# UNIDAD 04 — Configuración física, química y numérica de las simulaciones CHIMERE

**Corte:** 2026-12-09.
**Nodos:** `cluster` y `compute-0-0`.
**Ámbito:** los 15 episodios canónicos E01–E15 de `08_chimere_runs_2019_2020`, sus archivos `chimere.par.*` y los registros de ejecución.
**Carácter:** solo lectura sobre los datos de simulación. No se generaron figuras, no se ejecutaron simulaciones, no se modificaron datos, no se transfirieron datos de simulación entre nodos (solo configuración de texto y cabeceras a un área temporal local para comparación) y no se hizo commit.
**Antecedente:** continúa `UNIDAD_01.md`, `UNIDAD_02.md` y `UNIDAD_03.md`. No se repite el inventario ni la estructura de variables.

**Etiquetas:** **[V]** verificado directamente; **[D]** recuperado de documentación previa o del código fuente; **[I]** inferencia explícita.

---

## 1. Resumen ejecutivo

1. **Modelo:** CHIMERE **v2023r3**, compilación `PROD`, acoplamiento **offline unidireccional** con WRF (`Online=0`, `Cpl_case=1`), dominio `PARAGUAY`, meteo `WRF d01` **[V]**.
2. **Mecanismo químico:** `mecachim=2`, que el código y los scripts de CHIMERE mapean a **MELCHIOR2**; la documentación del proyecto lo describe como **MELCHIOR2 reducido** **[V]/[D]**. No es SAPRC.
3. **Aerosoles:** esquema **químicamente activo** (`aero=1`), **10 bins** de tamaño, **13 componentes**, diámetros de **0.01 a 40 µm**, carbono orgánico/elemental incluido (`carb=1`), SOA con opción `med`, agua aerosol y partición inorgánica **[V]**.
4. **Transporte:** advección horizontal `iadv=2`, vertical `iadvv=1`, esquema **two-step** (`imethod=0`), CFL máximo 0.8, convección profunda activada (`ideepconv=1`) **[V]**.
5. **Mezcla y capa límite:** usa la altura de capa límite del meteoro (`idiagblh=0`), sin corrección urbana (`urbancorr=0`); flujos de superficie del meteoro (`idiagflux=0`) **[V]**.
6. **Deposición:** seca de aerosoles **Zhang et al. (2001)** (`iadrydep=2`), gases por esquema de resistencia tipo Wesely, deposición húmeda activa y **resuspensión** activada (`resusp=1`) **[V]/[D]**.
7. **Emisiones:** antropogénicas **CAMS** (`EMI_2019` o `EMI_2020` según el episodio), biogénicas **MEGAN** (`iusebemis=1`, LAI MODIS), fuego **GFAS** (`iuse_firemis=1`, perfil vertical `ifirevprof=1`), polvo **GOCART** (`iusedust=1`) **[V]**.
8. **Condiciones iniciales y de borde:** gases y aerosoles no polvo de **LMDz4-INCA3** (`LMDz4_INCA3_96x95x19_v2013c`), polvo de **GOCART**, con actualización diaria (`bcgasdt=1`, `bcaerdt=1`, `bcdustdt=1`) **[V]**.
9. **Numérico:** `dtphys=20 min`, `dtchem=20 min` (3 pasos físicos por hora), 2 iteraciones Gauss-Seidel (3 en spin-up), 1 hora de spin-up, 18 procesos CHIMERE + 2 XIOS (30 + 3 en E13) **[V]**.
10. **Las diferencias reales entre episodios son mínimas:** fecha y directorio meteorológico, año de emisiones antropogénicas (2019 vs 2020) y reparto de procesos en E13. **No hay cambios de mecanismo, aerosol, deposición, dominio ni vertical** **[V]**.
11. **Corrección importante de lectura:** el atributo global `Physical_timestep = 20` **está en minutos**, no en segundos. El código (`time_mod.F90`) convierte `dtphys` a segundos multiplicando por 60. Leerlo como 20 s es un error **[V]**.
12. **E08 es el único episodio con tres configuraciones** (`E08_2019`, `E08_bridge`, `E08_2020`), y la diferencia es solo el directorio de emisiones antropogénicas; el resto de parámetros es idéntico **[V]**.

---

## 2. Método y límites

### 2.1 Operaciones realizadas

- Lectura de los archivos `chimere.par.paraguay_fnl_cams_gfas_E##_*` y del genérico `..._2019_2020` en ambos nodos.
- Diferencias textuales normalizadas para separar rutas/fechas de parámetros científicos.
- Lectura de los scripts autogenerados `*_1.sh` para confirmar los valores efectivos.
- Lectura de los atributos globales de `_out` y `end.` (`CHIMERE_version`, `Physical_timestep`, `Chemical_timestep`, `Labchem`, `Online`, `Cpl_case`).
- Lectura del código fuente de CHIMERE v2023r3 para confirmar el mapeo de mecanismos, la unidades de `dtphys`/`dtchem`, el esquema de deposición y las opciones de aerosoles.
- Lectura de los registros de ejecución para confirmar el archivo de parámetros usado por día.

### 2.2 Criterios

- **Diferencia científica:** cambio de mecanismo, aerosol, deposición, transporte, dominio, vertical o tipo de emisión. Un cambio de ruta, fecha, año de emisión o número de procesos no es un cambio científico de esquema, pero sí puede afectar al resultado.
- **Valor efectivo:** el del script `*_1.sh` y del log, no solo el del archivo de configuración.
- **Etiquetas:** **[V]**, **[D]**, **[I]**.

### 2.3 Límites

- No se re-ejecutó ninguna simulación ni se hicieron pruebas de sensibilidad.
- No se auditaron los valores de los campos ni se calcularon métricas.
- No se verificó la versión exacta de las bibliotecas de emisiones o de los datos CAMS/GFAS más allá de los nombres y atributos.
- No se estudió la factibilidad de una simulación anual.
- No se generaron figuras, no se transfirieron datos de simulación, no se modificaron datos y no se hizo commit.

---

## 3. Versión y acoplamiento

| Atributo | Valor | Etiqueta |
|---|---|---|
| Modelo | `chimere_v2023r3` | [V] |
| Compilación | `PROD` | [V] |
| Dominio | `PARAGUAY` | [V] |
| Acoplamiento | `Online=0` | [V] |
| Caso de acoplamiento | `Cpl_case=1` | [V] |
| Driver meteorológico | `WRF` | [V] |
| Dominio meteorológico | `d01` | [V] |
| Tipo de archivo | `CHIMERE_type=out` | [V] |
| Etiqueta química | `Labchem=2101100210021.10` | [V] |

**Lectura [V]:** el acoplamiento es **offline**: CHIMERE lee archivos WRF ya producidos y no retroalimenta la meteorología. `Cpl_case=1` es el caso de acoplamiento secuencial con meteorología externa. No hay química online ni retroalimentación de aerosoles a WRF.

**Consecuencia [I]:** los campos meteorológicos son los de la simulación WRF episódica correspondiente; CHIMERE no corrige ni genera su propia meteorología. La calidad del transporte y de la mezcla depende de WRF.

---

## 4. Configuración química

### 4.1 Mecanismo

| Parámetro | Valor | Interpretación | Etiqueta |
|---|---|---|---|
| `mecachim` | 2 | MELCHIOR2 | [V] |
| `aero` | 1 | Aerosoles químicamente activos | [V] |
| `Labchem` | `2101100210021.10` | Etiqueta de la base química | [V] |

**Verificación [V]/[D]:** en `chemprep-check_consistency.sh`, `mecachim=2` asigna `meca=melchior2`; `mecachim=3` y `4` asignan `saprc`. El código de `chemistry_mod.F90` usa la lógica `mecachim<=2` para el mecanismo reducido y `>=3` para SAPRC. La documentación del proyecto (`argencon/`) describe la configuración como **MELCHIOR2 reducido**. Por tanto, **no es SAPRC** y no debe etiquetarse como tal.

### 4.2 Especies gaseosas representadas

El `_out` contiene 58 especies gaseosas y 7 familias (ver `UNIDAD_03.md`). El conjunto es consistente con MELCHIOR2:

- **Inorgánicos:** `O3`, `NO`, `NO2`, `NO3`, `N2O5`, `HONO`, `HNO3`, `NH3`, `SO2`, `H2SO4`, `H2O2`.
- **Radicales:** `OH`, `HO2`, `CH3O2H`.
- **COV biogénicos:** `C5H8`, `APINEN`, `BPINEN`, `LIMONE`, `TERPEN`, `OCIMEN`, `HUMULE`.
- **COV antropogénicos:** `C2H4`, `C2H6`, `C3H6`, `NC4H10`, `CH4`, `TOL`, `TMB`, `OXYL`.
- **Productos:** `HCHO`, `CH3CHO`, `CH3COE`, `GLYOX`, `MGLYOX`, `MEMALD`, `MVK`, `MAC`, `PAN`, `oPAN`, `toPAN`, `PANH`, `PPA`, `CH3COO`, `CH3COY`.
- **Trazadores:** `CARNIT`, `ISNI`, `oRN1`, `oRO2`, `oROOH`, `obio`, `obioH`.
- **Familias:** `NOX`, `OX`, `HOX`, `NOY`, `ROOH`, `TOTPAN`, `HCNM`.

### 4.3 Química acuosa y heterogénea

- `H2SO4AQ` sugiere química acuosa de sulfato **[V]/[I]**.
- `N2O5` y `HNO3` permiten química heterogénea de nitrato **[V]/[I]**.
- `aero=1` activa la química de aerosoles; no es un modelo solo de gases **[V]**.

**Lectura [V]/[I]:** el mecanismo incluye química en fase gaseosa y acuosa/heterogénea, pero el detalle de las reacciones no está en la salida. La salida permite analizar productos, no el mecanismo reacción a reacción.

---

## 5. Aerosoles

### 5.1 Esquema de tamaño

| Parámetro | Valor | Etiqueta |
|---|---|---|
| `aero` | 1 | [V] |
| `nbins` | 10 | [V] |
| `dmin` | 0.01 µm | [V] |
| `dmax` | 40.0 µm | [V] |
| `iforcut` | 1 | [V] |
| `carb` | 1 | [V] |
| `soatyp` | `med` | [V] |

**Bins [V]:** 10 secciones con diámetros de corte de 0.01, 0.022, 0.048, 0.107, 0.235, 0.516, 1.14, 2.5, 5.0, 10.0 y 40.0 µm. El diámetro medio de masa va de 0.015 a 20 µm.

**Interpretación [I]:** la resolución de 10 bins cubre desde nucleación/aitken hasta polvo grueso. Es adecuada para PM2.5/PM10 y para polvo, pero no resuelve modos finos con la fineza de un modelo seccional de 20–30 bins.

### 5.2 Composición

13 componentes (ver `UNIDAD_03.md`):

- **Carbonosos:** `BCAR` (carbono negro), `OCAR` (carbono orgánico), `PPM` (partículas primarias).
- **Polvo:** `DUST`.
- **Orgánicos secundarios:** `AnA1D`, `AnBmP` (antropogénicos), `BiA1D`, `BiBmP` (biogénicos), `ISOPA1` (isopreno).
- **Inorgánicos:** `H2SO4` (sulfato), `HNO3` (nitrato), `NH3` (amonio).
- **Agua:** `WATER`.

**Lectura [V]:** la presencia de `WATER` y de `H2SO4`/`HNO3`/`NH3` indica que el aerosol se trata con higroscopicidad y partición inorgánica, no como masa inerte.

### 5.3 Formación de SOA

- `soatyp=med` corresponde a `soatyp_num=2` y `calcsoatyp=1` en los scripts **[V]**.
- `carb=1` incluye especies carbonosas **[V]**.
- La salida contiene fracciones antropogénicas y biogénicas separadas (`AnA1D`, `AnBmP`, `BiA1D`, `BiBmP`, `ISOPA1`) **[V]**.

**Lectura [I]:** la opción `med` es una parametrización de reparto de SOA; el nombre no debe interpretarse como un dominio geográfico «Mediterráneo». Es una opción numérica del esquema.

---

## 6. Transporte, mezcla y convección

| Parámetro | Valor | Significado | Etiqueta |
|---|---|---|---|
| `iadv` | 2 | Esquema de advección horizontal | [V] |
| `iadvv` | 1 | Esquema de advección vertical | [V] |
| `imethod` | 0 | Two-step | [V] |
| `splitcfl` | 1 | CFL para transporte | [V] |
| `cflmax` | 0.8 | CFL máximo | [V] |
| `ideepconv` | 1 | Convección profunda activa | [V] |
| `urbancorr` | 0 | Sin corrección urbana | [V] |
| `idiagblh` | 0 | BLH del meteoro | [V] |
| `idiagflux` | 0 | u*/Q0 del meteoro | [V] |

**Lectura [V]/[I]:** el transporte horizontal usa un esquema de orden superior (`iadv=2`) y el vertical uno estable (`iadvv=1`). La convección profunda está activa, lo que permite el transporte vertical rápido en eventos convectivos. No hay corrección urbana, de modo que el efecto de isla de calor urbana no se añade explícitamente; la señal urbana entra por emisiones y por la meteorología WRF.

**Consecuencia [I]:** en un dominio de 9 km, la convección y la advección son los mecanismos dominantes de transporte regional. La subgrid urbana no se resuelve; Asunción es una celda de 9 km.

---

## 7. Deposición

| Parámetro | Valor | Significado | Etiqueta |
|---|---|---|---|
| `iadrydep` | 2 | Aerosoles: Zhang et al. (2001) | [V]/[D] |
| `resusp` | 1 | Resuspensión activa | [V] |
| Deposición húmeda | activa | Flujos `*_gasWET`, `*_aerbinWET` | [V] |

**Verificación [V]/[D]:** en `deposition_mod.F90`, `iadrydep=1` llama a `depaero_wesely` y `iadrydep=2` a `depaero_zhang`. Por tanto, la deposición seca de aerosoles es **Zhang**, no Wesely. Los gases usan el esquema de resistencia con velocidad de deposición (`*_gasVd`), coherente con Wesely.

**Productos [V]:** el archivo `_dep` separa velocidad seca, flujo seco, flujo húmedo y sedimentación por bin (`vsed`). Permite cerrar el balance de masa por especie y tamaño.

**Lectura [I]:** la resuspensión (`resusp=1`) recicla parte del material depositado, especialmente polvo y partículas primarias. Es relevante en un dominio con suelos secos y eventos de viento.

---

## 8. Emisiones

### 8.1 Antropogénicas

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Base | CAMS | [V] |
| Directorio | `04_data_processed/emisurf/PARAGUAY-CAMS/EMI_2019` o `EMI_2020` | [V] |
| Especies | 26 (ver `_aem`) | [V] |
| Unidades | molecules/cm²/s | [V] |
| Frecuencia | horaria | [V] |

**Diferencia por episodio [V]:** E01–E08 usan `EMI_2019`; E09–E15 usan `EMI_2020`. E08 cruza el año y usa `E08_2019`, `E08_bridge` y `E08_2020` según el tramo. La base es la misma (CAMS), pero el año de datos es distinto.

### 8.2 Biogénicas

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Esquema | MEGAN | [D] |
| `iusebemis` | 1 | [V] |
| `ilai` | MOD | [V] |
| Especies | 14 (ver `_bem`) | [V] |
| Unidades | g/m²/s | [V] |

**Lectura [V]/[D]:** las emisiones biogénicas dependen de LAI MODIS y de la meteorología. Incluyen isopreno, monoterpenos y compuestos oxigenados. Son relevantes para la formación de SOA biogénico y ozono.

### 8.3 Fuego

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Base | GFAS | [D] |
| `iuse_firemis` | 1 | [V] |
| `ifirevprof` | 1 | [V] |
| `ifire2dust` | 1 | [V] |
| `ifire2lai` | 0 | [V] |
| `ifire2drydep` | 0 | [V] |
| Especies | 42 (ver `_fem`) | [V] |
| Unidades | molecules/cm²/s (salvo `BBBCAR_fin`, `BBOCAR_fin` en g/m²/s) | [V] |

**Lectura [V]/[I]:** el fuego se inyecta con perfil vertical (`ifirevprof=1`) y contribuye al polvo (`ifire2dust=1`); no modifica LAI ni deposición. Las especies incluyen carbono negro y orgánico, HAP, gases y COV. Es el módulo clave para estudiar penachos de quema.

### 8.4 Polvo

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Base | GOCART | [D] |
| `iusedust` | 1 | [V] |
| `icuth` | 1 | [V] |
| `ifluxv` | 2 | [V] |
| `ifecan` | 1 | [V] |
| Especies | `DUST`, `eDUST` (10 bins) | [V] |

**Lectura [V]:** el polvo se emite por bin y se acopla a la deposición y a la óptica. `icuth=1` usa un esquema de umbral de u*; `ifluxv=2` selecciona el esquema de flujo vertical de polvo; `ifecan=1` usa humedad del suelo.

### 8.5 Emisiones desactivadas

| Proceso | Parámetro | Valor | Etiqueta |
|---|---|---|---|
| DMS marino | `iusedms` | 0 | [V] |
| Sal marina | `iusesalt` | 0 | [V] |
| NOx por rayos | `ilinox` | 0 | [V] |
| Emisiones puntuales | `apointemis` | 0 | [V] |

**Lectura [V]:** el sistema no incluye DMS, sal marina ni NOx por rayos. En un dominio con costa atlántica y actividad convectiva, esto es una limitación para el aerosol marino y para el NOx en altura, pero no impide el estudio de PM continental y de fuego.

---

## 9. Condiciones iniciales y de borde

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Gases | `LMDz4_INCA3_96x95x19_v2013c` | [V] |
| Aerosoles no polvo | `LMDz4_INCA3_96x95x19_v2013c` | [V] |
| Polvo | `GOCART` | [V] |
| `iusebound` | 1 | [V] |
| `iuseini` | 1 | [V] |
| `bcgasdt`, `bcaerdt`, `bcdustdt` | 1 día | [V] |
| Archivos | `IBC/BOUN_CONCS.*`, `INI_CONCS.*` (gas, aer, dust) | [V] |

**Lectura [V]:** las condiciones de borde laterales son diarias y provenientes de un modelo global (LMDz4-INCA3) más polvo GOCART. El dominio es abierto; la señal en Asunción puede estar influida por transporte desde los bordes.

**Consecuencia [I]:** la calidad de la BC global condiciona la parte del aerosol y del ozono de origen remoto. No se dispone de un ensamble de BC; la incertidumbre no está cuantificada en `_out`.

---

## 10. Configuración numérica

| Parámetro | Valor | Significado | Etiqueta |
|---|---|---|---|
| `dtphys` | 20 min | Paso físico | [V] |
| `dtchem` | 20 min | Paso químico | [V] |
| Pasos físicos/hora | 3 | `60/20` | [V] |
| `ngs` | 2 | Iteraciones Gauss-Seidel | [V] |
| `nsu` | 3 | Iteraciones en spin-up | [V] |
| `irs` | 1 h | Horas de spin-up | [V] |
| `nsconcs` | 6 h | Guardado interno de concentraciones | [V] |
| `nsdepos` | 6 h | Guardado de deposición | [V] |
| `nproc_chimere` | 18 (30 en E13) | Procesos CHIMERE | [V] |
| `nproc_xios` | 2 (3 en E13) | Procesos XIOS | [V] |

**Corrección de unidades [V]:** el archivo de configuración dice «Physical time steps (in mn): 20» y `time_mod.F90` convierte `dtphys` a segundos con `dtphys_sec_int = dtphys * 60`. Por tanto, **20 minutos = 1 200 s**, no 20 s. El atributo global `Physical_timestep=20` no incluye unidades y ha llevado a lecturas erróneas. Lo mismo aplica a `dtchem`.

**Lectura [I]:** 3 pasos físicos por hora y 20 min de química son coherentes con un modelo regional de 9 km que usa splitting y resolución implícita. No es un paso de 20 s.

---

## 11. Dominio y vertical

| Aspecto | Valor | Etiqueta |
|---|---|---|
| Horizontal | 219 × 199 celdas | [V] |
| Resolución | 9 km | [V] |
| Vertical | 15 capas | [V] |
| Primera interfaz | 998 hPa | [V] |
| Techo | 300 hPa | [V] |
| Proyección | Lambert conformal | [V] |

Ver `UNIDAD_02.md` y `UNIDAD_03.md` para el detalle. La configuración no cambia entre episodios.

---

## 12. Diferencias inter-episodio

### 12.1 Tabla de diferencias reales

| Episodio | Meteo | Emisiones ant. | Procesos | Reinicio | Otras |
|---|---|---|---|---|---|
| E01 | E01 | EMI_2019 | 18/2 | No | Config genérica `2019_2020` |
| E02 | E02 | EMI_2019 | 18/2 | No | `end` 2019-08-28 |
| E03 | E03 | EMI_2019 | 18/2 | No | Comparte día 12 con E04 |
| E04 | E04 | EMI_2019 | 18/2 | No | OOM y reintento |
| E05 | E05 | EMI_2019 | 18/2 | No | — |
| E06 | E06 | EMI_2019 | 18/2 | No | `end` 2019-11-05 |
| E07 | E07 | EMI_2019 | 18/2 | No | — |
| E08 | E08 | EMI_2019 → bridge → EMI_2020 | 18/2 | No | Tres configuraciones |
| E09 | E09 | EMI_2020 | 18/2 | No | — |
| E10 | E10 | EMI_2020 | 18/2 | Sí (3) | 17 días |
| E11 | E11 | EMI_2020 | 18/2 | No | — |
| E12 | E12 | EMI_2020 | 18/2 | Sí (diario) | 7 `start`/`end` |
| E13 | E13 | EMI_2020 | **30/3** | Sí (diario) | 33 días; el más largo |
| E14 | E14 | EMI_2020 | 18/2 | No | — |
| E15 | E15 | EMI_2020 | 18/2 | Parcial | 1 `start` |

### 12.2 Lo que no cambia

- Mecanismo: `mecachim=2` (MELCHIOR2) en todos **[V]**.
- Aerosoles: `aero=1`, `nbins=10`, `dmin=0.01`, `dmax=40`, `carb=1`, `soatyp=med` **[V]**.
- Deposición: `iadrydep=2`, `resusp=1` **[V]**.
- Transporte: `iadv=2`, `iadvv=1`, `imethod=0`, `cflmax=0.8` **[V]**.
- Convección: `ideepconv=1`; urbana: `urbancorr=0` **[V]**.
- BC: LMDz4-INCA3 + GOCART; `iusebound=1`, `iuseini=1` **[V]**.
- Dominio: 219×199×15, 9 km, Lambert **[V]**.
- Vertical: 15 capas, 998–300 hPa **[V]**.
- Timesteps: 20 min físico y químico **[V]**.
- Frecuencia de salida: horaria **[V]**.

### 12.3 Lo que sí cambia y puede afectar

1. **Año de emisiones antropogénicas:** 2019 vs 2020. No es un cambio de esquema, pero sí de inventario. Puede introducir discontinuidades en la comparación entre episodios de distintos años.
2. **Meteorología:** cada episodio usa su propio WRF. La variabilidad meteorológica es el forzante principal de las diferencias.
3. **Reinicios:** E10, E12, E13 y E15 usan reinicios. Los reinicios pueden introducir pequeñas discontinuidades numéricas si la interpolación de BC/estado no es exacta.
4. **Procesos en E13:** 30/3 en lugar de 18/2. No cambia la física, pero puede cambiar el dominio de descomposición y, en teoría, el orden de las operaciones. No se observaron diferencias estructurales en la salida.
5. **E08 con tres configuraciones:** el cambio de `EMI_2019` a `EMI_E08_BRIDGE` a `EMI_2020` es un cambio de inventario dentro del mismo episodio. Es el caso más delicado para interpretar una serie continua.

---

## 13. Implicaciones científicas

### 13.1 Fortalezas

- **Configuración homogénea:** al no cambiar mecanismo, aerosol, deposición ni dominio, las diferencias entre episodios son atribuibles a meteorología y emisiones, no a cambios de esquema.
- **Cobertura de gases y aerosoles:** permite estudiar ozono, PM, SOA, nitrato, sulfato, polvo y fuego.
- **Deposición completa:** cierra el balance de masa.
- **Emisiones separadas:** antropogénicas, biogénicas, fuego y polvo, por especie y hora.
- **BC global:** permite estudiar transporte remoto.

### 13.2 Limitaciones científicas

- **MELCHIOR2 reducido:** no es un mecanismo detallado; puede simplificar la química de COV y de SOA.
- **10 bins:** resolución de tamaño moderada; no resuelve modos finos.
- **Sin DMS, sal marina ni NOx por rayos:** limita el aerosol marino y el NOx en altura.
- **Sin corrección urbana:** la isla de calor y la rugosidad urbana no se añaden; Asunción es una celda de 9 km.
- **Techo 300 hPa:** no incluye la estratosfera.
- **Offline:** no hay retroalimentación aerosol-meteorología.
- **Una sola realización:** no hay ensamble ni incertidumbre formal.
- **Emisiones 2019 vs 2020:** posible discontinuidad de inventario entre episodios.

### 13.3 Lectura para el estudio de Asunción

Asunción no es un sistema cerrado. La configuración permite:

1. **Separar** emisión local, transporte regional y forzante remoto (BC).
2. **Analizar** la columna vertical y no solo la superficie.
3. **Distinguir** fracciones biogénicas y antropogénicas de PM.
4. **Rastrear** fuegos y polvo.
5. **Cerrar** el balance con deposición.
6. **Comparar** episodios con la misma física y distinta meteorología/emisiones.

---

## 14. Síntesis de hallazgos

1. **CHIMERE v2023r3 offline con WRF d01.**
2. **MELCHIOR2 reducido** (`mecachim=2`), no SAPRC.
3. **10 bins × 13 componentes**, 0.01–40 µm, SOA `med`, carbono y agua.
4. **Advección `iadv=2`/`iadvv=1`, two-step, CFL 0.8, convección profunda.**
5. **Deposición seca Zhang para aerosoles, húmeda activa, resuspensión.**
6. **CAMS + MEGAN + GFAS + GOCART**, con perfil vertical de fuego.
7. **BC LMDz4-INCA3 + GOCART** diaria.
8. **`dtphys=20 min`, `dtchem=20 min`** (no 20 s).
9. **Diferencias reales mínimas:** meteo, año de emisiones, procesos E13, reinicios.
10. **E08 es el caso de mayor heterogeneidad interna** por el cambio de inventario 2019→2020.

---

## 15. Limitaciones de esta unidad

- No se re-ejecutó ni se probó sensibilidad.
- No se auditaron los valores de los campos.
- No se verificó la versión exacta de los datos CAMS/GFAS/GOCART más allá de nombres y atributos.
- No se cuantificó la incertidumbre de las BC ni de las emisiones.
- No se estudió la factibilidad de una simulación anual.
- No se generaron figuras, no se transfirieron datos de simulación, no se modificaron datos y no se hizo commit.
