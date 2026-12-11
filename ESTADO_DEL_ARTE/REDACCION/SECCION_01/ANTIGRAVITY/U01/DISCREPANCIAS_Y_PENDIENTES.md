# Discrepancias, matices y pendientes — U01

**Unidad:** U01 (`recalde2021eamono`, `recalde2026eadatos`)  
**Commit auditado del manuscrito:** `069474657da6d1a380081f0c9930835e3f78d751` (`capitulos/03_estado_del_arte.tex`, `bibliografia/referencias.bib`)

---

## 1. Discrepancias verificadas en el manuscrito auditado (alcance del Estado del Arte)

El capítulo 3 en el commit `0694746` trata ambas publicaciones con rigor y prudencia notables; no se detectaron errores factuales graves ni falsas atribuciones. Los hallazgos se reducen a cuatro matices acotados:

1. **Pluralización imprecisa de episodios (Sec. 3.5, l. 135 — Severidad: menor):**  
   Se escribe *«episodios que alcanzaron nueve de once estaciones de la red FIUNA»*. En Recalde et al. (2021, p. 4 PDF), «nueve de once estaciones» corresponde al episodio específico del **18 de junio de 2019** ($\text{MP}_{2.5}$), mientras que el del **8 de noviembre de 2019** alcanzó a **todas las estaciones (11/11)** en $\text{MP}_{2.5}$ (sin superar $\text{MP}_{10}$).  
   *Destino recomendado:* ajuste puntual en Sec. 3.5 (y opcionalmente incorporar en Sec. 3.1 la cifra de 33 días anuales y el episodio del 08/11/2019 para reflejar mejor la contribución del estudio).

2. **Certificación implícita del contenido del archivo publicado (Sec. 3.1, l. 15 — Severidad: media):**  
   Se afirma *«El archivo publicado distingue lecturas originales y productos procesados, entre ellos interpolaciones lineales para huecos de hasta tres horas y medias móviles centradas de 24 horas»*. Esto refleja fielmente la **descripción del artículo** (Tabla 2 y Sec. 7.4), pero el cotejo con `CorrectionCalculation.ipynb` muestra divergencias críticas en el código (omisión silenciosa de las medias móviles de 24 h al exportar, imputación de bordes en huecos $>3$ h y anomalía exponencial en la corrección por humedad), y el CSV final de Mendeley Data aún no fue inspeccionado.  
   *Destino recomendado:* reformular en Sec. 3.1 para atribuir el esquema a *«el artículo de datos»* / *«el flujo documentado»*, sin dar por verificado el archivo final.

3. **Omisión de la corrección higroscópica y de la declaración de calibración en Recalde (2026) (Secs. 3.1 y 3.5, ll. 15 y 135 — Severidad: media):**  
   El manuscrito destaca el hardware OPC-N2, la interpolación y la media centrada, pero omite mencionar que Recalde (2026) introduce una corrección por humedad relativa ($\text{HR} > 80\ \%$) y declara explícitamente que los sensores operaron con calibración de fábrica, posible variación de precisión durante los tres años y ausencia de certificación de calibración por el INTN (p. 15).  
   *Destino recomendado:* mencionar brevemente ambos puntos en Sec. 3.1 (y reflejarlo en Sec. 3.5) como contexto metrológico relevante, sin derivar en un catálogo de defectos del artículo.

4. **Atribución conjunta y carga de referencias cruzadas (Sec. 3.5, l. 137 — Severidad: menor / editorial):**  
   La cláusula agrupa *«archivos retrospectivos, reanálisis o inventarios»* bajo `\cite{recalde2026eadatos,colette2025eacams}` sin distinguir que Recalde (2026) corresponde a registros observacionales retrospectivos con búfer FIFO y sin sello de recepción (no a reanálisis ni inventarios), y acumula seis referencias a ecuaciones del capítulo 2 en una sola frase.  
   *Destino recomendado:* deslindar explícitamente ambas referencias y aligerar el encadenamiento de ecuaciones en la edición posterior.

---

## 2. Discrepancias internas de las fuentes originales y del notebook (relevancia metodológica e interna)

