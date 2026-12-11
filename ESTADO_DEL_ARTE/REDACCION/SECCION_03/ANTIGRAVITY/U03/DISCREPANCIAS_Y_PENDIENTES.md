# Discrepancias, hallazgos internos y pendientes — U03

Este documento separa de manera estricta: (1) las discrepancias e imprecisiones detectadas en el manuscrito de la tesis (commit `ad51a1ceded6776c76a79aa72ae56f841af332af`), (2) los hallazgos internos de las publicaciones originales y del código público relevantes para nuestra metodología (pero que no deben convertir el estado del arte en un inventario de defectos), (3) las limitaciones de acceso y verificaciones pendientes, y (4) el estado verificado de los repositorios.

---

## 1. Discrepancias y ajustes identificados en el manuscrito (`ad51a1ceded6776c76a79aa72ae56f841af332af`)

### 1.1. Errores factuales de contenido (requieren corrección obligatoria)

1. **Resolución temporal del horizonte de 24 h en CLEI 2023 (`U03-02` en §3.3 l. 61 y `U03-14` en Tabla 3.1 l. 84):**
   - *Manuscrito actual:* afirma que CLEI 2023 adoptó una resolución temporal de **5 minutos** para horizontes de 6, 12 y 24 h (y Tabla 3.1 consigna «5 min» para «6, 12, 24 h»).
   - *Evidencia original (CLEI 2023, Tabla III y §III, p. 6):* el modelo final seleccionado (**XGBoost**) adoptó **$f = 5\text{ min}$** para $h = 6\text{ y }12\text{ h}$ (con conjunto 3, solo contaminación), pero **$f = 30\text{ min}$** para $h = 24\text{ h}$ (con conjunto 1, todas las variables). Solo SVR conservó 5 min a 24 h, y SVR no fue el modelo seleccionado para las diez estaciones.

### 1.2. Imprecisiones de localización y alcance conceptual

2. **«Resumen» por `Introduction` en AMARU 2024 (`U03-10`, §3.3 l. 63):** el póster carece de sección *Abstract/Resumen*; las cifras `91 %` y `86 %` de «accuracy» figuran en **`Introduction`** (p. 1).
3. **Localizadores internos inexactos o incompletos en CLEI 2023 (`U03-02`, `U03-03`, `U03-04`, §3.3 l. 61):**
   - Falta `§II.F, p. 4` al citar la partición cronológica 12/3/3 meses.
   - Se cita `fig.~6 y tabla~VI, p.~8`, pero la **Figura 6 está en la p. 7** (p. 8 contiene únicamente la Tabla VI).
   - La discusión de los ceros en la Estación 9 cita solo `§II.G, p.~4` (ecuación del MAPE) y omite `§III y Fig. 6, p. 7` y `Tabla VI, p. 8`.
4. **Cláusula insuficientemente sustentada sobre año calendario y retardos (`U03-07`, §3.3 l. 61; obs. `174-4`):**
   - La oración afirma que «el año calendario y los retardos solo son admisibles cuando pertenecen al registro disponible y la ventana concluye en el instante de emisión».
   - En CLEI 2023 (§II.H, Fig. 4, p. 5) la ventana ya concluye explícitamente en $t$ sin retardos futuros, y el año calendario (`Year`) es una variable determinista **conocida de antemano** en cualquier instante de emisión (su eventual límite es estadístico —extrapolación interanual—, no de disponibilidad causal). Corresponde retirarla de §3.3.
5. **Número gramatical y contribuciones omitidas (`U03-04`, `U03-08`, `U03-15`):**
   - En AMARU 2024, el póster describe en plural **modelos generalizados** (*generalized models*) para 6 y 12 h (y pronóstico general del Gran Asunción), junto con estadísticos móviles y una plataforma web abierta de comunicación pública, aspectos hoy omitidos o desplazados por el tono crítico.
   - En CLEI 2023, la exposición actual omite la discusión del episodio extremo de la Estación 6 (`AQI > 160`, septiembre de 2020, Fig. 7 p. 7) y la propuesta explícita de los autores de incorporar información sobre incendios forestales, hallazgo de alta relevancia directa para nuestra tesis.

### 1.3. Desequilibrios editoriales vinculados a la segunda revisión personal (`174-1` a `174-8` y p. 185)

