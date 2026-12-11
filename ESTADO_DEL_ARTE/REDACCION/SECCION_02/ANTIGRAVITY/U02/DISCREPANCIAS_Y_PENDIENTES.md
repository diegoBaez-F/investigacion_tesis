# Discrepancias, incertidumbres y pendientes — U02

**Unidad:** U02 (`recaldeacosta2021eacmaq`, referencia `[86]`)  
**Commit auditado del manuscrito:** `6117edd08fab83b167950a050b02af9bdbd6dcbf` (`capitulos/03_estado_del_arte.tex`, `bibliografia/referencias.bib`)

---

## 1. Discrepancias y matices en el manuscrito auditado (Estado del Arte)

No se detectaron errores de atribución ni de contenido en el tratamiento de `recaldeacosta2021eacmaq` en `capitulos/03_estado_del_arte.tex` (ll. 38, 52 y 135) ni en `bibliografia/referencias.bib` (ll. 816–822). Se registran únicamente **cuatro matices acotados de alcance y encuadre editorial**:

1. **Alcance temporal de la inicialización WRF (`U02-A02`, Sec. 3.2, l. 38 — Severidad: menor):**  
   El manuscrito indica *«inicializados con campos globales NCEP GDAS/FNL para julio de 2019»*. Si bien §5.2 (p. 66) menciona «todo el mes de julio», §6.3 (p. 97) declara simulaciones WRF del `01/07/2019` al `01/07/2020` y las Figs. 40–48 (pp. 98–101) muestran promedios mensuales de **julio a diciembre de 2019** (también se extrajeron 6 meses de CAMS-GLOB-ANT, pp. 72–73).  
   *Propuesta:* precisar que WRF presentó salidas mensuales de julio a diciembre de 2019 mientras la corrida fotoquímica se restringió a los primeros cuatro días de julio de 2019.

2. **Encuadre de la observación sobre GDAS/FNL y «pronósticos» (`U02-A08`, Sec. 3.2, l. 38 — Severidad: menor / de enfoque):**  
   La observación es técnicamente correcta y está verificada contra NCAR GDEX `d083003`, pero la tesis original de Recalde Acosta (2021) tuvo un **objetivo diagnóstico retrospectivo** y no operativo ex ante.  
   *Propuesta:* enmarcar explícitamente que la indeterminación sobre ciclos disponibles antes de cada fecha delimita el uso de este antecedente desde la perspectiva de pronóstico operativo de nuestra tesis, evitando dar la impresión de reprochar a la autora un objetivo que no era el suyo.

3. **Alcance interno de «salidas parciales» en CMAQ y de los cuatro días (`U02-A03`, `U02-A06`, Sec. 3.2, l. 38 — Severidad: menor):**  
   La formulación del manuscrito es prudente y adecuada para la prosa del estado del arte. En los registros internos queda documentado que las Figs. 16–23 corresponden a `20190702` con concentraciones de pisos numéricos ($10^{-21}$–$10^{-13}\ \mu\text{g/m}^3$) y que la Fig. 24 muestra cuatro instantes `00:00 UTC` (`01–04/07/2019`) con escala íntegramente en `0,000` $\mu\text{g/m}^3$, sin que sea posible comprobar la continuidad horaria de los cuatro días sin los archivos NetCDF.

4. **Equilibrio de contribuciones y enlace institucional (`U02-A01`, `U02-A09`, `U02-A11`, `U02-B01` — Severidad: menor):**  
   Resaltar brevemente que se trató de la primera instalación y corrida de la cadena en infraestructura pública nacional (clúster DMH + FIUNA) con protocolo NCO de adaptación de CAMS-GLOB-ANT, y añadir `url = {https://repositorio.conacyt.gov.py/handle/20.500.14066/3942}` a `recaldeacosta2021eacmaq` en `bibliografia/referencias.bib`.

---

## 2. Discrepancias internas e inconsistencias técnicas detectadas en la obra primaria (registro interno)