Estos hallazgos **no deben trasladarse como inventario de fallos al Estado del Arte**, pero constituyen evidencia técnica crítica que debe guiar nuestra **metodología y caracterización de datos** si utilizamos registros de la red FIUNA:

| ID | Fuente | Discrepancia verificada | Impacto científico | Ubicación adecuada |
|---|---|---|---|---|
| F1 | `CorrectionCalculation.ipynb` vs. Recalde (2026, Sec. 7.4, p. 9) | El artículo declara corrección lineal $\text{PM}/[1 + \alpha(\text{HR}-40)]$ con $\alpha \approx 0{,}014$; el notebook implementa `np.exp(alpha*(rh-rh_ref))` y en su ejecución guardada (`20251216`) usa **`alpha=0.25`** sobre `951,480` registros (`HR > 80%`, **30,8 %** del conjunto), dividiendo PM por factores $\ge 2{,}26 \times 10^4$ (aniquilando prácticamente la señal). | **Crítico:** invalida cualquier uso directo de `*_CORRECTED` generado por ese notebook. | Metodología / Caracterización de datos (registro interno). |
| F2 | `CorrectionCalculation.ipynb` vs. Recalde (2026, Sec. 7.4 y Limitations) | La suplementación Meteostat para Estación 11 (Cerrito, Benjamín Aceval, ~`-24.96, -57.54`) consulta `Point(-27.3333, -58.7333, 70)` (**Cerrito / Isla del Cerrito, Chaco, Argentina**, a **289,5 km al SSO**) y reemplaza el **100 %** (`286,105` + `16` = `286,121`) de T y HR de Estación 11. Además, *Limitations* (p. 15) afirma erróneamente haber usado humedad del centro de Asunción como referencia. | **Crítico:** invalida T, HR y corrección higroscópica derivadas para Cerrito en el producto procesado. | Metodología / Caracterización de datos. |
| F3 | `CorrectionCalculation.ipynb` vs. Recalde (2026, Tabla 2 y Sec. 7.4) | Las medias móviles centradas de 24 h y el AQI EPA se calculan en el notebook a resolución de **5 min** sobre `*_INTERPOLATED` (no horarios ni sobre `*_CORRECTED`). Al exportar, `guardar_datos_finales` busca `*_CORRECTED_24H_AVG` (inexistentes) y omite silenciosamente las medias de 24 h. Además, `interpolate(limit=36, limit_direction='both')` rellena bordes de huecos $>3$ h (hasta 6 h). | **Alto:** rompe la correspondencia entre el esquema de Tabla 2 y la salida del notebook. | Metodología / Auditoría de datos FIUNA. |
| F4 | Recalde (2026, Secs. 8.1–8.3 vs. Figs. 3–7 y Tabla 3 / Sec. 8.4) | La prosa de Secs. 8.1–8.3 afirma un gradiente urbano > semiurbano > rural con Rural Chaco baja, estrecha y en categoría «Good» los 3 años; sin embargo, la Tabla 3, Fig. 3 y Figs. 6–7 muestran que Rural Chaco tuvo las **mayores medias y colas superiores en 2019 y 2020** (y picos AQI $>150$). Además: Fig. 3b dice «90th Percentile» en pie pero «99th Percentile» en eje Y; Figs. 4–5 agregan toda la red sin separar regiones; Figs. 6–7 carecen de gráficos de barras apiladas; Tabla 3 lleva título erróneo «Air quality index» pese a reportar $\mu\text{g/m}^3$. | **Alto:** obliga a leer exclusivamente las tablas/gráficos verificados y no las interpretaciones narrativas de Secs. 8.1–8.3. | Registro interno; prevención de citas erróneas en la tesis. |
| F5 | Recalde (2026, Tabla 3, p. 15) | Caída de −60,5 % a −87,1 % en medias de $\text{PM}_{2.5}$ entre 2019 y 2021 (Rural Chaco hasta mediana $0{,}8\ \mu\text{g/m}^3$), sin recalibración ni referencia durante 3 años, con 2019 parcial (abr–dic) y `N` igual al conteo total de marcas de 5 min de la grilla (no observaciones válidas no nulas). | **Alto:** impide interpretar la tendencia 2019–2021 como mejora ambiental sin auditar deriva instrumental y datos crudos. | Metodología / Caracterización de datos (y prudencia en Estado del Arte). |
| F6 | Recalde (2021, p. 4 PDF) vs. SEAM 259/15 | Contradicción interna sobre $\text{MP}_{10}$: declara 5 días de superación y 4 estaciones el 18/06/2019, pero al pie de la misma página afirma que el promedio de 24 h ($150\ \mu\text{g/m}^3$) nunca se superó (máximos ~19 $\mu\text{g/m}^3$). No explicita el umbral diario numérico usado (SEAM 259/15 vs. OMS 2005). | **Medio:** impide citar cifras de superación de 2021 como cumplimiento estricto de SEAM 259/15 sin advertir la indeterminación del umbral. | Registro interno (el manuscrito ya lo maneja con prudencia en l. 13). |
| F7 | Recalde (2026, erratas técnicas varias) | (i) Abstract menciona «wind direction», variable inexistente; (ii) ecuación AQI en p. 9 tiene denominador $C - C_{\text{low}}$ en vez de $C_{\text{high}} - C_{\text{low}}$; (iii) presión listada en `Pa` pero valores en `hPa`; (iv) Ref. [6] (Alphasense AAN 003) es sobre sensores de oxígeno, no OPC-N2; (v) «24 bins» atribuido al OPC-N2; (vi) clasificación inconsistente de Central Asunción («semi-urban» vs. tráfico céntrico en 2021); (vii) «PM1n» en pie de Fig. 2; (viii) versión de código en notebook ligeramente editada respecto de la salida guardada del 16/12/2025. | **Bajo-Medio:** no alteran el valor del conjunto crudo, pero desaconsejan confiar sin verificación en metadatos textuales del artículo. | Registro interno. |

