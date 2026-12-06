# Informe de cotejo y redacción — Sección 3.4 del Estado del arte

## 1. Objeto y marco de referencia

- **Sección:** 3.4 *Integración física y estadística: aportes y fallos documentados* (`\section{Integración física y estadística: aportes y fallos documentados}`, etiqueta `sec:ea_integracion_fisica_estadistica`).
- **Estructura aprobada:** `ESTADO_DEL_ARTE/ESTRUCTURA/CODEX/ESTRUCTURA_ESTADO_DEL_ARTE.md` (§3.4) y `ESTADO_DEL_ARTE/ESTRUCTURA/CODEX/MATRIZ_ARGUMENTAL_ESTADO_DEL_ARTE.tsv` (`EA-EST-13` a `EA-EST-16`), commit `1f7cba2` de `investigacion_tesis`.
- **Manuscrito base consultado:** `/home/dbaez/tesis_maestria` (con §§3.1–3.3 ya incorporadas y 108 entradas bibliográficas en `bibliografia/referencias.bib`; el manuscrito oficial no fue modificado).
- **Fuentes de investigación integradas:** `EA5` (`INVESTIGACION_EA5.md`, `CORRECCIONES_EA5.md`, `MATRIZ_EVIDENCIA_EA5.tsv`, `REGISTRO_FUENTES_EA5.tsv`), `EA6` (`INVESTIGACION_EA6.md`, `MATRIZ_SINTESIS_EA6.tsv`), antecedentes pertinentes de `EA3` y `EA4`, y verificación directa de portadas, tablas, cifras y localizadores en los PDF primarios de `/home/dbaez/biblioteca_tesis/`.

## 2. Entregables generados

En `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/ANTIGRAVITY/NEON/`:

1. `COMPOSICION_EA_03_04.tex`: prosa continua de la sección `\section{Integración física y estadística: aportes y fallos documentados}` y tabla comparativa selectiva por familia de intervención `tab:ea_integracion_fisica_estadistica` (*Tabla 3.2*).
2. `REFERENCIAS_PROPUESTAS_EA_03_04.bib`: 17 nuevas claves bibliográficas (`[109]`–`[125]`), reutilizando sin duplicar `aira2026eabuenosaires`, `berlinghieri2026eadecision` y `glahnlowry1972c7` ya presentes en `bibliografia/referencias.bib`.
3. `REGISTRO_AFIRMACIONES_EA_03_04.tsv`: trazabilidad de las 10 unidades (`EA34-01` a `EA34-10`) hacia claves bibliográficas, antecedentes (`EA5`, `EA6`, `EA-EST-13`–`EA-EST-16`), localizadores impresos y páginas físicas de PDF verificadas directamente.
4. `PRUEBA_ESTADO_DEL_ARTE_03_04.pdf`: compilación de prueba aislada sobre copia temporal del manuscrito (**200 páginas**).
5. `INFORME_COTEJO_EA_03_04.md` y `SHA256SUMS_EA_03_04.txt`.

## 3. Decisiones científicas, editoriales y cotejos críticos

- **Criterios de lectura (`EA34-01`):** conforme al capítulo 2 (`ecs. (2.209)–(2.214)` y `Fig. 2.27`), se distinguen cuatro propiedades independientes —ganancia predictiva incremental bajo disponibilidad causal `(2.213)`, reducción de sesgo estadístico frente a observaciones independientes, consistencia física específica y atribución mecanística—, sin repetir demostraciones del marco teórico, sin analizar experimentos propios y sin anticipar selección metodológica.
- **Variables atmosféricas en entradas o grafos (`EA34-02`, `EA34-03`):**
  - Se contrasta `AirPhyNet` (`hettige2024eaairphynet`, operador advectivo-difusivo en grafo con ganancia frente a `AirFormer`, omitiendo emisiones primarias, química secundaria y deposición) con el resultado negativo del apéndice A.5 al concatenar viento tabularmente en todos los comparadores salvo `PM2.5-GNN`, vinculándolo como evidencia compatible con el compromiso señal–varianza de `Fig. 2.27` sin presentar el umbral analítico $b^2<1/2$ como regla universal.
  - Se registran `Wang et al. (2020)` (brecha ERA5 offline vs GFS online), `Aira (2026)` (ablación causal en red rala de Buenos Aires con aporte nulo de TROPOMI) e `Hinestroza-Ramírez et al. (2023)` (experimento físico determinista WRF 1 km vs ECMWF en el valle de Aburrá, distinto de una ablación estadística, donde mejora la localización pero persiste `MFB < 0`).