Estos hallazgos surgen del examen visual y textual directo de `Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf`. **No deben trasladarse como inventario de deficiencias al capítulo 3**, pero son relevantes como registro técnico y aprendizaje metodológico para nuestra propia modelación regional:

| ID | Localización en Recalde Acosta (2021) | Discrepancia o inconsistencia verificada | Relevancia técnica |
|---|---|---|---|
| O1 | §5.6 (p. 77 / 92 PDF) y §6.1 (p. 80 / 95 PDF) vs. Figs. 16–23 (pp. 81–85 / 96–100 PDF) | El texto afirma haber configurado el mecanismo **`CB06r5`**, pero el nombre real del archivo abierto en Ncview es `CCTM_ACONC_v532_cb6r3_ae6_aq_gcc_ASUNCION_20190702.nc` (**`cb6r3_ae6_aq`**). | Muestra la importancia de verificar trazabilidad exacta entre texto y configuración compilada. |
| O2 | Figs. 16–23 (pp. 81–85 / 96–100 PDF) | Todas las especies de aerosol mostradas (`ASO4J`, `ANH4J`, `ASO4I`, `ANH4I`, `ANO3J`, `ANO3I`, `AH2OJ`, `AH2OI`) tienen órdenes de magnitud de **$10^{-21}$ a $10^{-13}\ \mu\text{g/m}^3$** (pisos numéricos), y las **Figs. 17 y 18 están intercambiadas** respecto de sus pies (`ANH4J` bajo pie de sulfato fino; `ASO4I` bajo pie de amonio acumulación). | Confirma que incluso las salidas de especies individuales no representan concentraciones ambientales realistas. |
| O3 | §6.2 (p. 90 / 105 PDF) vs. Figs. 25–30 (pp. 89–91 / 104–106 PDF) | El texto interpreta el sector residencial (POC) como «emisiones mucho más elevadas» que transporte debido a los tonos cálidos del mapa autoescalado, pero las escalas muestran máx. **`4,26×10⁻⁷ g/s`** en residencial frente a **`9,55×10⁻³ g/s`** en transporte (**4 órdenes de magnitud menores**). | Alerta metodológica sobre escalas autoajustadas y sobre el mapeo de sectores CAMS-GLOB-ANT (`0,1°`) a mallas de 1 km. |
| O4 | §6.2 Figs. 34–38 y Anexos (pp. 94–96, 112–114 / 109–111, 127–129 PDF) | Los pies indican «día 1» a «día 5», pero las series y nombres `agts_l.edgar.201907XX.5.Asu1K.TRANSPORT.ncf` cubren **cinco bloques de 5 días** (6 al 31 de julio de 2019). | Precisa la cobertura real de las salidas SMOKE mostradas (25 días en julio). |
| O5 | §5.2 (pp. 66–67), Fig. 13, §6.3 (pp. 96–101), Figs. 39–48 | (a) Nomenclatura de dominios invertida («dominio 2» exterior 5 km, «dominio 1» interior 1 km) y «5 km² / 1 km²» en pie de Fig. 13; (b) Fig. 39 afirma mostrar marcadores de estaciones, pero es un recorte del recuadro de dominios WRF de la Fig. 13; (c) períodos WRF dispares entre §5.2 (julio), §6.3 (1 año jul 2019–jul 2020) y Figs. 40–48 (jul–dic 2019); (d) p. 99 remite a «figura 40» en lugar de Fig. 45 y p. 100 afirma temperatura promedio >35 °C en diciembre frente a ~28–32 °C en la escala de Fig. 48; (e) ausencia de campos de viento, PBLH, precipitación y validación meteorológica. | Precaución documental al citar la sección WRF de la tesis. |
| O6 | §6.4 Fig. 49 (p. 103 / 118 PDF) y p. 102 (117 PDF) | La Fig. 49 lleva pie «Media anual... de **MP10**», pero el mapa insertado es **`MAPA DE MP 2,5 - MEDIA ANUAL ABRIL 2019-ABRIL 2020`** (`8,91–11,65 µg/m³`). Además, p. 102 ubica la Estación N° 4 en «Félix Bogado y Gral. Santos», mientras la red FIUNA (y Fig. 9) la sitúa en Perón y Argaña. | Precaución al referenciar resultados observacionales de §6.4. |
| O7 | §5.3 (p. 70), Tabla 5 (p. 73), §5.4 (pp. 76–77), §5.6 (p. 78) | (a) Versión de SMOKE realmente ejecutada no declarada (p. 70 cita «versión actual 2.5» de un manual antiguo); (b) mención a módulo **ECIP** (heredado de CMAQ antiguo vía Pérez Camaño 2004, inexistente como binario separado en CMAQ v5.3.2); (c) erratas tipográficas en Tabla 5 paso 6 (`ncks` por `ncap2` y `fileSTEP6_out` por `fileSTEP5_out`); (d) denominación reiterada del modo `Accumulation` como «partículas gruesas» en §5.6 y §6.1. | Distingue documentación teórica heredada de la ejecución real. |
| O8 | Ficha RI-CONACYT `20.500.14066/3942` vs. PDF local | RI-CONACYT reporta `130 páginas` y `embargoedAccess`, frente a `133 páginas PDF` del ejemplar local (con hoja de aprobación sin firmar del 13/12/2021). | Impide afirmar identidad binaria con el depósito institucional. |