---

## 3. Pendientes de verificación y limitaciones de acceso

1. **Inspección directa de los archivos depositados en Mendeley Data (`10.17632/7zxs93dv42.1`, v1):**  
   Queda pendiente descargar e inspeccionar:
   - los 11 CSV crudos (`/data/raw/Estation1..11.csv`), para verificar rangos, completitud real, unidades de presión, ausencias de T/HR en Estación 11 y la señal cruda de los episodios del 18/06/2019 y 08/11/2019;
   - el CSV final publicado en `/data/final/`, para comprobar si efectivamente contiene las anomalías observadas en `CorrectionCalculation.ipynb` (`alpha=0.25` exponencial, Meteostat en Argentina, columnas faltantes);
   - los otros tres notebooks (`DataIntegrity.ipynb`, `Visualize.ipynb`, `mapa.ipynb`) y `Station_Metadata.csv`, para verificar cómo se calcularon exactamente la Tabla 3 y las Figuras 3–7.
2. **Comprobación empírica de la caída 2019→2021 sobre datos crudos:**  
   Determinar en `/data/raw/` si el descenso abrupto entre 2019 y 2021 (especialmente 2020→2021) existe en las concentraciones sin corregir o si está amplificado por la corrección higroscópica, la cobertura parcial de 2019 o fallas/derivas por estación.
3. **Verificación bibliográfica menor en RI-CONACYT:**  
   Confirmar directamente en el navegador/servidor institucional la resolución de `https://repositorio.conacyt.gov.py/handle/20.500.14066/3992` frente a `20.500.14066/4439` y el título exacto del evento (presencia o no de «Virtual») para `recalde2021eamono`.

---

## 4. Nota operativa sobre los repositorios locales

- **`/home/dbaez/tesis_maestria`:** rama `main` en commit `b57903b` (*Registra la investigación bibliográfica U01 en la memoria*), con archivo sin seguimiento `main_anotado.pdf`. La auditoría se ejecutó estrictamente contra el commit `069474657da6d1a380081f0c9930835e3f78d751` sin modificar ningún archivo ni consultar `b57903b`.
- **`/home/dbaez/investigacion_tesis`:** rama activa `infraestructura-colab` (con `main` en worktree separado). Los tres entregables se ubicaron en `ESTADO_DEL_ARTE/REDACCION/SECCION_01/ANTIGRAVITY/U01/` sin cambiar de rama, sin crear commits y sin leer ni alterar `CODEX/U01/`.
