# Fase 1 — Investigación bibliográfica independiente de la obra original (U02)

**Estado de independencia:** Documento fijado por escrito a partir del estudio íntegro —textual y visual— de la obra primaria y sus fuentes institucionales/técnicas asociadas, **antes** de inspeccionar `capitulos/03_estado_del_arte.tex` (commit `6117edd08fab83b167950a050b02af9bdbd6dcbf`) y sin consultar `CODEX/U02` ni registros derivados.

---

## 0. Identidad, huella, ficha institucional y alcance de la lectura

### 0.1. Ejemplar local examinado
- **Obra:** Nilda Carolina Recalde Acosta (2021). *Estudio de la dispersión atmosférica del material particulado a partir de un modelo de transporte fotoquímico para la ciudad de Asunción*. Tesis de Maestría en Química Ambiental, Facultad de Ciencias Químicas, Universidad Nacional de Asunción (San Lorenzo, Paraguay, diciembre de 2021). Orientador: Prof. Dr. Ángel Rincón Rodríguez.
- **Ruta local:** `/home/dbaez/biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf`
- **Extensión:** 133 páginas PDF (`7,030,189` bytes; A4; PDF 1.5; creado en Microsoft Word 2016 el `Mon Dec 13 13:04:08 2021 -03`).
- **SHA-256 verificado:** `47a68068a723d067a5608cf1cbb7ef699dc47ea5bb8735f1e84e21550fa41374` (**coincidencia exacta** con el valor esperado).
- **Correspondencia de paginación:**
  - Portada y portadilla: sin numerar (págs. 1–2 PDF).
  - Preliminares (`i`–`xiii`): págs. 3–15 PDF (incluye p. `i` / 3 PDF «HOJA PARA FICHA DE APROBACIÓN» y p. `iii` / 5 PDF hoja de aprobación en blanco con «Aprobado en fecha de xxxx de 2021» y líneas punteadas para el tribunal).
  - Cuerpo, anexos y bibliografía (`1`–`118`): págs. 16–133 PDF (**fórmula exacta: `pág. PDF = pág. impresa + 15`**).

### 0.2. Cotejo con la ficha institucional (RI-CONACYT)
- **URL consultada:** `https://repositorio.conacyt.gov.py/handle/20.500.14066/3942?show=full` (metadatos Dublin Core descargados y parseados).
- **Coincidencias verificadas:** título, autora (`Recalde Acosta, Nilda Carolina`), orientador (`Rincón Rodríguez, Ángel Alberto`), institución (`UNA – Facultad de Ciencias Químicas`), grado (`Maestría en Química Ambiental`), fecha de emisión (`2021-12`), financiamiento CONACYT (`POSG17-105`), resumen español e inglés (coincidencia literal con pp. `v`–`vi` / 7–8 PDF, incluyendo la errata «Kerner Emissions» y la omisión de SMOKE en la frase inglesa «composed of the CMAQ and WRF models»).
- **Diferencias documentadas:**
  1. `dc.format.extent` declara **`130 páginas`**, frente a las **133 páginas PDF** del ejemplar local (diferencia de 3 páginas posiblemente debida a exclusión de hojas preliminares/portadas o a una versión definitiva posdefensa distinta del borrador Word del 13/12/2021 con hoja de aprobación sin completar).
  2. `dc.rights.accessRights` indica **`info:eu-repo/semantics/embargoedAccess`**, por lo que no se tuvo acceso al archivo binario depositado en RI-CONACYT y **no se afirma identidad binaria** entre el ejemplar local y el depositado en el repositorio.

### 0.3. Alcance de la lectura textual y visual
- **Lectura textual completa:** portada, preliminares (`i`–`xiii`), capítulos 1–3 (pp. 1–7 / 16–22 PDF), fundamentos técnicos relevantes del cap. 4 (especialmente §§4.13–4.15, pp. 22–60 / 37–75 PDF), capítulo 5 completo (pp. 61–79 / 76–94 PDF), capítulo 6 completo (pp. 80–105 / 95–120 PDF), capítulo 7 y *Consideraciones presentes y futuras* (pp. 106–111 / 121–126 PDF), Anexos (pp. 112–114 / 127–129 PDF) y Bibliografía (pp. 115–118 / 130–133 PDF).
- **Examen visual directo (imágenes PNG renderizadas):** Tablas 4–6 (pp. 68, 73, 78–79 / 83, 88, 93–94 PDF), Figuras 9–15 (pp. 62–65, 67, 74–75 / 77–80, 82, 89–90 PDF), Figuras 16–50 (pp. 81–104 / 96–119 PDF, con renderizado adicional a 240 DPI para la Figura 24 en p. 86 / 101 PDF) y Anexos (pp. 112–114 / 127–129 PDF).
- **Limitación fundamental de acceso:** no se dispone de los archivos originales de configuración (`namelist.wps`, `namelist.input`, scripts de SMOKE/MCIP/ICON/BCON/CCTM), bitácoras de ejecución ni archivos NetCDF numéricos generados por la autora. Toda afirmación sobre propiedades numéricas se restringe estrictamente a lo observable en el texto y las figuras.

---

## 1. Contexto, objetivos y alcance (§3.1)

