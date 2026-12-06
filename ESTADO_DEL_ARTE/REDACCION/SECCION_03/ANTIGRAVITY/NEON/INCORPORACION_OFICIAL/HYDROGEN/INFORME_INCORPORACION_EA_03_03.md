# Informe de incorporación oficial — Sección 3.3 del Estado del arte

## 1. Referencia de incorporación

- **Sección incorporada:** `3.3 Predicción del registro observado y alcance de la habilidad` (`\section{Predicción del registro observado y alcance de la habilidad}`, etiqueta `sec:ea_prediccion_registro`, página impresa 172 / página física 173) y **Tabla 3.1** (`tab:ea_comparacion_pronostico`, página impresa 177 / página física 178).
- **Base oficial de `/home/dbaez/tesis_maestria`:** `9cb1376`.
- **Expediente de origen en `/home/dbaez/investigacion_tesis`:** `ESTADO_DEL_ARTE/REDACCION/SECCION_03/ANTIGRAVITY/NEON/` (`8fda104`), validado independientemente por Codex (`ae17793`).
- **Archivos modificados en `/home/dbaez/tesis_maestria`:**
  - `capitulos/03_estado_del_arte.tex` (anexión íntegra de la sección 3.3 preservando las secciones 3.1 y 3.2 previas).
  - `bibliografia/referencias.bib` (anexión de 11 claves nuevas `[98]`–`[108]`, alcanzando 108 claves resueltas sin duplicados).
  - `ESTADO_TESIS.md` (registro de incorporación oficial de la sección 3.3 y la Tabla 3.1).
  - `main.pdf` (compilación oficial de **192 páginas**).

## 2. Precisiones localizadas resueltas antes de incorporar

Antes de integrar los archivos en el manuscrito oficial se aplicaron tres precisiones en `COMPOSICION_EA_03_03.tex` y se sincronizó `REGISTRO_AFIRMACIONES_EA_03_03.tsv`:

1. **Montalvo y col. (`montalvo2022ealima`, Tabla 3.1 y `EA33-04`):** se precisó en la columna *Blanco y soporte* que el promedio de `+1` a `+6 h` corresponde a **errores por horizonte** (`\mathrm{PM}_{2{,}5} (prom. errores +1 a +6 h)`) y no a concentraciones promediadas.
2. **Berlinghieri y col. (`berlinghieri2026eadecision`, prosa y `EA33-11`):** se definieron explícitamente \(C(h)\) como concentración observada y \(H_f\) como la hora elegida mediante el pronóstico (con desempate uniforme entre mínimos pronosticados), distinguiendo la **pérdida individual del día** \(C(H_f)-\min_h C(h)\) respecto del **\(\mathrm{MEE}\) agregado** (su promedio en \(\mu\mathrm{g}\,\mathrm{m}^{-3}\) sobre la colección de días con excedencia observada).
3. **Carlés y col. 2024 (`carles2024eaamaru`, prosa, Tabla 3.1 y `EA33-03`):** se sustituyó la afirmación de ausencia categórica («no se separa» / «Sin validación separada») por la formulación documental exacta («no se documenta la separación de un conjunto de validación previo a la prueba» y `Val. separada y reloj de cal. sin documentar`), evitando afirmar que la validación separada estuvo necesariamente ausente.

## 3. Verificación técnica de compilación e integridad

- **Compilación XeLaTeX/Biber:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` finalizó con código `0`, generando `/home/dbaez/tesis_maestria/main.pdf` de **192 páginas** y resolviendo **108 claves bibliográficas** en la sección 0 (`Found 108 citekeys in bib section 0`).
- **Etiquetas y referencias cruzadas verificadas en archivos `.aux`:**
  - `sec:ea_prediccion_registro` $\to$ `{3.3}{172}`
  - `tab:ea_comparacion_pronostico` $\to$ `{3.1}{177}`
  - `eq:c6_regla_procedencia` $\to$ `{2.208}{152}`
  - `eq:c7_elegibilidad` $\to$ `{2.213}{157}`
- **Integridad textual del contenido previo:** la comparación (`pdftotext` + `diff -u`) de las páginas físicas 3 a 172 entre el `main.pdf` previo (`9cb1376`) y el `main.pdf` compilado tras incorporar la sección 3.3 arrojó diferencia nula (`DIFF_EXIT=0`).
- **Composición visual y legibilidad:** se inspeccionaron visualmente las páginas físicas renderizadas `173` (apertura de `3.3` en p. impresa 172), `178` (`Tabla 3.1` en p. impresa 177), `179` (transición limpia al Capítulo 4 en p. impresa 178) y `192` (`[104]`–`[108]` en p. impresa 191), confirmando márgenes balanceados, reglas `booktabs` limpias, legibilidad íntegra de las siete columnas de la Tabla 3.1 y ausencia de desbordamientos horizontales en la nueva sección y su bibliografía.
