# Informe de investigación bibliográfica independiente — U02

**Proyecto:** Tesis de Maestría en Ciencias de la Inteligencia Artificial (FIUNA) — *Caracterización de contaminantes atmosféricos y predicción horaria de material particulado fino mediante aprendizaje automático*.  
**Unidad de investigación:** U02 (`recaldeacosta2021eacmaq`, referencia `[86]` en el commit de referencia).  
**Obra primaria:** Nilda Carolina Recalde Acosta (2021). *Estudio de la dispersión atmosférica del material particulado a partir de un modelo de transporte fotoquímico para la ciudad de Asunción*. Tesis de Maestría en Química Ambiental, Facultad de Ciencias Químicas, Universidad Nacional de Asunción.  
**Modalidad:** Validación bibliográfica independiente. Las conclusiones de la primera lectura fueron fijadas previamente en [FASE1_INVESTIGACION_ORIGINAL.md](./FASE1_INVESTIGACION_ORIGINAL.md) antes de leer el manuscrito; no se consultaron los informes, matrices ni conclusiones de `CODEX/U02` ni registros posteriores.  
**Manuscrito auditado:** `/home/dbaez/tesis_maestria`, archivo `capitulos/03_estado_del_arte.tex` y entrada correspondiente de `bibliografia/referencias.bib` recuperados exclusivamente mediante `git show 6117edd08fab83b167950a050b02af9bdbd6dcbf:...`.

---

## 1. Identidad, procedencia y estado de los repositorios

### 1.1. Verificación del ejemplar primario y de la ficha institucional
- **Ejemplar local:** `/home/dbaez/biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf`
  - **Extensión:** 133 páginas PDF (`7,030,189` bytes; A4; PDF 1.5; Microsoft Word 2016; `CreationDate: Mon Dec 13 13:04:08 2021 -03`).
  - **SHA-256 verificado:** `47a68068a723d067a5608cf1cbb7ef699dc47ea5bb8735f1e84e21550fa41374` (**coincidencia exacta** con el SHA-256 esperado).
  - **Mapeo de páginas:** portadas sin numerar = págs. 1–2 PDF; preliminares `i`–`xiii` = págs. 3–15 PDF; texto principal, anexos y bibliografía `1`–`118` = págs. 16–133 PDF (`pág. PDF = pág. impresa + 15`).
- **Ficha institucional consultada:** `https://repositorio.conacyt.gov.py/handle/20.500.14066/3942?show=full`
  - **Coincidencias:** autora, orientador (`Rincón Rodríguez, Ángel Alberto`), título, institución, grado, fecha (`2021-12`), código CONACYT (`POSG17-105`) y resúmenes en español e inglés (verbatim respecto a pp. `v`–`vi` / 7–8 PDF).
  - **Diferencias registradas:** (1) `dc.format.extent` registra **`130 páginas`** frente a **133 páginas PDF** del ejemplar local (el ejemplar local conserva una hoja `i` «HOJA PARA FICHA DE APROBACIÓN» y una hoja `iii` en blanco con «Aprobado en fecha de xxxx de 2021», indicativo de versión exportada desde Word antes del escaneo de actas); (2) `dc.rights.accessRights` indica **`embargoedAccess`**, impidiendo acceder al archivo depositado en RI-CONACYT. Por ello **no se afirma identidad binaria** entre el ejemplar local y el depositado en el repositorio.
- **Documentación técnica externa consultada:** NCAR GDEX `d083003` (`https://gdex.k8s.ucar.edu/datasets/d083003/`, DOI `10.5065/D65Q4T4Z`, sucesor del enlace `rda.ucar.edu/datasets/ds083.3/` citado en p. 67 / 82 PDF).

### 1.2. Estado de repositorios y recuperación tras interrupción
- **`/home/dbaez/tesis_maestria`:** rama `main` sin modificaciones (en `b57903b`, con `main_anotado.pdf` sin seguimiento). No se cambió de rama ni se consultaron commits posteriores al de referencia `6117edd08fab83b167950a050b02af9bdbd6dcbf`.
- **`/home/dbaez/investigacion_tesis`:** rama activa **`infraestructura-colab`** (con `main` en otro worktree). No se cambió de rama, no se hicieron commits y no se accedió a `CODEX/U02`.
- **Recuperación tras corte de conectividad:** se preservaron íntegramente el texto extraído (`tesis_full.txt`), el índice de páginas (`page_index.txt`), las 54 imágenes PNG renderizadas (Tablas 4–6, Figuras 9–50, Fig. 24 a 240 DPI y Anexos) y las descargas de RI-CONACYT y NCAR GDEX; no fue necesario repetir lecturas ni renderizados.