- **Problema científico abordado:** ausencia previa en Paraguay de sistemas numéricos integrados de transporte fotoquímico para estudiar la formación, transporte y dispersión del material particulado fino ($\text{MP}_{2.5}$) en la ciudad de Asunción, en un contexto de parque automotor antiguo predominantemente diésel y carencia de inventarios nacionales de emisiones aptos para modelación fotoquímica (Resumen, p. `v` / 7 PDF; Caps. 1–2, pp. 1–6 / 16–21 PDF).
- **Motivación y antecedentes paraguayos citados (Cap. 2, pp. 4–6 / 19–21 PDF):**
  - Importaciones de combustibles derivadas del petróleo (62,6 % según Compendio Estadístico Ambiental 2017) y vehículos usados de ~10 años; atribución de 45,2 % de emisiones urbanas de $\text{MP}_{2.5}$ al transporte vehicular (Centro Mario Molina Chile, 2018).
  - Campañas de monitoreo del Centro Mario Molina Chile en Asunción (2010 y 2014).
  - Marco normativo nacional: Ley N° 5211/2014 de Calidad del Aire, Resolución SEAM/MADES N° 259/2015, Resolución MADES N° 78/2018 (fuentes móviles) y Decreto N° 1269/2019.
  - Antecedente local de uso de WRF-ARW: Rincón et al. (2018) sobre irradiancia solar superficial en Paraguay.
  - Red de monitoreo continuo FIUNA–CONACYT (`PINV15-658`, 11 estaciones desde el 18/04/2019; §5.1, pp. 61–65 / 76–80 PDF).
- **Objetivo general (§3.1, p. 7 / 22 PDF):** *«Realizar un estudio de la concentración del material particulado simulado a través de un modelo de transporte fotoquímico para analizar la contaminación atmosférica producida por la dispersión en la ciudad de Asunción para un periodo de tiempo específico.»*
- **Objetivos específicos (§3.2, p. 7 / 22 PDF):**
  1. Clasificar y analizar la información disponible de emisiones atmosféricas y variables meteorológicas procedentes de estaciones de medición para Asunción.
  2. Evaluar la calidad y pertinencia de la información disponible para la modelación fotoquímica mediante la generación de archivos de modelación atmosférica y de estimación de emisiones de fuentes.
  3. Modelar la dispersión atmosférica del material particulado sobre Asunción.
  4. Analizar los resultados para estudiar la dinámica de los contaminantes generados.
- **Alcance geográfico y temporal (previsto vs. efectivamente representado):**
  - *Geográfico:* ciudad de Asunción y área metropolitana/región circundante en dos dominios anidados (5 km y 1 km) centrados en Asunción (pp. 66–67, 96–97 / 81–82, 111–112 PDF).
  - *Temporal — coexistencia de ventanas distintas por componente:*
    - Red FIUNA: 12 meses continuos (18/04/2019 a fin de marzo/abril 2020; §§5.1.2 y 6.4, pp. 64–65, 102–104 / 79–80, 117–119 PDF).
    - WRF: el §5.2 (p. 66 / 81 PDF) menciona «todo el mes de julio»; el §6.3 (p. 97 / 112 PDF) afirma simulaciones «del 01 de Julio de 2019 al 01 de Julio de 2020»; pero las figuras efectivamente mostradas (Figs. 40–48, pp. 98–101 / 113–116 PDF) cubren **seis meses: julio a diciembre de 2019**.
    - CAMS–SMOKE: se preprocesaron 6 meses (julio–diciembre de 2019; §5.3.2, pp. 72–73 / 87–88 PDF), mientras las salidas mostradas de SMOKE cubren **julio de 2019** (Figs. 25–38 y Anexos, pp. 89–96, 112–114 / 104–111, 127–129 PDF).
    - CMAQ–CCTM: salidas mostradas exclusivamente para los **primeros 4 días de julio de 2019** (`20190701`–`20190704` en Fig. 24; y archivo de un día `20190702` en Figs. 16–23; pp. 81–86 / 96–101 PDF).
- **Productos alcanzados respecto de sus propios objetivos:** se instaló y puso en marcha por primera vez en Paraguay la cadena integrada WRF–SMOKE–CMAQ, se elaboró un flujo funcional de preprocesamiento NCO para CAMS-GLOB-ANT hacia SMOKE, se obtuvieron salidas meteorológicas mensuales (WRF), emisiones horarias grilladas por sector (SMOKE) y archivos de salida NetCDF del módulo CCTM (CMAQ) para 4 días de julio de 2019; no obstante, la autora reconoce explícitamente que la simulación de $\text{MP}_{2.5}$ de CMAQ en la Fig. 24 presentó ausencia de señal sobre el área de estudio (pp. 86–87 / 101–102 PDF) y que el cotejo con las observaciones FIUNA se limitó a análisis cualitativos separados.

---

## 2. Arquitectura de modelación atmosférica (§3.2)

### 2.1. Distinción entre arquitectura general (Cap. 4) e implementación específica (Caps. 5–6)
En la **Revisión de la Literatura** (§§4.13–4.15, pp. 22–60 / 37–75 PDF), la autora describe la arquitectura general de CMAQ, WRF y SMOKE apoyándose ampliamente en documentación de EPA/NCAR/CMAS y en Pérez Camaño (2004), mencionando módulos que **no se documentan como ejecutados** en el estudio (por ejemplo: **PinG** / *Plume-in-Grid* para fuentes puntuales, §4.13.4; **JPROC** con datos satelitales **TOMS**, §4.13.10; **Process Analysis IPR/IRR**, §4.13.11; visualización **RIP/NCL/VAPOR**, §4.14.7; **BEIS2/BEIS3** para emisiones biogénicas, §§4.15.1 y 5.3).

En la **implementación efectivamente documentada** (Caps. 5–6 y evidencia visual de ventanas de software en Figs. 16–48):