6. **Ausencia de $R^2$ en CLEI 2023 (`174-1`, `U03-03`):** cierta, pero prescindible en prosa (el estudio evalúa MAE, MAPE y RMSE de forma consistente).
7. **Verificación de MinMax global, selección en prueba piloto y `TimeSeriesSplit` (`174-2`, `174-3`, `U03-05`):** se confirma que **no se confundió orden expositivo con ejecución**, pues ambos procedimientos están expresamente declarados en CLEI 2023 (§§II.D y III, Fig. 2, Tablas III–IV). Sin embargo, debe matizarse que el código fuente no es público (no hay cuantificación del efecto de MinMax) y que $w$, $f$ y el conjunto de atributos se fijaron en validación (Tabla III), decidiéndose en prueba de la Estación 4 la elección entre XGBoost y SVR (Tabla IV).
8. **Tono y exigencia frente a un póster de 1 página (`174-5`, `174-6`, `174-7`, `U03-10` a `U03-12`, `U03-15`):** la falta de detalle sobre parámetros de corrección higroscópica, validación separada o ventanas móviles refleja ante todo la extensión de un póster de una sola página y no demuestra que esos pasos no se hayan realizado o fueran erróneos. Además, el póster no reclama una evaluación prospectiva en tiempo real.
9. **Aislamiento causal de LightGBM frente a XGBoost (`174-8`, `U03-13`):** inferencia válida, pero ajena a las pretensiones de AMARU 2024; basta señalar sucintamente que los resultados de 2023 y 2024 no son directamente comparables entre sí.
10. **Terminología interna y repetición en §3.5 (p. 185, `U03-12`, `U03-13`, `U03-15`, `U03-16`):** retirar «reloj(es) de calibración» y «blanco» (sustituir por «variable objetivo»), y simplificar la mención en §3.5 alrededor de la diferencia sustantiva de variable objetivo ($\mathrm{AQI}_{2,5}$ frente a $\mathrm{PM}_{2,5}$ horario) y de diseño experimental.

---

## 2. Hallazgos internos de las fuentes y del código (para registros y metodología, NO como inventario de defectos en el capítulo 3)

Estos hallazgos fueron comprobados en Fase 1 y se preservan aquí por su utilidad metodológica para nuestra caracterización y modelado sobre la red FIUNA:

1. **Contradicción interna texto vs. tablas en CLEI 2023 (§III p. 7 vs. Tablas III–IV pp. 6–7):** el texto declara que XGBoost obtuvo *"better metrics in all cases"* en prueba que en validación, pero al cotejar Tabla III (validación) y Tabla IV (prueba) de la Estación 4 se verifica que **MAE y RMSE empeoraron en prueba para los tres horizontes** (`2,189→2,497`, `3,426→4,381`, `6,272→7,645`; `3,147→3,719`, `4,739→6,291`, `8,526→10,002`), mejorando exclusivamente **MAPE** (`10,960→8,622 %`, `16,931→14,149 %`, `28,858→26,592 %`). Además, el encabezado de la Tabla IV contiene la errata tipográfica `h = 4` en lugar de `h = 24`.
2. **Coincidencia aritmética no demostrada para el `91 %` y `86 %` de AMARU 2024:** $100\% - \text{MAPE}$ de CLEI 2023 resulta en `91,38 %` / `85,85 %` (Estación 4, Tabla IV) y `90,95 %` / `85,16 %` (media de 10 estaciones, Tabla VI), frente a `89,49 %` / `81,93 %` en AMARU 2024 (Tabla 2). Sin documentación de los autores, esta proximidad se clasifica estrictamente como **coincidencia numérica** y no como procedencia demostrada.
3. **Omisión de dos coautores en la Ref. `[1]` de AMARU 2024:** el póster cita CLEI 2023 solo con Carlés, Recalde y Stalder, omitiendo a Carlos Sauer y Luis Bernal (presentes en el artículo IEEE y correctamente registrados en nuestro `referencias.bib`).
4. **Discontinuidad en la implementación pública de la corrección higroscópica (`ProyectoRespira/data_retriever`, commits `b3540bad` y `144444f3`):** en `apply_humidity_correction()`, la rama intermedia `65 <= HR < 85` calcula `0.0121212 * x + 1` (contradiciendo el comentario sobre interpolación entre `1,0` en 65 % y `1,687` en 85 %), lo que produce un salto discontinuo `1,0 → 1,788` en 65 % y una caída `2,029 → 1,687` en 85 %. Además, utiliza humedad relativa regional del aeropuerto (Meteostat), acota el tramo superior en 90 % ($\rho_w=1, \rho_p=1{,}65, \kappa=0{,}2$, factor máximo `2,091`) y divide `pm1`, `pm2_5` y `pm10` por el mismo factor. **Relevancia para nuestra tesis:** no reutilizar automáticamente dicha fórmula ni asumir identidad entre la serie corregida de Respira y los productos publicados en Recalde et al. (2026) (`Data in Brief`).
5. **Particularidades del pipeline público de calibración mensual y AQI (`b3540bad` y `144444f3`):**
   - En `b3540bad` (ago-2024), el factor escalar mensual frente a AirNow (`id=101`) se calcula sobre el mes anterior y se aplica al mes siguiente, con una comprobación de cobertura `len(station_data)/len(pattern_data) >= 0.6` que compara conteos de filas de resoluciones distintas (5 min vs. 1 h). En `144444f3` (ene-2026) la ventana retrospectiva se amplió a 3 meses y el trigger mensual figura `inactive`.
   - En `src/features/aqi.py` existe una errata menor de denominador (`94.4` en lugar de `94.9`) en el tramo EPA `55,5–150,4 µg/m³`. El `AQI 2.5` se calcula sobre medias móviles causales de 24 h actualizadas cada hora (remuestreo horario con `.ffill()`).
   - En la revisión de 2026 (`predict_aqi_6_12_hours.py`), el bloque de inferencia `Darts` LightGBM consume 29 covariables (incluidas 9 covariables regionales ausentes de la Tabla 1 de AMARU 2024), acota `x < 1 → 1`, usa `min_periods=1` y `.bfill().ffill()`, y realiza un cruce SQL `srg.date_utc = wr.date_localtime`. Esta versión posterior no es prueba directa de la ejecución de agosto de 2024.

