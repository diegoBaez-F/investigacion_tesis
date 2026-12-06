# Informe de incorporación oficial — Sección 3.4 del Estado del arte

## 1. Referencia de incorporación y autoría de agentes

- **Sección incorporada:** `3.4 Integración física y estadística: aportes y fallos documentados` (`\section{Integración física y estadística: aportes y fallos documentados}`, etiqueta `sec:ea_integracion_fisica_estadistica`, p. impresa 178 / p. física 179) y **Tabla 3.2** (`tab:ea_integracion_fisica_estadistica`, p. impresa 183 / p. física 184).
- **Base oficial de `/home/dbaez/tesis_maestria`:** `ea39bd6`.
- **Expediente de origen en `/home/dbaez/investigacion_tesis`:** `ESTADO_DEL_ARTE/REDACCION/SECCION_04/ANTIGRAVITY/NEON/` (`1b44c1a`), validado independientemente por Codex (`2b01c2d`).
- **Identificación de agentes:** **Antigravity Hydrogen High** como agente responsable de la redacción original de la sección 3.4, y **Antigravity Hydrogen Medium** como agente responsable del refinamiento (`R34-01`–`R34-22`) y de la incorporación oficial; `NEON/` se conserva exclusivamente como nombre histórico de directorio.
- **Archivos modificados en `/home/dbaez/tesis_maestria`:**
  - `capitulos/03_estado_del_arte.tex` (anexión íntegra de la sección 3.4 preservando §§3.1–3.3).
  - `bibliografia/referencias.bib` (anexión de 17 claves nuevas `[109]`–`[125]`, alcanzando 125 claves resueltas sin duplicados).
  - `ESTADO_TESIS.md` (registro de incorporación oficial de la sección 3.4 y la Tabla 3.2).
  - `main.pdf` (compilación oficial de **201 páginas**).

## 2. Precisiones localizadas resueltas antes de incorporar

Antes de integrar la sección en el manuscrito oficial se resolvieron cinco precisiones en `COMPOSICION_EA_03_04.tex` y se sincronizó `REGISTRO_AFIRMACIONES_EA_03_04.tsv`:

1. **Glahn y Lowry (`glahnlowry1972c7`, prosa, Tabla 3.2 y `EA34-04`):** se sustituyó la exigencia categórica de recalibración por la formulación exacta de que *puede requerir recalibración* cuando se modifica el sistema numérico subyacente (`posible recalibración ante cambios de ciclo` en la Tabla 3.2).
2. **Bertrand y col. (`bertrand2023eacams`, Tabla 3.2 y `EA34-04`):** se corrigió la redacción «reduce −37 %» en la Tabla 3.2 por `reduce el RMSE medio diario de PM2,5 un 37 % en Europa`, y en `EA34-04` se separó la reducción frente a la mediana cruda de CAMS (`37/31/22 %`) del contraste paralelo con los modelos locales ajustados sobre 2018.
3. **Aira (`aira2026eabuenosaires`, Tabla 3.2):** se sustituyó «TROPOMI nulo» por `sin mejora incremental apreciable de TROPOMI bajo el protocolo evaluado`.
4. **Hettige y col. (`hettige2024eaairphynet`, Tabla 3.2):** se conservó explícitamente la excepción `PM2.5-GNN` en el fallo de concatenación tabular del viento (`Concatenar viento degrada comparadores tabulares salvo PM2.5-GNN`).
5. **Petetin e Ivatt (`petetin2022eamos`, `ivattevans2020eageoschem`, prosa, Tabla 3.2 y `EA34-05`):** se delimitaron los resultados categóricos de Petetin a los umbrales de \(\mathrm{O}_3\) evaluados (`>60` y `>90 ppbv` sobre máximos diarios y móviles, con tasas de acierto `H=0,30/0,00` en `GBM` frente a `0,51/0,12` en `PERS(1)` y `0,47/0,13` en `QM` y `F=0,02` en `60 ppbv`), y se precisaron las métricas `R`, `RMSE` y `NMB` en los experimentos geográficos de retención de sitios de Ivatt y Evans (tablas 2–3 y §6, Cabo Verde y Neumayer). Adicionalmente, se retiraron las llaves de `babel-spanish` alrededor de `>` (`\(>60\)`, `\(>90\,\mathrm{ppbv}\)`).

## 3. Verificación técnica de compilación e integridad

- **Compilación XeLaTeX/Biber:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` finalizó con código `0`, generando `/home/dbaez/tesis_maestria/main.pdf` de **201 páginas** y resolviendo **125 claves bibliográficas** en la sección 0 (`Found 125 citekeys in bib section 0`).
- **Etiquetas y referencias cruzadas verificadas en `.aux`:**
  - `sec:ea_integracion_fisica_estadistica` $\to$ `{3.4}{178}`
  - `tab:ea_integracion_fisica_estadistica` $\to$ `{3.2}{183}`
  - `eq:c7_cadena_fisica` $\to$ `{2.209}{154}`, `fig:c7_riesgos_informacion` $\to$ `{2.27}{158}`, `eq:c7_elegibilidad` $\to$ `{2.213}{158}`, `eq:c7_varianza_pareada` $\to$ `{2.214}{160}`.
- **Integridad textual del contenido previo:** considerando explícitamente el desplazamiento de `+1` página en el cuerpo del documento ocasionado por el paso del índice general de una a dos páginas, el cotejo página a página mediante `pdftotext` entre el `main.pdf` previo (`ea39bd6`, páginas físicas 3–178) y el compilado (páginas físicas 4–179, excluyendo el texto añadido de 3.4 desde el encabezado `3.4.` en la p. impresa 178) confirmó **cero modificaciones textuales reales** en §§1–3.3 (las únicas 12 diferencias detectadas en la comparación automática corresponden exclusivamente al dígito del número de página en pie de página adherido por `pdftotext` al final de palabras cortadas por guion, p. ej. `pondera12` $\to$ `pondera13`).
- **Composición visual y legibilidad:** cero `Overfull \hbox` nuevos en prosa, en la Tabla 3.2 y en las entradas `[109]`–`[125]`; la inspección visual de las páginas físicas `180`, `184` (Tabla 3.2) y `185` confirmó márgenes equilibrados, reglas `booktabs` limpias y legibilidad íntegra de las cuatro filas comparativas.