```text
[NCEP GDAS/FNL 0.25° (RDA ds083.3, GRIB2, ~40 GB)]
        │
        ▼
[WRF-ARW v4.1.5 (WPS -> real.exe -> wrf.exe, 2 dominios 5 km / 1 km, 33 niveles)]
        │                                       │
        ▼                                       ▼ (mapas mensuales Jul-Dic 2019, Figs. 40-48)
   [MCIP (CMAQ)]                         [Resultados meteorológicos WRF]
        │
        │   [CAMS-GLOB-ANT 0.1° (Jul-Dic 2019: transporte, residencial, industria)]
        │           │ (Sin CAMS-GLOB-BIO por incompatibilidad 0.25°x0.5° vs 0.1°)
        │           ▼
        │   [Preprocesamiento NCO (6 pasos, Tabla 5: ncks, ncwa, ncap2 -> NetCDF-3, lon 0-360)]
        │           │
        │           ▼
        │   [SMOKE (plantilla edgar / Asu1K, perfiles predeterminados, bloques de 5 días)]
        │           │ (Salidas: agts_l.edgar.201907XX.5.Asu1K.<SECTOR>.ncf, Figs. 25-38)
        │           ▼
        │   [Interfaz emisiones -> CMAQ (texto menciona ECIP; en CMAQ v5.3.2 la lectura es directa/in-line)]
        │           │
        ├───────────┘
        │   [ICON / BCON (perfiles verticales predeterminados, §§5.5, 6.1 y Cap. 7)]
        ▼
[CMAQ v5.3.2 — CCTM (compilado con gcc; nombre real de archivo: cb6r3_ae6_aq; grilla 108x108)]
        │
        ▼
[Salidas NetCDF (CCTM_ACONC_..._20190702.nc; PM25_CMAQ_20190701..04.nc)]
        │
        ▼
[Visualización: Ncview 2.1.1 en @cluster.ing.una.py (Figs. 16-23) y VERDI (Figs. 24-38, Anexos)]
```

### 2.2. Versiones y discrepancias documentales internas
- **WRF:** `WRF-ARW v4.1.5` (confirmado en texto pp. 66, 68, 96 / 81, 83, 111 PDF; Tabla 4 y encabezados de Figs. 40–48).
- **SMOKE:** el texto teórico (§5.3, p. 70 / 85 PDF) afirma «La versión actual de SMOKE es la versión 2.5» (frase procedente de documentación antigua del manual), **sin especificar qué versión fue realmente compilada/ejecutada** en el clúster DMH/FIUNA.
- **CMAQ:** `CMAQ_v5.3.2` (confirmado en texto §5.4 p. 76 / 91 PDF y en el nombre de archivo de las ventanas Ncview Figs. 16–23: `CCTM_ACONC_v532_cb6r3_ae6_aq_gcc_ASUNCION_20190702.nc`).
- **Módulo ECIP:** el texto (§§4.13.8 y 5.4, pp. 51, 76–77 / 66, 91–92 PDF) describe a **ECIP** como puente entre SMOKE y CMAQ (terminología heredada de CMAQ antiguo vía Pérez Camaño, 2004); en CMAQ v5.3.2 no existe un preprocesador separado ECIP y el CCTM lee directamente archivos de emisión NetCDF/I/O API generados por SMOKE. No existen salidas ni logs de ECIP en la tesis.
- **Condiciones iniciales y de contorno (ICON/BCON):** en §6.1 (p. 80–81 / 95–96 PDF) y *Consideraciones presentes y futuras* (p. 111 / 126 PDF), se indica que cuando no se dispone de información se utilizan perfiles verticales predefinidos o valores cercanos a cero; en Cap. 7 (p. 108 / 123 PDF) se indica además el uso de perfiles/condiciones predeterminados en SMOKE ante la falta de perfiles nacionales. No se documenta si el dominio interior (1 km) recibió BCON de una simulación previa del dominio exterior (5 km) o perfiles predefinidos directamente.

---

## 3. Configuración meteorológica (WRF y GDAS/FNL) (§3.3)

### 3.1. Configuración documentada de WRF-ARW v4.1.5
Extraída de §5.2 (pp. 66–69 / 81–84 PDF), Figura 13 (p. 67 / 82 PDF), **Tabla 4** (p. 68 / 83 PDF) y §6.3 / Figs. 39–48 (pp. 96–101 / 111–116 PDF):

| Parámetro | Valor documentado en la tesis | Localizador | Observación técnica |
|---|---|---|---|
| Versión | WRF-ARW v4.1.5 | pp. 66, 68, 96 (81, 83, 111 PDF); Tabla 4; Figs. 40–48 | Consistente en texto y figuras. |
| Dominios y anidamiento | 2 dominios anidados, relación 1:5; exterior («dominio 2»): 110×110 celdas, 5 km; interior («dominio 1»): 111×111 celdas, 1 km, centrado en Asunción | pp. 66–67, 96 (81–82, 111 PDF); Figs. 13 y 39 | Nomenclatura d1/d2 invertida respecto al estándar WRF (en WRF `d01` es el exterior y `d02` el interior). Pie de Fig. 13 escribe erróneamente «5 km²» y «1 km²» en vez de 5 km y 1 km. |
| Proyección cartográfica | Lambert | Tabla 4, p. 68 (83 PDF) | Sin parámetros explícitos (`truelat1/2`, `stand_lon`, `ref_lat/lon`). |
| Paso temporal (`Time Step`) | 60 (unidades no especificadas; usualmente segundos en dominio padre) | Tabla 4, p. 68 (83 PDF) | No se documenta si corresponde al dominio exterior (5 km) ni la razón de paso temporal para 1 km. |
| Niveles verticales | 33 niveles verticales (coordenadas sigma en presión) | Tabla 4, pp. 68–69 (83–84 PDF) | No se documenta el tope de presión (`p_top_requested`) ni los niveles `eta`. |
| Microfísica (`mp_physics`) | WRF Single-Moment (WSM) 3-class simple ice scheme | Tabla 4, p. 68 (83 PDF) | — |
| Radiación onda larga (`ra_lw_physics`) | RRTM scheme | Tabla 4, p. 68 (83 PDF) | — |
| Radiación onda corta (`ra_sw_physics`) | Dudhia scheme | Tabla 4, p. 68 (83 PDF) | — |
| Capa superficial (`sf_sfclay_physics`) | Monin-Obukhov Similarity scheme | Tabla 4, p. 68 (83 PDF) | — |
| Superficie terrestre (`sf_surface_physics`) | Noah Land-Surface Model | Tabla 4, p. 68 (83 PDF) | — |
| Capa límite planetaria (`bl_pbl_physics`) | YSU scheme | Tabla 4, p. 68 (83 PDF) | — |
| Cúmulos (`cu_physics`) | Kain-Fritsch (new Eta) scheme | Tabla 4, p. 68 (83 PDF) | No se aclara si se desactivó en el dominio de 1 km (escala convectiva resuelta). |
| Física urbana (`sf_urban_physics`) | Single-layer, UCM | Tabla 4, p. 68 (83 PDF) | Esquema urbano monocapa activado. |
| Fuente meteorológica externa | NCEP GDAS/FNL 0.25° (`https://rda.ucar.edu/datasets/ds083.3/`), ~40 GB descargados | pp. 66–67 (81–82 PDF); encabezados Figs. 40–48 | Texto los llama alternativamente «reanálisis de NCEP» y «pronósticos del Modelo Global GFS (NCEP GDAS/FNL...)». |