---

## 2. Síntesis de la investigación independiente de la obra (Fase 1)

El desarrollo detallado con localizadores página por página se encuentra en [FASE1_INVESTIGACION_ORIGINAL.md](./FASE1_INVESTIGACION_ORIGINAL.md). Los hallazgos principales son:

### 2.1. Objetivos originales y contribución pionera en Paraguay
La tesis se planteó realizar un **diagnóstico preliminar** de la dispersión atmosférica de $\text{MP}_{2.5}$ sobre Asunción implementando por primera vez en Paraguay la cadena integrada **WRF–SMOKE–CMAQ** (Resumen, p. `v` / 7 PDF; §3.1–3.2, p. 7 / 22 PDF). Evaluada desde sus propios objetivos y circunstancias institucionales, sus contribuciones principales son:
1. **Primera instalación y ejecución nacional de WRF–SMOKE–CMAQ:** compilación y corrida en el clúster computacional de la Dirección de Meteorología e Hidrología (DMH) con procesamiento y visualización remotos desde el clúster de la FIUNA (`@cluster.ing.una.py`; §5.4, p. 76 / 91 PDF; §6.3, pp. 96–97 / 111–112 PDF; Figs. 16–23).
2. **Adaptación reproducible de emisiones globales CAMS-GLOB-ANT hacia SMOKE:** protocolo de 6 pasos con NCO (`ncks`, `ncwa`, `ncap2`; Tabla 5, p. 73 / 88 PDF, basado en Pino Cortés, 2021) ante la inexistencia de un inventario nacional apto para modelación fotoquímica.
3. **Diagnóstico explícito de brechas nacionales de insumos y capacidades:** documenta la falta de inventarios urbanos de alta resolución, perfiles locales de especiación y asignación temporal, fuentes puntuales, condiciones iniciales/de contorno químicas e integración de fuentes biogénicas y de incendios (Cap. 7 y *Consideraciones presentes y futuras*, pp. 106–111 / 121–126 PDF).
4. **Aporte descriptivo de la red FIUNA:** presenta perfiles horarios/semanales de las Estaciones 7 y 9 (Figs. 11–12 y 50) y documenta episodios de $\text{MP}_{2.5}$ en agosto–octubre de 2019 y enero–abril de 2020 (§6.4, pp. 102–105 / 117–120 PDF).

### 2.2. Reconstrucción técnica verificada (arquitectura, meteorología, emisiones y química)
- **Meteorología (WRF-ARW v4.1.5, Tabla 4, pp. 66–69 / 81–84 PDF; §6.3, pp. 96–101 / 111–116 PDF):**
  - Dos dominios anidados (1:5) en proyección Lambert con 33 niveles verticales sigma-presión y `Time Step = 60`: dominio exterior («dominio 2», 110×110 celdas a 5 km) y dominio interior («dominio 1», 111×111 celdas a 1 km centrado en Asunción).
  - Física: WSM3, RRTM, Dudhia, Monin-Obukhov, Noah LSM, YSU, Kain-Fritsch (new Eta) y UCM monocapa (`Single-layer, UCM`).
  - Forzamiento: NCEP GDAS/FNL 0,25° (`ds083.3` / GDEX `d083003`, ~40 GB). El texto alterna entre «reanálisis» y «pronósticos del Modelo Global GFS (NCEP GDAS/FNL...)» sin precisar qué ciclos ni plazos (`f00` análisis vs. pronóstico) se descargaron. Según NCAR GDEX `d083003`, la colección archiva grillas operativas cada 6 h preparadas ~1 h después del GFS para asimilar más observaciones y no se mantiene en tiempo real.
  - Período: §5.2 (p. 66) menciona «todo el mes de julio»; §6.3 (p. 97) declara `01/07/2019–01/07/2020`; las Figs. 40–48 muestran promedios mensuales de **julio a diciembre de 2019** de HR a 2 m, presión atmosférica y temperatura a 2 m, sin viento, PBLH, precipitación ni validación cuantitativa frente a estaciones.
