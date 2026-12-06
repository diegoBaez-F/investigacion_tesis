# Informe de redacción — Sección 3.3 del Estado del arte

## 1. Objeto y marco de referencia

- **Sección:** 3.3 *Predicción del registro observado y alcance de la habilidad*.
- **Estructura aprobada:** `ESTADO_DEL_ARTE/ESTRUCTURA/CODEX/ESTRUCTURA_ESTADO_DEL_ARTE.md` (§3.3) y `ESTADO_DEL_ARTE/ESTRUCTURA/CODEX/MATRIZ_ARGUMENTAL_ESTADO_DEL_ARTE.tsv` (`EA-EST-09` a `EA-EST-12`), correspondientes al commit `1f7cba2` de `investigacion_tesis`.
- **Manuscrito base consultado:** `/home/dbaez/tesis_maestria` (con §§3.1–3.2 ya incorporadas y 97 entradas bibliográficas en `bibliografia/referencias.bib`; el manuscrito oficial no fue modificado).
- **Fuentes de investigación integradas:** `EA4` (`INVESTIGACION_EA4.md`, `CORRECCIONES_EA4.md`, `REGISTRO_FUENTES_EA4.tsv`), `EA6` (`INVESTIGACION_EA6.md`), antecedentes pertinentes de `EA2` y `EA5`, y verificación directa sobre los PDF primarios en `/home/dbaez/biblioteca_tesis/`.

## 2. Entregables generados

En `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/NEON/`:

1. `COMPOSICION_EA_03_03.tex`: texto completo de la subsección `\subsection{Predicción del registro observado y alcance de la habilidad}` con la tabla comparativa selectiva `tab:ea_comparacion_pronostico` (*Tabla 3.1*).
2. `REFERENCIAS_PROPUESTAS_EA_03_03.bib`: 11 entradas bibliográficas nuevas (`[98]`–`[108]`), sin claves duplicadas respecto de las 97 entradas existentes en `bibliografia/referencias.bib`.
3. `REGISTRO_AFIRMACIONES_EA_03_03.tsv`: trazabilidad de las 12 unidades argumentales (`EA33-01` a `EA33-12`) hacia las claves bibliográficas, antecedentes y localizadores verificados.
4. `PRUEBA_ESTADO_DEL_ARTE_03_03.pdf`: compilación de prueba aislada sobre copia temporal del manuscrito (191 páginas).
5. `INFORME_REDACCION_EA_03_03.md` y `SHA256SUMS_EA_03_03.txt`.

## 3. Decisiones científicas y editoriales

- **Criterios de comparabilidad (`EA33-01`):** se explicita desde la apertura la distinción entre concentración de $\mathrm{PM}_{2{,}5}$, índice $\mathrm{AQI}_{2{,}5}$ y blancos sometidos a procesamiento temporal, junto con el horizonte, la referencia predictiva, la disponibilidad efectiva de información al emitir (ecuaciones `(2.208)` y `(2.213)` del capítulo 2) y la estructura de partición, sin repetir demostraciones del marco teórico.
- **Antecedente paraguayo (`EA33-02`, `EA33-03`):**
  - En Carlés et al. (2023, `carles2023eaclei`), se reportan métricas de XGBoost para $\mathrm{AQI}_{2{,}5}$ a 6, 12 y 24 h (10 estaciones FIUNA, partición 12/3/3 meses), señalando la ausencia de $R^2$ y de referencia trivial, el escalado MinMax sobre el conjunto completo y la selección de la configuración sobre el conjunto de prueba piloto antes de la validación cruzada de cinco pliegues; se mantiene la reserva explícita de `EA6` respecto del alcance temporal de la matriz de Spearman.
  - En Carlés et al. (2024, `carles2024eaamaru`), se reportan métricas multiestación horarias de LightGBM a 6 y 12 h sobre $\mathrm{AQI}_{2{,}5}$ con corrección higroscópica, la indeterminación de la métrica «accuracy» (91 % / 86 %) del resumen, la falta de documentación de relojes de calibración/ventanas/corrección de humedad y validación separada, y la imposibilidad de atribuir mejoras a LightGBM frente a 2023 debido a los cambios simultáneos de blanco, frecuencia, covariables, partición y unidad.