### 3.2. Cotejo con documentación primaria de NCAR GDEX `d083003` (`ds083.3`)
La consulta directa a `https://gdex.k8s.ucar.edu/datasets/d083003/` (DOI `10.5065/D65Q4T4Z`, sucesor del antiguo enlace `rda.ucar.edu/datasets/ds083.3/`) documenta las siguientes características **del catálogo**:
- Nombre oficial: *NCEP GDAS/FNL 0.25 Degree Global Tropospheric Analyses and Forecast Grids*.
- Resolución: `0.25° × 0.25°` (`1440 × 721`), formato WMO GRIB2, preparada operacionalmente cada **6 horas** desde el sistema GDAS (con el mismo modelo del GFS, pero preparada aproximadamente **una hora después** de la inicialización del GFS para asimilar más observaciones GTS y de otras fuentes).
- Cobertura vertical y temporal: superficie, **26 niveles de presión** obligatorios (y otros) de `1000` a `10 hPa`, capa límite, capas sigma y tropopausa; serie desde `2015-07-08` hasta fecha casi actual, actualizada diariamente (**«It is not maintained in real-time»**).
- **Distinción entre catálogo y archivos usados en la tesis:** aunque el catálogo `d083003` contiene tanto análisis finales (FNL) como grillas de pronóstico corto por cada ciclo de 6 horas, **la tesis no identifica qué subconjunto de archivos descargó** (análisis `f00` solamente o también plazos de pronóstico `f03`/`f06`, ni qué ciclos de inicialización ni con qué frecuencia de actualización de contorno lateral), ni distingue entre análisis retrospectivo (FNL) y pronóstico operativo (GFS). En consecuencia, el catálogo acredita el tipo de producto global disponible, pero **no permite saber qué ciclos o plazos concretos alimentaron a WRF** sin inspeccionar los archivos GRIB2/namelists originales.

### 3.3. Resultados meteorológicos y observaciones (Figs. 39–48)
- **Períodos:** §5.2 habla de «todo el mes de julio»; §6.3 afirma simulaciones «del 01 de Julio de 2019 al 01 de Julio de 2020»; las figuras muestran **promedios mensuales de 6 meses (julio–diciembre de 2019)** a 1 km (`-25.95°` a `-25.05°` lat., `-57.90°` a `-56.80°` lon., cubriendo desde Benjamín Aceval/Emboscada hasta Carapeguá/Paraguarí):
  - **Humedad relativa a 2 m (%)** (Figs. 40–42, p. 98 / 113 PDF): encabezados `01-JULIO`–`31-JULIO`, `01-AGOSTO`–`30-AGOSTO` [sic], `01-SETIEMBRE`–`30-SETIEMBRE`, `01-OCTUBRE`–`31-OCTUBRE`, `01-NOVIEMBRE`–`30-NOVIEMBRE`, `01-DICIEMBRE`–`31-DICIEMBRE-2019`.
  - **Presión atmosférica (hPa)** (Figs. 43–45, pp. 99–100 / 114–115 PDF): ~1017,3–1017,9 hPa en julio, ~1017,8–1018,4 en agosto, ~1012,7–1013,7 en septiembre, ~1010,3–1011,3 en octubre, ~1007,8–1009,0 en noviembre y ~1009,0–1010,1 en diciembre. *(Nota editorial en la tesis: p. 99 refiere «figura 40» cuando describe la caída a ~1009 hPa, debiendo referir a la Fig. 45).*
  - **Temperatura promedio a 2 m (°C)** (Figs. 46–48, p. 101 / 116 PDF): ~18–22 °C en julio (escala `-20` a `40 °C`), ascendiendo en noviembre–diciembre hacia ~28–32 °C en el mapa (la prosa en p. 100 afirma «sobrepasaba los 35 °C en promedio», valor superior a lo observable en la barra de colores de la Fig. 48).
- **Ausencias verificadas en resultados WRF:** no se presentan campos de **velocidad ni dirección del viento**, **altura de capa límite (PBLH)** ni **precipitación**, ni **ninguna comparación cuantitativa o gráfica** entre las salidas de WRF y estaciones meteorológicas de la DMH o sensores meteorológicos de la red FIUNA.
- **Detalle visual sobre Figura 39 (p. 97 / 112 PDF):** su pie afirma «Las marcas representan las estaciones de medición», pero visualmente la imagen es una copia recortada del recuadro satelital de los dominios de la Figura 13 (con solo los marcadores amarillos de las esquinas/bordes de las mallas WRF y el pin central `1`).

---

## 4. Inventarios y procesamiento de emisiones (CAMS y SMOKE) (§3.4)