- **Emisiones (CAMS-GLOB-ANT → SMOKE, §5.3.2 y Tabla 5, pp. 71–73 / 86–88 PDF; §6.2, pp. 87–96 / 102–111 PDF; Anexos, pp. 112–114 / 127–129 PDF):**
  - Tres sectores de CAMS-GLOB-ANT (`0,1°`, Granier et al., 2019): transporte, residencial e industria (6 meses extraídos: jul–dic 2019; figuras mostradas en julio de 2019). Se omitió CAMS-GLOB-BIO por diferencia de resolución (`0,25°×0,5°` vs. `0,1°`), y no se incluyeron quemas de biomasa ni fuentes puntuales.
  - Se utilizaron perfiles predeterminados de SMOKE (Cap. 7, p. 108 / 123 PDF). Las salidas visibles (`agts_l.edgar.201907XX.5.Asu1K.TRANSPORT.ncf`, bloques de 5 días en julio de 2019, unidades `g/s`) muestran celdas cuadradas de ~0,1° proyectadas sobre la grilla `Asu1K` (`108×108`) sin sustitutos espaciales finos. Visualmente, el sector residencial POC (Figs. 28–30, máx. `4,26×10⁻⁷ g/s`) es cuatro órdenes de magnitud inferior al sector transporte (Figs. 25–27, máx. `9,55×10⁻³ g/s`), pese a que el texto (p. 90) lo interpreta como «mucho más elevado» por la escala autoajustada.
- **Química (CMAQ v5.3.2 – CCTM, §§5.4–5.6 y 6.1, pp. 75–87 / 90–102 PDF; Figs. 16–24):**
  - El texto declara el mecanismo `CB06r5`, pero la inspección visual de las ventanas Ncview (Figs. 16–23) revela el archivo **`CCTM_ACONC_v532_cb6r3_ae6_aq_gcc_ASUNCION_20190702.nc`** (`cb6r3_ae6_aq`, compilado con `gcc`, `237` variables 3D, `TSTEP 0..23`, grilla `108×108`).
  - Las especies de aerosol individuales en Figs. 16–21 (`ASO4J`, `ANH4J`, `ASO4I`, `ANH4I`, `ANO3J`, `ANO3I`, con Figs. 17 y 18 intercambiadas respecto a sus pies) presentan magnitudes de **$10^{-21}$ a $10^{-20}\ \mu\text{g/m}^3$**, y `AH2OJ`/`AH2OI` (Figs. 22–23) un valor uniforme de $1{,}80153\times 10^{-13}\ \mu\text{g/m}^3$ (descrito como «cero» por la autora).
  - **Examen visual de la Figura 24 (p. 86 / 101 PDF):** muestra cuatro paneles (`PM25_CMAQ_20190701.nc` a `20190704.nc`, sellos `00:00:00 UTC` de los días 1 a 4 de julio de 2019) en **gris uniforme sin variación espacial**, con todas las etiquetas de la barra de colores en **`0,000E+00` / `0,000` $\mu\text{g/m}^3$**, hecho reconocido por la autora como *«ausencia de información referente al material particulado en el área de estudio»* (p. 86).
  - No existe cotejo pareado cuantitativo entre CMAQ (ni WRF) y las observaciones de la red FIUNA (§6.4).

---

## 3. Segunda fase — Auditoría del estado del arte (commit `6117edd`)

Se examinaron todas las apariciones de `recaldeacosta2021eacmaq` (`[86]`) en `capitulos/03_estado_del_arte.tex` (línea **38** en §3.2, síntesis vecina en línea **52** de §3.2 y línea **135** en §3.5) y su registro en `bibliografia/referencias.bib` (líneas **816–822**). No figura en las Tablas 3.1 ni 3.2.

### 3.1. Resumen cuantitativo de los 12 ítems auditados
*(Detalle completo en [AFIRMACIONES_AUDITADAS.tsv](./AFIRMACIONES_AUDITADAS.tsv)).*

| Categoría de dictamen | Cantidad | Identificadores |
|---|---:|---|
| **Confirmada.** | 5 | `U02-A01`, `U02-A04`, `U02-A05`, `U02-A07`, `U02-B01` |
| **Confirmada con necesidad de precisar su alcance.** | 3 | `U02-A02`, `U02-A03`, `U02-A06` |
| **Interpretación propia sustentada.** | 4 | `U02-A08`, `U02-A09`, `U02-A10`, `U02-A11` |
| **Interpretación insuficientemente sustentada.** | 0 | — |
| **Error de atribución o contenido.** | 0 | — |
| **Pendiente por falta de evidencia.** | 0 | — |
| **Total** | **12** | 11 afirmaciones/bloques textuales + 1 entrada `.bib` |

### 3.2. Valoración crítica del tratamiento actual en el manuscrito

El párrafo dedicado a Recalde Acosta (2021) en la Sección 3.2 (l. 38) y su síntesis en la Sección 3.5 (l. 135) son **notablemente rigurosos, precisos y fieles a la evidencia documental**. No se detectaron errores de atribución ni afirmaciones insuficientemente sustentadas; todos los localizadores citados en la línea 38 (`tabla 4, pp. 66--69, §6.1, fig. 24, pp. 80--87 y cap. 7, pp. 106--108`) son exactos.

