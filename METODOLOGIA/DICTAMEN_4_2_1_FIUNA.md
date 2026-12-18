# Dictamen científico y documental independiente — Propuesta de §4.2.1 (Observaciones superficiales de FIUNA)

**18 de diciembre de 2026 · Para discusión con el investigador.**  
**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_2_1_FIUNA.md` (`SHA-256` preservado, sin modificaciones).  
**Fuentes primarias y expedientes cotejados:** `Recalde et al. (2021)` (`Recalde2021_MonitoreoAsuncion.pdf`, pp. 1–6 PDF), `Recalde et al. (2026)` (*Data in Brief* 66, 112752, `Recalde2026.pdf`, pp. 1–16), `Recalde Acosta (2021)` (vía expediente verificado `U02`), consolidación y auditorías de `U01`, expedientes verificados `COBERTURA_RAW`, `REFERENCIA_TEMPORAL`, `ESTABILIDAD_INSTRUMENTAL_RAW`, `PROCESAMIENTO_INTERMEDIO`, `PROCESAMIENTO_FINAL` y `PRODUCTO_INTERMEDIO_PROPIO`, e inspección visual directa de `MAPA_ESTACIONES.pdf` y `mapa_estaciones_dominio.png`.

---

## 1. Valoración general

La propuesta de `§4.2.1` tiene una arquitectura adecuada (cinco párrafos continuos sin subsecciones adicionales, separación limpia entre descripción de la fuente en `§4.2.1` y diagnóstico/tratamiento en `§4.3`, elección acertada de la clasificación funcional de 2021 y exclusión justificada de la tabla de cobertura bruta y de una figura instrumental redundante). No obstante, la validación independiente identifica **dos errores comprobados en la prosa propuesta**, **siete discrepancias documentales o imprecisiones de atribución** que deben ajustarse antes de pasar al manuscrito, y **tres cuestiones acotadas que requieren información adicional**.

---

## 2. Clasificación crítica de hallazgos

### A. Errores comprobados en la propuesta de redacción

1. **E1 · Omisión de la humedad relativa entre las variables ausentes en los archivos originales de Cerrito (`PROPUESTA_4_2_1_FIUNA.md`, §2, l. 35 — Severidad: alta).**  
   El borrador afirma: *«En Cerrito se dispone de registros de material particulado, aunque los archivos originales carecen de observaciones válidas de temperatura y presión atmosférica»*, dando a entender que sí existen registros crudos de humedad relativa.  
   - **Evidencia:** En los CSV originales e intermedios de `Estacion11` (`Cerrito`, 2019–2021, `286.121` posiciones en retícula), **las tres variables del sensor ambiental `Libelium 9370-P` —temperatura, humedad relativa y presión atmosférica— carecen por completo de observaciones válidas (`0` valores válidos; `100 %` nulos)** (`ESTABILIDAD_INSTRUMENTAL_RAW/README.md`, l. 15; `PROCESAMIENTO_FINAL/README.md`, l. 55; `PROCESAMIENTO_FINAL/tablas/reconstrucciones_anuales.tsv`, ll. 23–31; `Recalde et al., 2026`, §7.4 Step 2, p. 9). El error proviene de extrapolar `REFERENCIA_TEMPORAL/INVENTARIO_Y_PROCEDENCIA.md` (l. 36), que solo evaluaba presión y temperatura.  
   - **Corrección:** Sustituir por *«carecen de observaciones válidas de temperatura, humedad relativa y presión atmosférica»* (conservando únicamente `ID`, fecha, hora, las tres fracciones de material particulado y el nivel de batería).

2. **E2 · Sobreafirmación metrológica sobre calibración y validación, y omisión de las reservas del mismo pasaje (`PROPUESTA_4_2_1_FIUNA.md`, §2, l. 29 — Severidad: media-alta).**  
   El borrador afirma: *«Los autores documentan la calibración de fábrica de los instrumentos y su validación previa a la puesta en servicio»*.  
   - **Evidencia:** En `Recalde et al. (2026, p. 15, Limitations)` los autores **no documentan** ningún protocolo, instrumento de referencia, certificado ni resultado cuantitativo de validación; únicamente **declaran** en una oración (*«are factory-calibrated and were validated before service»*) e inmediatamente advierten en el mismo punto que **su precisión pudo variar durante el intervalo de estudio** y que **el INTN no proveía certificación de calibración para estos instrumentos** (`ANTECEDENTES_INSTRUMENTALES.md`, l. 8).  
   - **Corrección:** Sustituir *«documentan»* por *«declaran»* e incorporar en la misma frase la advertencia explícita de los autores sobre la posible variación temporal de la precisión y la ausencia de certificación metrológica nacional o de registros publicados de recalibración periódica durante 2019–2021.

---

### B. Discrepancias documentales y precisiones de atribución

1. **D1 · Coordenadas de estaciones: discrepancia de `1,07 km` en Cerrito (y `~10 m` en estaciones 6 y 7) entre `Recalde et al. (2021)` y los metadatos WGS84 (`§3`, ll. 45–60).**  
   Al convertir las coordenadas oficiales `WGS 1984 UTM Zone 21S` impresas en `Recalde et al. (2021, Figs. 1 y 2, pp. 3 y 5 PDF)` a grados decimales WGS84 y compararlas con la tabla propuesta (`altitud_barometrica_estaciones.tsv` / `stations_master.csv` / `Map.ipynb`):
   - Las estaciones `1–5` y `8–10` coinciden al sexto decimal ($\le 0,05\text{ m}$).
   - Las estaciones `6` (`-57,603398°` vs. `-57,603299°`) y `7` (`-57,625259°` vs. `-57,625160°`) difieren en $0,000099^\circ$ de longitud ($\approx 10,0\text{ m}$).
   - **`Estación 11 (Cerrito)` difiere en `1.072,6 m` (`1,07 km`)**: `UTM (444448.6106, 7239054.0989)` equivale a **`-24,962842°, -57,550335°`** (distancias a `1–10`: `31,56–42,06 km`), frente a **`-24,954630°, -57,544753°`** en la tabla propuesta (distancias a `1–10`: `32,45–43,06 km`). El pie de la tabla no debe atribuir conjuntamente coordenadas y clasificación sin deslindar la fuente exacta de las coordenadas adoptadas.

2. **D2 · Presunta presencia de un archivo de metadatos de estaciones en el depósito Mendeley (`§2`, l. 33).**  
   El borrador afirma que el depósito contiene *«los metadatos de las estaciones»*. Aunque `Recalde et al. (2026, §4, p. 5)` menciona `Station_Metadata.csv`, dicho archivo **no figura** en ninguno de los manifiestos `SHA-256` verificados del depósito descomprimido (`PROCESAMIENTO_INTERMEDIO/tablas/rapido/insumos.tsv`, `PROCESAMIENTO_FINAL/tablas/insumos.tsv`), donde la georreferenciación publicada se recuperó desde `notebooks/Map.ipynb` (y en `REFERENCIA_TEMPORAL` desde `stations_master.csv` del repositorio experimental). Además, el depósito incluye la carpeta `figures/` (`Recalde et al., 2026`, §3, pp. 3–4). No debe certificarse en la memoria la existencia de `Station_Metadata.csv` sin verificar antes el ZIP original.

3. **D3 · Unidad y significado físico de la presión atmosférica (`§2`, l. 39; `§7.1`, l. 127).**  
   La discrepancia no es solo externa (valores `~1000` vs. Tabla 1), sino **interna al propio artículo `Recalde et al. (2026)`**: mientras las Tablas 1 y 2 (pp. 5–6) imprimen `Pa`, la especificación instrumental del `Libelium 9370-P` en **§7.2 (p. 7)** declara **`atmospheric pressure (±1 hPa accuracy)`**. Además, `REFERENCIA_TEMPORAL` ya demostró frente a `ERA5` (`sp`) y `DINAC` (`SLP`) que las series crudas (`medianas 996,0–1.002,2`, $N = 2.627.224$ lecturas válidas en `Estacion1–10`, con un único atípico `52.382,8` en `Estacion3`) registran **presión barométrica local en `hPa` sin reducir al nivel del mar**. Puede redactarse directamente en `§4.2.1` dejando constancia de la errata `Pa` de la Tabla 1 frente a `hPa` de `§7.2` y de la preservación de la escala numérica original.

4. **D4 · Denominaciones divergentes en toda la red, no solo en las estaciones 4 y 11 (`§3`, ll. 45–63; `§7.2`, l. 129).**  
   `Recalde et al. (2021, Fig. 1, p. 3 PDF)` denomina las estaciones urbanas por **intersecciones viales** (`1: Mcal. López y Campus UNA`; `2: Eusebio Ayala y Defensores del Chaco`; `3: Acceso Sur casi Defensores del Chaco`; `4: Juan Domingo Perón y Luis María Argaña`; `5: Mcal. López y San Martín`; `6: España y San Francisco`; `7: Cerro Corá y Brasil`; `8: Colón e Ygatimí`; `9: MADES-Background Ciudad`; `10: Transchaco y Dr. Semidei`; `11: Cerrito-Background Rural`), mientras que `Recalde Acosta (2021, p. 102)` llega a citar la 4 en prosa como *Félix Bogado y Gral. Santos*, y `stations_master.csv` emplea nombres de **barrios/hitos** (`Villa Morra`, `Barrio Jara`, `San Roque`, `Botánico`, `Primero de Marzo y Perón` y el topónimo erróneo `Chaco'i` para la 11). La propuesta acierta al descartar `Chaco'i` en favor de `Cerrito`, pero conviene presentar en la tabla **nombre corto + referencia vial original** para evitar ambigüedades en las 11 estaciones.

5. **D5 · Ausencia de `Estación 1` en 2019 y diferencia entre inicio institucional (`18/04/2019`) y primeras marcas de los archivos (`§2`, ll. 23 y 35; `§7.4`, l. 133).**  
   - En `estacion_anio.tsv` ya están verificadas las primeras marcas escritas de los 10 archivos de 2019: `01/04/2019 00:00` (`Estaciones 4, 9, 10`), `07/04/2019 07:50–11:30` (`Estaciones 3, 5, 6, 7, 8`), `13/04/2019 11:35` (`Estación 11`) y `17/04/2019 09:15` (`Estación 2`, víspera del `18/04/2019` declarado como inicio del año continuo en `Recalde et al., 2021` y `Recalde Acosta, 2021`).  
   - El texto de `§4.2.1` dice *«diez estaciones en 2019»* sin identificar cuál falta: debe explicitarse que **el archivo ausente en el depósito en 2019 corresponde a la `Estación 1 (Campus UNA)`** (cuya serie depositada inicia el `01/01/2020 00:00`, pese a que `Recalde et al., 2021`, p. 4 PDF analizó mediciones de las 11 estaciones en `abr. 2019–abr. 2020`).

6. **D6 · Organización real de `data/raw/` (32 CSV anuales sin encabezado) frente a `Recalde et al. (2026, §5)` y declaración explícita del insumo utilizado (`§2`, ll. 33–35).**  
   - `Recalde et al. (2026)` se contradice entre `§3` (p. 4, *«organized by monitoring year»*) y `§5` (p. 5, *«11 CSV files (Estation1.csv to Estation11.csv)»*). Conviene precisar que la estructura de **32 archivos CSV sin encabezado en tres carpetas anuales (`Datos 2019`, `Datos 2020`, `Datos 2021`)** corresponde a la organización efectiva verificada en el depósito v1.  
   - Debe añadirse explícitamente en `§4.2.1` que **la tesis utiliza únicamente los 32 archivos CSV originales (`data/raw/`) como fuente primaria**, reservando los archivos intermedio y final del depósito solo para contraste metodológico en `§4.3`.

7. **D7 · Adquisición, transmisión y ausencia de sello temporal de recepción (`§2`, l. 31).**  
   - Atribución: el búfer local no volátil (`FIFO` en tarjeta `SD`) y la sesión `TCP/4G` con confirmación `ACK` proceden exclusivamente de `Recalde et al. (2026, §§7.2–7.3, pp. 7–8)`, no de `Recalde et al. (2021)`.  
   - Precisión metodológica indispensable (prevista en `PROPUESTA_ESTRUCTURA_CAPITULO_4.md` para `4.2.1`): explicitar que **los archivos exportados solo conservan la marca del reloj de la estación (`DATE`, `HOUR`) y el identificador secuencial entero (`ID`), careciendo de hora de recepción en el servidor MySQL**, por lo que la marca histórica no acredita disponibilidad en tiempo real ante retrasos del búfer `FIFO`.

---

## 3. Evaluación puntual de los nueve ejes solicitados

| # | Eje evaluado | Estado en la propuesta y ajuste requerido |
|---:|---|---|
| **1** | **Origen, equipamiento y configuración** | **Correcto en lo esencial.** LME–FIUNA, `PINV15-658` (CONACYT; `Recalde 2026` p. 16 añade `PINV01-40`), `Libelium Smart Environment Pro` + `Alphasense OPC-N2` + `Libelium 9370-P`. *Sugerencia:* añadir los supuestos internos declarados del `OPC-N2` ($0,38\text{–}17\ \mu\text{m}$, $660\text{ nm}$, densidad constante $1,65\text{ g\,cm}^{-3}$ y caudal nominal $1,2\text{ L\,min}^{-1}$, gabinete `IP65` con cabezal pasivo) para enlazar con `§2.2`, evitando reproducir la errata «24 programmable size bins» de `Recalde (2026, p. 7)` (el `OPC-N2` estándar posee 16 canales). |
| **2** | **Coordenadas, denominaciones y clasificación** | **Clasificación acertada; coordenadas y nombres requieren ajuste (`D1`, `D4`).** Mantener clasificación funcional de 2021 (9 tráfico, 1 fondo urbano, 1 fondo rural) es óptimo dadas las inconsistencias internas de `Recalde (2026)` (que llama simultáneamente *urban background* y *semi-urban* a los 4 sitios céntricos `5–8` e incluye `Estacion9` en corredores metropolitanos). Conciliar la diferencia de `1,07 km` en `Cerrito` y combinar nombre de barrio + intersección vial de 2021. |
| **3** | **Variables registradas y unidades (presión)** | **Corregir `E1` (falta `HR` en Cerrito) e integrar `D3` (presión).** Explicitar el campo secuencial `ID`, la unidad `%` del nivel de batería y que la presión corresponde físicamente a `hPa` locales sin reducir al nivel del mar (`±1 hPa` en `§7.2` frente a la errata `Pa` de Tablas 1–2). Mantener excluida la variable inexistente *wind direction* mencionada por error en el *Abstract* de 2026. |
| **4** | **Calibración y validación** | **Corregir `E2`.** Cambiar *«documentan»* por *«declaran»* e incluir las dos reservas explícitas de `Recalde (2026, p. 15)`: posible variación de precisión en los tres años y falta de certificación por el INTN (sin evidencia de aplicación en los crudos 2019–2021 del ajuste remoto mensual mencionado posteriormente en `Carlés et al., 2024`). |
| **5** | **Frecuencias de adquisición y transmisión** | **Correcto (`5 min` / `30 min`), completar con `D7`.** Deslindar que el búfer `FIFO` en `SD` y `TCP/ACK` provienen de `Recalde (2026)` y declarar explícitamente la **ausencia de sello temporal de recepción** en los archivos publicados. |
| **6** | **Inicio documentado vs. primeras marcas** | **Completar en prosa (`D5`).** Identificar en el texto que en 2019 falta `Estación 1 (Campus UNA)` en el depósito y distinguir el inicio escalonado de marcas en los otros 10 archivos (`01/04`, `07/04`, `13/04` y `17/04/2019`) respecto del inicio operativo conjunto del `18/04/2019` reportado en 2021. |
| **7** | **Procedencia y organización de originales** | **Ajustar `D2` y `D6`.** Retirar la mención no verificada a un archivo separado de metadatos en el depósito (o verificar antes el ZIP en `cluster`), anotar los 32 CSV anuales sin encabezado frente a los «11 CSV» de `§5` (2026) y declarar que la tesis parte exclusivamente de `data/raw/`. |
| **8** | **Porcentajes de cobertura (`§4` de la propuesta)** | **Cifras exactas; decisión de reservarlas para `§4.3` plenamente acertada.** Los valores `99,66 %` (`771.822/774.450`), `83,62 %` (`969.543/1.159.488`) y `99,91 %` (`1.155.310/1.156.320`) miden **continuidad de marcas crudas dentro de la ventana `[primera_marca, ultima_marca]` de cada CSV existente**, no cobertura anual de red ni validez física: en 2019 la cobertura sobre el año calendario de las 11 estaciones es **`66,75 %`** (`73,42 %` en las 10 con archivo); en 2020 el `83,62 %` combina huecos periódicos de 20 min cada 50 min en jul–sep (`~59,98 %`) con cortes largos en `Estacion10` (`72,96 %`) y `Estacion7` (`74,71 %`); y en 2021 el `99,91 %` incluye `0 %` meteorológico en `Cerrito` y `34.609` ceros de $\text{PM}_{2,5}$. Presentarlos en `§4.2.1` sin estos denominadores sería engañoso; pertenecen a `§4.3`. |
| **9** | **Pertinencia de mapa, tabla y figura instrumental** | **Decisiones acertadas, con especificación cartográfica.** **(i) Mapa:** incorporar figura vectorial propia en dos paneles (contexto regional Asunción–Bajo Chaco con río Paraguay y `Cerrito` + ampliación metropolitana `Estaciones 1–10` codificadas por tráfico / fondo urbano / fondo rural); ninguno de los dos mapas locales inspeccionados sirve directamente (`mapa_estaciones_dominio.png` es PNG multirred y excluye `F11` del detalle; `MAPA_ESTACIONES.pdf` es un diagnóstico de `Meteostat` sin numeración FIUNA y con escala latitudinal comprimida). **(ii) Tabla:** incorporar en `§4.2.1` añadiendo referencia vial, período disponible en depósito (`2020–2021` en `Estación 1`) y nota sobre ausencia meteorológica en `Estación 11`. **(iii) Figura instrumental:** prescindir es lo correcto (evita permisos sobre una foto `CC BY-NC` de terceros y no añade contenido físico respecto de `§2.2`). |

---

## 4. Cuestiones que requieren información adicional (fuera del corpus verificado actual)

Ninguna bloquea la redacción de `§4.2.1` si se adoptan las formulaciones precisas anteriores, pero conviene distinguirlas claramente de lo ya resuelto:

1. **Verificación del árbol raíz del ZIP original de Mendeley Data v1 en `cluster` (solo metadatos de listado, sin reauditar datos):** confirmar si `Station_Metadata.csv` existe realmente en el depósito `10.17632/7zxs93dv42.1` (y qué coordenadas consigna para `Cerrito` y `Estaciones 6–7`) o si fue omitido al publicar el depósito y las coordenadas de `stations_master.csv` provienen exclusivamente de `notebooks/Map.ipynb`.
2. **Significado operativo de las marcas previas al `18/04/2019` y ausencia de `Estación 1` en `Datos 2019/`:** solo una consulta al tutor/autores o a bitácoras internas del LME–FIUNA permitiría saber si las lecturas del `01–17 de abril de 2019` fueron pruebas de puesta en marcha en sitio definitivo o en laboratorio, y por qué `Estacion1` de 2019 no se incluyó en el depósito de 2026 pese a figurar en la ponencia de 2021. *(Sin esa información, `§4.2.1` debe limitarse a describir objetivamente ambos hechos documentales sin especular causas).*
3. **Bitácoras individuales de mantenimiento, limpieza, sustitución de cabezales o recalibración por nodo (2019–2021):** continúan no localizadas documentalmente (`ANTECEDENTES_INSTRUMENTALES.md`); su ausencia debe declararse como límite documental al pasar a `§4.3.3`.

---

*Dictamen cerrado sin modificar el manuscrito ni `PROPUESTA_4_2_1_FIUNA.md`, sin nuevos análisis masivos ni commits/pushes. Detenido para discusión con el investigador.*