- **Decisión de inventario y justificación documentada (§5.3.2, pp. 71–72 / 86–87 PDF; Cap. 7, pp. 107–108 / 122–123 PDF):** se descartó el Inventario Nacional de Paraguay (INGEI, basado en directrices IPCC 2006 desde 2017) porque se enfoca primordialmente en gases de efecto invernadero, usa factores por defecto y carece de resolución espacial/temporal y especiación química exigidas por SMOKE. Se adoptó la base global **CAMS** (*Copernicus Atmosphere Monitoring Service*, citando Granier et al., 2019, versión abril 2019) a través de la iniciativa GEIA.
- **CAMS-GLOB-ANT vs. CAMS-GLOB-BIO:**
  - *Incluido:* **CAMS-GLOB-ANT** (emisiones mensuales antropogénicas a **0,1°** de resolución), seleccionando tres sectores prioritarios para Asunción: **transporte por carretera**, **residencial** e **industria** (pp. 71–72 / 86–87 PDF). Cobertura extraída: 6 meses (julio–diciembre de 2019, índices `0` a `5`, pp. 72–73 / 87–88 PDF).
  - *Omitido:* **CAMS-GLOB-BIO** (fuentes biogénicas) fue explícitamente **excluido** porque su resolución (`0,25° × 0,5°`) difería de la de CAMS-GLOB-ANT (`0,1°`) y compatibilizarlas implicaba tratamientos estadísticos/informáticos complejos (pp. 72, 87, 106–107 / 87, 102, 121–122 PDF). Tampoco se documenta inclusión de emisiones de incendios forestales/quemas de biomasa a campo abierto (p. ej. FINN/GFAS) ni fuentes puntuales locales de chimeneas (p. 80 / 95 PDF señala carencia de datos puntuales en Paraguay).
- **Preprocesamiento NCO (Tabla 5, p. 73 / 88 PDF, siguiendo a Pino Cortés, 2021):** seis pasos por sector y mes: (1) `ncks -O -d time,<idx>` para extraer el mes; (2) `ncwa -O -a time` para colapsar/eliminar la dimensión `time`; (3) `ncks -C -O -x -v time` para remover la variable `time`; (4) `ncks -O -3` para convertir a NetCDF-3; (5) `ncks -O -v <sector> --msa -d lon,0.,180. -d lon,-180.,0.` para reordenar longitudes (el ejemplo muestra `-v tro`); (6) `ncap2 -O -s 'where(lon < 0) lon=lon+360'` para reindexar longitudes a `[0°, 360°]` *(la col. 2 de la Tabla 5 escribe erróneamente `ncks` en el paso 6 y `fileSTEP6_out` como entrada en lugar de `fileSTEP5_out`)*.
- **Asignación espacial, temporal y especiación química en SMOKE:**
  - La autora declara explícitamente en el Cap. 7 (p. 108 / 123 PDF) que, al no existir perfiles nacionales de especiación, perfiles temporales ni sustitutos espaciales (*spatial surrogates*) propios de Paraguay, **se utilizaron los perfiles y condiciones predeterminados de SMOKE**.
  - Para la distribución modal de $\text{MP}_{2.5}$ se adoptó la condición predefinida de CMAQ: **0,999** en modo acumulación y **0,001** en modo Aitken (§5.6, pp. 77–78 / 92–93 PDF). Para COV en CB6 se mencionan especies representativas (`ETH`, `FORM`, `OLE`, `PAR`, `TOL`, `XYL`, p. 76 / 91 PDF).
- **Observación visual crítica de las salidas de SMOKE (Figs. 25–38 y Anexos, pp. 89–96, 112–114 / 104–111, 127–129 PDF):**
  - *Nombres de archivos visibles en VERDI (Figs. 34–38 y Anexos):* `agts_l.edgar.20190706.5.Asu1K.TRANSPORT.ncf` hasta `20190726.5` — confirman procesamiento sobre la grilla de 1 km (`Asu1K`) en **bloques de 5 días** (julio 6–11, 11–16, 16–21, 21–26 y 26–31 de 2019; en las leyendas de Figs. 34–38 la autora los etiqueta «día 1» a «día 5», pero cada gráfico cubre 5 días horarios!).
  - *Unidades:* `g/s` por celda (tasa de emisión, no concentración).
  - *Estructura espacial:* los mapas en `Asu1K` (grilla `108×108`) exhiben **bloques cuadrados gruesos (~10×10 celdas de 1 km)**, reflejando la resolución nativa de `0,1°` de CAMS-GLOB-ANT proyectada sobre la malla de 1 km sin sustitutos espaciales de alta resolución (como red vial o densidad poblacional).
  - *Discrepancia cuantitativa observada en sector residencial vs. transporte:* las Figs. 25–27 (**transporte**, POC) alcanzan máximos de **`9,43×10⁻³` a `9,55×10⁻³ g/s`** sobre Asunción; las Figs. 34–38 y Anexos (**transporte**, PEC) muestran promedios horarios de hasta `~9,5×10⁻⁴ g/s` y máximos en mapa de `1,24×10⁻²` a `1,39×10⁻² g/s`; las Figs. 31–33 (**industria**, POC) alcanzan `1,38×10⁻³ g/s` concentrados en un único bloque `0,1°` al oeste (zona de Clorinda, Argentina); en cambio, las Figs. 28–30 (**residencial**, POC) muestran una escala de **`8,95×10⁻⁸` a `4,26×10⁻⁷ g/s`** (**cuatro órdenes de magnitud inferiores** a transporte), pese a que el texto (p. 90 / 105 PDF) interpreta visualmente los colores cálidos (amarillo/verde de la escala autoajustada) como «emisiones mucho más elevadas de POC» en el sector residencial.

---

## 5. Resultados químicos (CMAQ–CCTM y examen visual de la Figura 24) (§3.5)