- **Posprocesamiento estadístico MOS (`EA34-04` a `EA34-06`):**
  - Se articula `Glahn y Lowry (1972)` (obsolescencia de calibraciones ante cambios del modelo físico) con `Bertrand et al. (2023)` (MOS global en ventana de 3–14 días sobre red densa europea de CAMS, límites de `OLS` sin regularizar en `Set2`, empeoramiento al derivar máximos diarios desde horarios y subdetección bajo pérdida cuadrática).
  - Se conservan `Petetin et al. (2022)` e `Ivatt y Evans (2020)` explícitamente identificados como estudios en **ozono** (sin transposición numérica a $\mathrm{PM}_{2{,}5}$) para documentar el compromiso entre `nRMSE` continuo, contracción de dispersión y falsas alarmas, así como la caída fuera del dominio de calibración (`ATom`, Cabo Verde, Antártida).
  - Se incluyen `Qiu et al. (2024)` (inversión de jerarquía entre GEOS-Chem/CMAQ y ML satelital según intensidad del humo e integración retrospectiva en bloques espaciales) y `Díaz-Robles et al. (2026)` (aclaración explícita de blancos no comparables $\mathrm{PM}_{10}$ vs $\mathrm{PM}_{2{,}5}$ en la tabla 4 y carácter explicativo en muestra de los GAM).
- **Asimilación y fusión (`EA34-07`):**
  - Se separa estrictamente la ventana de análisis del pronóstico libre en `López-Restrepo et al. (2021)` (citando explícitamente la publicación de 2021 y dejando constancia de que la publicación de 2020 tiene otro DOI pendiente de lectura interior), mostrando el efecto de filtrar los 115 sensores de bajo costo (`R > 0,8`) frente a 255 sin filtrar y la caída de aciertos del `92,0 %` al `57,8 %` al pronosticar a 3 días, en convergencia con `Bocquet et al. (2015)` (disipación en 10–24 h), `Saide et al. (2013)` (subdeterminación química al asimilar `AOD` monocromático, operador `\mathcal{O}_t` de `(2.209)`) y `Fang et al. (2023)` (inflación ad hoc y meteorología MERRA-2).
- **Restricciones físicas, emulación y modelos fundacionales (`EA34-08` a `EA34-10`):**
  - Se acotan `Sturm y Wexler (2020)` (conservación estequiométrica en paso 0D de seis reacciones e interpretación exacta del cálculo ilustrativo de `0,1 %/h` a `72 %/mes`) y `Lyu et al. (2025)` (`FastCTM`: ausencia de conservación global, evaluación frente a CMAQ y compensación frente a tasas internas `IPR` del propio simulador).
  - Se contrasta `Bodnar et al. (2025/arXiv v3)` (`Aurora` evaluado frente a análisis CAMS como referencia, `74 %` de objetivos, `~1,1 s/h` en GPU A100 y aclaración de que `~50 000x` es estimación de orden de magnitud de cómputo extrapolada desde IFS) con `Li et al. (2026)` (evaluación independiente frente a `3 540` estaciones en 2025, `~120 s` / `0,03 GPU-h` en A6000 distinguiendo horas-CPU y horas-GPU no intercambiables, menor sesgo anual en China que su maestro CAMS análisis pero sesgos regionales estacionales compartidos y atenuación de variabilidad/picos), junto con `Berlinghieri et al. (2026)` y `d'Hondt et al. (2026)` (colapso de capa conservativa `2 x 2` sin corrección estructural previa, suavizado bajo MSE frente a difusión y degradación de `12–66 %` en hold-out espacial).
- **Tabla 3.2 (`tab:ea_integracion_fisica_estadistica`):** cuadro de síntesis selectivo organizado por las cuatro familias de intervención (sin repetir listas narrativas), especificando objeto alterado, verificador/comparador, aporte documentado y modo de fallo o límite de atribución.

## 4. Verificación técnica de la prueba compilada

- **Compilación XeLaTeX/Biber:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` ejecutado en copia temporal (`/tmp/prueba_ea_03_04`) finalizó con código `0`, generando `PRUEBA_ESTADO_DEL_ARTE_03_04.pdf` de **200 páginas** y resolviendo **125 claves bibliográficas** (`[1]`–`[125]`) sin referencias indefinidas ni advertencias nuevas en `main.blg`.
- **Etiquetas y referencias cruzadas verificadas en `.aux`:** `sec:ea_integracion_fisica_estadistica` (`3.4`, p. impresa 178 / PDF 179) y `tab:ea_integracion_fisica_estadistica` (`3.2`, p. impresa 182 / PDF 183).
- **Maquetación y revisión visual:** cero `Overfull \hbox` en la prosa de §3.4, en la Tabla 3.2 y en las 17 referencias nuevas (`[109]`–`[125]`), verificado visualmente sobre las páginas físicas renderizadas `179`, `183`, `184`, `198`, `199` y `200`. (La adición de §3.4 al índice general desplazó la numeración de páginas del cuerpo en `+1` página al pasar el índice de una a dos hojas.)
- **Estado del repositorio oficial:** `/home/dbaez/tesis_maestria` permanece limpio y sin modificaciones.