---

## 3. Limitaciones de acceso y verificaciones pendientes

1. **Ausencia de código fuente de entrenamiento y evaluación (2023 y 2024):** ninguno de los cuatro repositorios públicos de `https://github.com/ProyectoRespira` contiene los notebooks o scripts de entrenamiento, optimización de hiperparámetros, escalado MinMax, validación cruzada `TimeSeriesSplit` ni cálculo de métricas de CLEI 2023 (Tablas III–VI) o AMARU 2024 (Tabla 2). Por tanto:
   - no pueden inspeccionarse las llamadas reales a `fit`/`transform`/`fit_transform` del escalador MinMax de CLEI 2023 ni la regla exacta aplicada a los ceros del MAPE en la Estación 9;
   - no puede comprobarse directamente si la Tabla 2 de AMARU 2024 utilizó exactamente el mismo pipeline ETL de `b3540bad` ni si existió una partición de validación no mencionada en el póster;
   - no puede establecerse documentalmente el origen de los porcentajes `91 %` y `86 %` de «accuracy».
2. **Modelos serializados no ejecutados ni deserializados:** por restricción metodológica y de seguridad, no se descargaron ni deserializaron `2024-09-26_v0.1.0_model-6h.pkl` y `model-12h.pkl` presentes en `144444f3`. Su fecha (`2024-09-26`) es además posterior a la revisión contemporánea al póster (`2024-08-20`).
3. **Diferencia binaria entre ejemplares del póster AMARU 2024:** el ejemplar local (`Carles2024_AMARU.pdf`, SHA-256 `a7deb5e2...`, `XeTeX 2025.04.30`) y el adjunto de Indico (`SHA-256 a16531e8...`, `XeTeX 2025.01.07`) difieren en 2 bytes y marca temporal de compilación, aunque su texto extraído es idéntico (`diff -u` vacío). No se afirma identidad binaria.
4. **Error TLS en la ficha HTML de Indico UNA:** la consulta directa vía `curl` a `https://indico.una.py/event/11/contributions/137/` falló con `curl: (60) SSL certificate problem: certificate has expired` en la fecha del sistema (`2026-12-11`), aunque el enlace directo al PDF adjunto se descargó correctamente sin desactivar TLS. Los metadatos de la ficha se corroboraron mediante búsqueda documental.
5. **Ausencia de PDF compilado versionado en `ad51a1ceded6776c76a79aa72ae56f841af332af`:** las páginas impresas y PDF exactas correspondientes al estado del manuscrito tras incorporar U01 y U02 en `ad51a1c` no pueden comprobarse sin compilar el repositorio (acción excluida por las restricciones de esta fase). Se registran los localizadores exactos de línea en `capitulos/03_estado_del_arte.tex` y `bibliografia/referencias.bib`, junto con la correspondencia histórica en `main_anotado.pdf` (203 pp.) y `main.pdf` de Etapa 2 (202 pp.).
6. **Sin cotejo con el PDF propietario de IEEE Xplore:** la identidad de `Carles2023_CLEI.pdf` se verificó por SHA-256 local y metadatos Crossref del DOI `10.1109/CLEI60451.2023.10346175`; no se afirma identidad binaria con el archivo descargable bajo suscripción en IEEE Xplore.

---

## 4. Estado de preservación de repositorios y entregables

- `/home/dbaez/tesis_maestria`: permanece intacto en la rama `main` sin modificaciones al manuscrito, `AGENTS.md`, `ESTADO_TESIS.md`, tablas ni bibliografía.
- `/home/dbaez/investigacion_tesis`: permanece en la rama activa `infraestructura-colab` sin cambios de rama, commits ni pushes; los cuatro entregables de Antigravity para U03 quedan alojados sin seguimiento en `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/U03/`.
- `FASE1_INVESTIGACION_ORIGINAL.md`: preservado íntegramente desde antes de examinar el manuscrito, sin alteraciones posteriores.
- `CODEX/U03`: no consultado en ninguna etapa de esta investigación.