### 5.1. Configuración documentada vs. observada en salidas
- **Versión:** `CMAQ v5.3.2` (texto p. 76 / 91 PDF y nombres de archivo `CCTM_ACONC_v532_...` en Figs. 16–23).
- **Mecanismo químico y módulo de aerosoles:** el texto (§5.6 p. 77 / 92 PDF y §6.1 p. 80 / 95 PDF) declara haber configurado **CB06 en su revisión 5 (`CB06r5`)**. Sin embargo, el examen visual directo de la barra de título de las 8 capturas de Ncview (Figs. 16–23, pp. 81–85 / 96–100 PDF) muestra el archivo **`CCTM_ACONC_v532_cb6r3_ae6_aq_gcc_ASUNCION_20190702.nc`**, lo que demuestra que el binario ejecutado para ese archivo corresponde a **`cb6r3_ae6_aq`** (Carbon Bond 6 **revisión 3**, módulo de aerosoles **AE6**, química acuosa `aq`, compilado con `gcc`).
- **Especies y modos de aerosol (Tabla 6, pp. 78–79 / 93–94 PDF):** lista 26 variables de aerosol de CMAQ (sulfato, amonio, nitrato, orgánico secundario antropogénico y biogénico, orgánico primario, carbono elemental, masa antropogénica no especificada, masa gruesa antropogénica/marina/suelo, número y área superficial por modo, y agua en aerosol) en 3 modos lognormales: Aitken (`I`), acumulación (`J`) y grueso (`COR`). *(Nota conceptual en la tesis: en §5.6 p. 78 y §6.1 pp. 80–81, la autora llama reiteradamente «modo grueso» al modo `Accumulation` y «modo fino» al modo `Aitken`, aunque en §4.13.5 p. 31 había señalado correctamente que tanto Aitken como Accumulation conforman las partículas finas $\text{MP}_{2.5}$ y el tercer modo corresponde a las gruesas).*
- **Soporte espacial y temporal visible en Ncview (Figs. 16–23):**
  - Archivo único mostrado en las 8 figuras: `20190702` (2 de julio de 2019), `237` variables 3D, `TSTEP: 0..23` (24 pasos horarios), `ROW: 0..107` (108 filas), `COL: 0..107` (108 columnas).
  - **Magnitudes visibles en los ejes Y de las Figs. 16–21 (unidades `ug m-3`):**
    - Fig. 16 (`ASO4J`): `0,375–0,400 × 10⁻²⁰ µg/m³` ($\sim 4 \times 10^{-21}\ \mu\text{g/m}^3$).
    - Fig. 17 (pie dice «Masa de Sulfato en modo fino», pero el gráfico muestra **`ANH4J`**): `0,705–0,795 × 10⁻²¹ µg/m³`.
    - Fig. 18 (pie dice «Modo de acumulación de masa de amonio», pero el gráfico muestra **`ASO4I`**): `0,370–0,395 × 10⁻²⁰ µg/m³`. *(Imágenes de Figs. 17 y 18 intercambiadas respecto a sus pies).*
    - Fig. 19 (`ANH4I`): `0,70–0,76 × 10⁻²¹ µg/m³`.
    - Fig. 20 (`ANO3J`): `2,42–2,54 × 10⁻²¹ µg/m³`.
    - Fig. 21 (`ANO3I`): `2,40–2,535 × 10⁻²¹ µg/m³`.
    - Figs. 22–23 (`AH2OJ` y `AH2OI`): campo uniforme constante igual a **`1,80153×10⁻¹³ µg/m³`** (la autora en p. 84 / 99 PDF los describe como «concentración cero»).
  - **Interpretación técnica acotada:** todas las especies mostradas en Figs. 16–23 exhiben órdenes de magnitud entre $10^{-21}$ y $10^{-13}\ \mu\text{g/m}^3$, compatibles con pisos numéricos / perfiles mínimos por defecto y no con concentraciones ambientales realistas (del orden de $10^{-1}$ a $10^{1}\ \mu\text{g/m}^3$). No es posible determinar sin los scripts y archivos NetCDF si esto obedeció a desacople de archivos de emisión hacia CCTM, a especies no mapeadas entre SMOKE y `cb6r3_ae6_aq`, o a la inicialización de ICON/BCON.

### 5.2. Examen visual estricto de la Figura 24 (p. 86 impresa / p. 101 PDF)
Lo **exclusivamente observable** en la Figura 24 (inspeccionada a 240 DPI):
- **Estructura:** composición de **4 paneles cartográficos** (estilo VERDI) con límites administrativos/distritales del área de Asunción y entorno (eje horizontal `1` a `97+`, eje vertical `1` a `105+`, correspondiente a la grilla `108×108`).
- **Títulos y archivos de los 4 paneles:** todos titulados *«Concentración de MP2.5 con simulaciones usando CMAQ»*, con subtítulos de archivo:
  1. `[1]=PM25_CMAQ_20190701.nc` — sello temporal: **`julio 01, 2019 00:00:00 UTC`**
  2. `[2]=PM25_CMAQ_20190702.nc` — sello temporal: **`julio 02, 2019 00:00:00 UTC`**
  3. `[3]=PM25_CMAQ_20190703.nc` — sello temporal: **`julio 03, 2019 00:00:00 UTC`**
  4. `[4]=PM25_CMAQ_20190704.nc` — sello temporal: **`julio 04, 2019 00:00:00 UTC`**
- **Escala y contenido visual:** en los cuatro paneles, la unidad de la barra de color es `ug m-3`, **todas las etiquetas numéricas de la barra son `0,000E+00` (panel 1) o `0,000` (paneles 2–4)**, y toda el área del mapa se muestra en **gris uniforme** sin variación cromática ni valores distintos de cero discernibles sobre el dominio. *(El pie de la figura dice «Simulación de emisiones de MP2.5...», mientras los paneles titulan «Concentración de MP2.5...»)*.
- **Lo que el texto afirma sobre la Fig. 24 (pp. 85–87 / 100–102 PDF):** la propia autora reconoce *«la ausencia de información referente al material particulado en el área de estudio»* y plantea como hipótesis la ausencia de inventario nacional, el uso de perfiles predeterminados y la exclusión de emisiones biogénicas.
- **Evidencia sobre fechas, duración y continuidad horaria:** la figura acredita la existencia de cuatro archivos diarios (`PM25_CMAQ_20190701.nc` a `20190704.nc`) y muestra únicamente cuatro instantes (`00:00:00 UTC` de los días 1 a 4 de julio de 2019), mientras las Figs. 16–23 acreditan 24 pasos horarios (`TSTEP 0..23`) para el `20190702`. **No existe evidencia directa** en la tesis de continuidad horaria con valores no nulos en el resto de horas de esos 4 días ni de simulaciones CMAQ más allá del 4 de julio de 2019.
- **Información adicional necesaria para interpretar los campos subyacentes:** los archivos NetCDF `CCTM_ACONC_*` y `PM25_CMAQ_*.nc` (para verificar mínimos, máximos, valores `NaN`/cero y todas las 24 horas de los 4 días), la definición exacta de la fórmula de postprocesamiento (`combine` / suma de especies para `PM25`), los logs de ejecución de `CCTM` (para comprobar si leyó efectivamente las emisiones `agts_l` de SMOKE y qué unidades/especies recibió), y los scripts de `ICON`/`BCON`/`MCIP`.