No obstante, la lectura independiente identifica **cuatro oportunidades concretas de refinamiento** (de precisión de alcance, encuadre respecto a objetivos originales y trazabilidad), ninguna de las cuales exige reestructurar la sección:

1. **Alcance temporal de la inicialización WRF vs. corrida fotoquímica (`U02-A02`, l. 38):** el manuscrito dice *«inicializados con campos globales NCEP GDAS/FNL para julio de 2019»*. Aunque §5.2 (p. 66) menciona «todo el mes de julio», la propia tesis reporta mapas mensuales de WRF de **julio a diciembre de 2019** (Figs. 40–48) y declara en §6.3 (p. 97) simulaciones WRF de un año (`01/07/2019–01/07/2020`), además de preprocesar 6 meses de CAMS-GLOB-ANT (jul–dic 2019). Precisar que el período común de la corrida fotoquímica y de los resultados SMOKE mostrados fue julio de 2019 —mientras WRF presentó salidas mensuales de julio a diciembre de 2019— evita subestimar la extensión del componente meteorológico.
2. **Alcance de «salidas parciales» en CMAQ y de los cuatro días en Fig. 24 (`U02-A03`, `U02-A06`, l. 38):** la formulación *«Aunque el módulo químico produjo salidas parciales, la figura de $\mathrm{PM}_{2{,}5}$ carece de una distribución espacial interpretable»* es prudente y veraz. Conviene preservar en nuestros registros internos (y opcionalmente matizar con sobriedad si se edita) que las salidas de especies individuales en Figs. 16–23 corresponden al día `20190702` en pisos numéricos de $10^{-21}$–$10^{-13}\ \mu\text{g/m}^3$ y que la Fig. 24 muestra cuatro instantes `00:00 UTC` (`01–04/07/2019`) con escala íntegramente en `0,000` $\mu\text{g/m}^3$, sin que puedan verificarse los valores numéricos de todas las horas sin los archivos NetCDF.
3. **Encuadre de la observación sobre GDAS/FNL y «pronósticos» (`U02-A08`, l. 38):** la afirmación *«Además, la mención de los archivos GDAS/FNL junto con «pronósticos» no identifica qué ciclo estuvo disponible antes de cada fecha»* está **sustentada** por el texto (§5.2, pp. 66–67) y por la documentación primaria de NCAR GDEX `d083003`. Sin embargo, la tesis de Recalde Acosta (2021) tenía un objetivo **diagnóstico retrospectivo** y no de pronóstico operativo ex ante. En futuras revisiones editoriales conviene asegurarse de que esa observación se lea claramente como una **delimitación para nuestra propia pregunta de pronóstico operativo** y no como una exigencia retrospectiva impropia sobre los objetivos de la autora.
4. **Priorización de contribuciones y metadato bibliográfico (`U02-A09`, `U02-A11`, `U02-B01`):** reconocer brevemente la contribución institucional/técnica concreta —primera implementación nacional de WRF–SMOKE–CMAQ en el clúster de la DMH con acceso desde FIUNA y protocolo NCO para adaptar CAMS-GLOB-ANT— y añadir el `url` institucional de RI-CONACYT (`https://repositorio.conacyt.gov.py/handle/20.500.14066/3942`) en `referencias.bib` fortalecería el equilibrio del antecedente paraguayo, manteniendo al mismo tiempo intactas las conclusiones científicas sobre lo que queda indeterminado.

---

## 4. Dictamen científico independiente

La representación de `recaldeacosta2021eacmaq` en `capitulos/03_estado_del_arte.tex` (commit `6117edd08fab83b167950a050b02af9bdbd6dcbf`) es **científicamente sólida, fiel a la fuente primaria y libre de errores de contenido o atribución**. Todos los hallazgos técnicos adicionales descubiertos durante la inspección visual de la tesis (`cb6r3_ae6_aq` vs. `CB06r5`, magnitudes de $10^{-21}\ \mu\text{g/m}^3$ en Figs. 16–21, intercambio de Figs. 17–18, escala residencial vs. transporte en SMOKE, pie erróneo de Fig. 49 y falta de validación meteorológica de WRF) deben conservarse en los **registros técnicos internos** (y servir de orientación para nuestra propia arquitectura WRF–CHIMERE), sin trasladarse como un inventario de deficiencias al texto del estado del arte. En una edición posterior autorizada, bastarían ajustes acotados para precisar el período de WRF frente al de CMAQ, resaltar la contribución técnica pionera en infraestructura nacional y explicitar el carácter diagnóstico retrospectivo de la tesis al introducir la salvedad sobre disponibilidad de ciclos GDAS/FNL.