- **Evidencia sudamericana y contraste entre protocolo, horizonte y transferencia (`EA33-04` a `EA33-09`):** se articulan Montalvo et al. (2022, Lima, ventaja frente a persistencia desde $\sim$4 h), Hoyos Cordova et al. (2021, Lima, concentración del error en la componente irregular episódica en sitios críticos), Peña-Ancavil et al. (2026, Santiago, ventaja estrecha de LSTM sobre ARIMA y falla en máximos abruptos diarios), Aira (2026, Buenos Aires, protocolo causal con purga y caída de cobertura conforme por encima de 35 ppb de $\mathrm{NO}_2$), Peralta et al. (2022, Santiago, enmascaramiento espacial y debilidad de la referencia empleada) y Mamani-Suclla et al. (2026, Arequipa–Ciudad de México, distinción entre *nowcast* a 10 min y pronóstico a 6–24 h y caída de $R^2$ en transferencia externa).
- **Modelos fundacionales, extremos y preprocesamiento del blanco (`EA33-10` a `EA33-12`):** se contrastan Bharadwaj et al. (2026, prepublicación de taller ICML 2026 FM4SD sobre AQA-Data y fallos en redes altamente contaminadas como CPCB), Berlinghieri et al. (2026, evaluación prospectiva de 2023 en días $>35\,\mu\mathrm{g}\,\mathrm{m}^{-3}$, donde la persistencia causal supera a Aurora en precisión y *recall* y los CTM reducen el MEE intradiario en episodios de humo) y Milli (2026, efecto del suavizado y limpieza de atípicos del blanco sobre la métrica reportada frente al error real bajo protocolo causal).
- **Tabla comparativa (`tab:ea_comparacion_pronostico`):** incluye únicamente columnas comparables (*Estudio*, *Región / red*, *Blanco y soporte*, *Horizonte*, *Referencia*, *Ajuste y evaluación*, *Resultado y límite*), evitando escalafones agregados entre pérdidas o blancos heterogéneos.

## 4. Verificación técnica de la prueba compilada

La prueba se compiló en un directorio temporal (`/tmp/prueba_ea_03_03`) mediante `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` (código de salida `0`), produciendo `PRUEBA_ESTADO_DEL_ARTE_03_03.pdf` de **191 páginas**:

- **Integridad del manuscrito base:** la comparación textual (`pdftotext` + `diff -u`) de las páginas físicas 3 a 172 respecto de `/home/dbaez/tesis_maestria/main.pdf` arrojó diferencia nula (`DIFF_EXIT=0`).
- **Bibliografía:** Biber resolvió 108 claves bibliográficas en la sección 0 (`Found 108 citekeys in bib section 0`), incorporando `[98]`–`[108]` sin errores ni referencias indefinidas.
- **Maquetación y revisión visual:** tras el ajuste inicial de `babel-spanish` (`\,\%` fuera del modo matemático) y el redimensionamiento de `tab:ea_comparacion_pronostico` (`\scriptsize`, `\setlength{\tabcolsep}{3.5pt}`, `\sloppy`) junto con el corte permitido en `mamani2026eaarequipa` (`{PM2.5}/\hspace{0pt}{PM10}`), desaparecieron los desbordamientos horizontales de la tabla y de la entrada `[105]`, verificado visualmente en la página física 177 (*Tabla 3.1*, página impresa 176) y la página física 191 (`[105]`–`[108]`, página impresa 190).
- **Estado del repositorio oficial:** `/home/dbaez/tesis_maestria` permanece limpio y sin modificaciones.