---

## 6. Infraestructura y dificultades de implementación (§3.6)

### 6.1. Recursos efectivamente utilizados vs. requerimientos generales
- **Efectivamente utilizados (documentado en la tesis):**
  - Instalación y ejecución de **WRF-ARW v4.1.5**, **SMOKE** y **CMAQ v5.3.2** en el **clúster computacional de la Dirección de Meteorología e Hidrología (DMH)** de Paraguay (§5.4, p. 76 / 91 PDF; §6.3, pp. 96–97 / 111–112 PDF).
  - **Acceso remoto desde el clúster de la FIUNA** (`@cluster.ing.una.py`, visible en las ventanas de Ncview Figs. 16–23) para el procesamiento de datos y visualización de resultados (§5.4, p. 76 / 91 PDF).
  - Herramientas y software efectivamente evidenciados: **NCO** (`ncks`, `ncwa`, `ncap2`, Tabla 5), compilador **`gcc`** (nombre de binario CMAQ en Figs. 16–23), **NetCDF-3/NetCDF**, **Ncview 2.1.1** (Figs. 22–23), **VERDI** (Figs. 24–38 y Anexos), **R / OpenAir** (Figs. 11–12 y 50), y descarga de **~40 GB** de datos NCEP GDAS/FNL (`ds083.3`, p. 67 / 82 PDF).
  - Apoyo técnico multidisciplinario reconocido en *Agradecimientos* (p. `iv` / 6 PDF): Ing. Ever Barreto, Prof. Dr. Ernesto Pino Cortés (PUCV, Chile) e ingenieros Carlos Romero, Claudio Chávez y Juan González.
- **Requerimientos generales mencionados en *Consideraciones presentes y futuras* (pp. 109–111 / 124–126 PDF; no especificados como hardware propio de la DMH/FIUNA):** sistema Linux (`Linux2_x86_64`) multiprocesador, compilador Fortran (Intel, Portland Group o GNU), MPI (`mpich`, `openmpi` o `IntelMPI`, envoltura `mpif90`), NetCDF v3 o v4, I/O API, conocimiento de Fortran/C/C++/Perl/Java y volumen referencial de 1–10 GB por corrida corta o hasta 45 TB para simulaciones anuales completas de CMAQ.

### 6.2. Dificultades documentadas y significado en el contexto paraguayo
- **Dificultades técnicas reportadas:** (1) carencia de inventarios nacionales con especiación, perfiles temporales y sustitutos espaciales; (2) incompatibilidad de resolución entre CAMS-GLOB-ANT (`0,1°`) y CAMS-GLOB-BIO (`0,25° × 0,5°`); (3) adaptaciones de formato, atributos de tiempo, NetCDF-3 y convención de longitud (`-180..180` a `0..360`) mediante NCO; (4) ausencia de datos locales de fuentes puntuales/chimeneas e IC/BC químicas; (5) alta demanda computacional y curva de aprendizaje en programación Linux/Fortran/NetCDF.
- **Significado en el contexto paraguayo:** constituye una primera experiencia institucional pionera de instalación, compilación y acoplamiento operativo de la cadena WRF–SMOKE–CMAQ en infraestructura pública nacional (DMH + FIUNA), con formación inicial de capital humano y documentación de los cuellos de botella estructurales del país en datos de entrada.

---

## 7. Observaciones atmosféricas y comparación con la red FIUNA (§3.7)

- **Variables, emplazamientos y períodos presentados:**
  - La red FIUNA (`PINV15-658`) comprende 11 estaciones con sensores Alphasense OPC-N2 ($\text{MP}_{10}$, $\text{MP}_{2.5}$, temperatura, humedad relativa y presión atmosférica; muestreo cada 5 min; §§5.1–5.1.2, pp. 61–65 / 76–80 PDF; Figs. 9–10).
  - Figuras observacionales incluidas:
    - **Figs. 11 y 12** (p. 65 / 80 PDF): perfiles horarios por día de la semana (`OpenAir`) de $\text{MP}_{2.5}$, $\text{MP}_{10}$, temperatura y humedad en la **Estación 7** (mayo–dic. 2019 y ene–abr. 2020).
    - **Fig. 49** (p. 103 / 118 PDF): mapa interpolado de media anual (abril 2019 – abril 2020). *Error de pie detectado visualmente:* el pie indica «concentraciones de **MP10**», pero el mapa insertado titula **`MAPA DE MP 2,5 - MEDIA ANUAL ABRIL 2019-ABRIL 2020`** (`8,91–11,65 µg/m³`).
    - **Fig. 50** (p. 104 / 119 PDF): gráfico `timeVariation` (`OpenAir`) de la **Estación 9 (MADES)** en 2019 (ciclo horario, mensual —visible de abril a octubre— y semanal).
  - **Tabla 3** (p. 64 / 79 PDF): reproduce fielmente los límites de $\text{MP}_{2.5}$ ($15$ anual / $30\ \mu\text{g/m}^3$ 24 h) y $\text{MP}_{10}$ ($150\ \mu\text{g/m}^3$ 24 h) de la Resolución SEAM 259/15.
  - **Episodios descritos en texto (§6.4, pp. 102–105 / 117–120 PDF):** superaciones de $30\ \mu\text{g/m}^3$ en 24 h de $\text{MP}_{2.5}$ en agosto de 2019 (asociadas a 4.392 focos de incendio en el Chaco Paraguayo según INPE/CPTEC), septiembre–octubre de 2019 (especialmente Estaciones N° 9 MADES, N° 4 —descrita aquí como Félix Bogado y Gral. Santos, aunque en el mapa Fig. 9 N° 4 es Perón y Argaña— y N° 11 Cerrito), y enero–abril de 2020 (Estación N° 1 Mcal. López y Campus UNA); y afirmación explícita de que **$\text{MP}_{10}$ no superó la norma de 24 h ningún día en los 12 meses** (p. 103 / 118 PDF).