---

## 3. Limitaciones de acceso e incertidumbres pendientes

1. **Ausencia de archivos de ejecución, configuración y resultados numéricos:** no se dispone de `namelist.wps`, `namelist.input`, scripts de `SMOKE`/`MCIP`/`ICON`/`BCON`/`CCTM`, logs de corrida ni archivos NetCDF (`wrfout_*`, `agts_l.*`, `CCTM_ACONC_*`, `PM25_CMAQ_*.nc`). En consecuencia, permanecen indeterminados:
   - qué ciclos y plazos exactos de NCEP GDAS/FNL (`d083003`) fueron descargados e ingeridos en WRF;
   - si `cu_physics` (Kain-Fritsch) se desactivó en el dominio interior de 1 km y qué `time_step` y `p_top` se usaron en cada dominio;
   - si el dominio interior de CMAQ recibió condiciones de borde desde el dominio exterior de 5 km o perfiles verticales predefinidos;
   - la causa técnica exacta de los valores de $10^{-21}\ \mu\text{g/m}^3$ en Figs. 16–21 y `0,000` en Fig. 24 (posible desajuste de nombres de especies/unidades entre SMOKE y `cb6r3_ae6_aq`, archivo de emisiones no acoplado en `CCTM`, o error en el script de postprocesamiento que generó `PM25_CMAQ_*.nc`);
   - los valores de las 23 horas no mostradas de los días 1, 3 y 4 de julio de 2019.
2. **Embargo del archivo en RI-CONACYT (`20.500.14066/3942`):** impide cotejar si la versión definitiva depositada tras la defensa introdujo correcciones menores o simplemente excluyó tres hojas preliminares respecto del PDF local de 133 páginas.
3. **Paginación del manuscrito en el commit `6117edd`:** no existe un PDF compilado rastreado en el commit `6117edd08fab83b167950a050b02af9bdbd6dcbf`, y no se inspeccionó el PDF del árbol de trabajo actual para evitar contaminación con commits posteriores; por ello las páginas impresa y PDF del manuscrito se consignan como no comprobables para ese commit.

---

## 4. Nota sobre el estado de repositorios

- **`/home/dbaez/tesis_maestria`:** intacto en `main` (`b57903b`, con `main_anotado.pdf` sin seguimiento); cero modificaciones realizadas.
- **`/home/dbaez/investigacion_tesis`:** rama activa **`infraestructura-colab`** preservada sin cambios ni commits; los cuatro entregables de U02 quedan sin seguimiento en `ESTADO_DEL_ARTE/REDACCION/SECCION_02/ANTIGRAVITY/U02/`, sin acceder a `CODEX/U02` ni iniciar `U03`.