- **Naturaleza de las comparaciones con los modelos (WRF, SMOKE, CMAQ):**
  - Aunque el Resumen (p. `v` / 7 PDF) y la Introducción (p. 3 / 18 PDF) anuncian una comparación o evaluación estadística de las concentraciones simuladas por CMAQ con las mediciones de la red FIUNA, **no existe ningún cotejo cuantitativo ni gráfico pareado por estación u hora** entre CMAQ (ni WRF) y la red FIUNA (ningún cálculo de sesgo, RMSE, MAE, correlación ni superposición temporal).
  - Las únicas vinculaciones presentadas son **asociaciones cualitativas generales** entre secciones separadas: (i) relación entre menor presión / mayor temperatura mensual modelada por WRF en septiembre–diciembre de 2019 (Fig. 44) y la posibilidad de dispersión de humo desde el Chaco (p. 102 / 117 PDF, condicionada explícitamente a «si otras variables como velocidad y dirección del viento hubieran sido también propicias»); (ii) semejanza cualitativa general entre la variabilidad temporal de SMOKE (transporte/residencial) y el patrón laboral vs. fin de semana observado en FIUNA (pp. 104, 108 / 119, 123 PDF); y (iii) relación inversa diurna entre $\text{MP}$ y temperatura / directa con humedad relativa en las propias observaciones de Estación 9 (Fig. 50, p. 103 / 118 PDF).
- **Conclusiones directamente sustentadas vs. dependientes de información adicional:** están sustentadas la existencia de variabilidad horaria/semanal/estacional en las observaciones FIUNA (Estaciones 7 y 9) y la ocurrencia de episodios de $\text{MP}_{2.5}$ en agosto–octubre de 2019 y enero–abril de 2020; en cambio, la validación de las concentraciones de CMAQ, la precisión meteorológica de WRF y la cuantificación del aporte relativo de tráfico vs. incendios requieren cotejos pareados inexistentes en la tesis.

---

## 8. Contribución científica de la investigación y síntesis de incertidumbres (§3.8)

### 8.1. Contribuciones científicas y técnicas
1. **Primera implementación en Paraguay de la cadena acoplada WRF–SMOKE–CMAQ:** demuestra la factibilidad técnica de instalar, compilar y ejecutar en infraestructura local (DMH + acceso remoto desde el clúster FIUNA) un sistema Euleriano fotoquímico de última generación a resoluciones anidadas de 5 km y 1 km sobre Asunción.
2. **Flujo reproducible de adaptación de inventarios globales (CAMS-GLOB-ANT → SMOKE):** documenta un procedimiento concreto en 6 pasos con NCO (Tabla 5) para suplir la ausencia de un inventario nacional compatible con modelación fotoquímica.
3. **Diagnóstico explícito de los requisitos e insumos faltantes en Paraguay:** identifica con claridad las brechas estructurales críticas para futuras aplicaciones de CTM en el país —inventario urbano de alta resolución (tráfico, fuentes puntuales, usos del suelo), integración de fuentes biogénicas y de incendios, perfiles locales de especiación y asignación temporal, condiciones iniciales y de contorno químicas y capacidades de cómputo/personal especializado.
4. **Aporte complementario sobre observaciones locales:** presenta perfiles horarios/semanales de la red FIUNA (Estaciones 7 y 9) y documenta el comportamiento estacional de episodios de $\text{MP}_{2.5}$ durante 2019–2020.

### 8.2. Incertidumbres y limitaciones con evidencia directa (pertinentes para nuestra tesis)
1. **Ausencia de señal interpretable de $\text{MP}_{2.5}$ en CMAQ (Fig. 24) y magnitudes de $10^{-21}$–$10^{-13}\ \mu\text{g/m}^3$ en especies individuales (Figs. 16–23):** impide extraer estimaciones válidas de concentración simulada, error o sesgo de CMAQ sobre Asunción.
2. **Desacople temporal entre componentes:** WRF reportado en promedios mensuales (jul–dic 2019; 1 año mencionado en texto), SMOKE ilustrado para julio de 2019 en bloques de 5 días y CMAQ limitado a 4 días (`01–04/07/2019`).
3. **Resolución efectiva de emisiones y omisión de fuentes clave:** CAMS-GLOB-ANT (`0,1°` ≈ 10 km) proyectado a 1 km con bloques gruesos y perfiles predeterminados, sin emisiones biogénicas (`CAMS-GLOB-BIO`) ni inventarios de quemas de biomasa/incendios.
4. **Ausencia de verificación meteorológica y química pareada:** sin validación cuantitativa de WRF (ni reporte de viento o PBLH) ni de CMAQ frente a la red FIUNA.
5. **Indeterminación sobre ciclos GDAS/FNL:** la tesis usa indiferentemente «reanálisis» y «pronósticos» al referirse a `ds083.3`, sin especificar qué ciclos ni plazos fueron descargados ni qué disponibilidad temporal previa correspondería a un escenario predictivo.
6. **Inconsistencias técnicas/documentales menores detectadas en el examen visual:** `cb6r3_ae6_aq` en los archivos CCTM frente a `CB06r5` en el texto; Figs. 17 y 18 intercambiadas; Fig. 49 rotulada `MP10` siendo `MP2,5`; sector residencial POC 4 órdenes de magnitud inferior a transporte pese a interpretación contraria en el texto; Fig. 39 sin marcadores reales de estaciones.
