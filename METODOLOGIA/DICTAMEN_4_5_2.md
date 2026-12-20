# Dictamen científico, técnico y documental independiente — Propuesta de §4.5.2 (Configuración meteorológica e interfaz con el transporte químico)

**19 de diciembre de 2026 · Para discusión con el investigador.**

**Objeto evaluado:** `METODOLOGIA/PROPUESTA_4_5_2.md` (sin modificaciones; no se alteró la propuesta ni el manuscrito).

**Base del manuscrito:** `capitulos/03_metodologia.tex`, con §4.5.1 incorporada. El encabezado de la propuesta cita `15a5dd4`, que no contiene §4.5.1; el árbol de trabajo del manuscrito contiene la versión revisada de §4.5.1 (HEAD `bc4c7d5` y cambios sin confirmar en `capitulos/03_metodologia.tex`). Véase E2.

**Fuentes cotejadas (solo lectura):** `PIPELINE_CIENTIFICO_WRF_CHIMERE.md` (§§3–7, 19 y 21), `argencon_2026_final.pdf` (§III.A y referencias), `CHIMEREdoc_v2023.pdf` (§3.7), `WRF_TechNote_Jan2019.pdf` (§§1.2 y 2.1), `chimere_v2023r3.tar.gz` (`meteo-prepwrf.F90`, `calc_turb.F90`, `interp_tools.F90`), `METODOLOGIA/INCORPORACION_4_5_1.md` y `bibliografia/referencias.bib` de la memoria.

**Restricciones respetadas:** no se ejecutaron simulaciones ni se reconstruyeron experimentos; no se modificó la propuesta ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.5.3.

---

## 1. Valoración general

La propuesta es **fiel a los registros locales y técnicamente sólida**. La prosa describe la cadena GDAS/FNL → WPS → REAL → WRF → interfaz CHIMERE sin afirmar equivalencias no comprobadas; la tabla de seis esquemas coincide con los registros históricos y con ARGENCON 2026; y las reservas sobre el calentamiento, la campaña de 2024 y la presión en coordenada híbrida están bien planteadas.

No se comprueban **errores científicos o técnicos** en la prosa ni en la tabla. Se comprueban **dos errores documentales** (un localizador de página y la base del manuscrito), varias **precisiones técnicas y de atribución**, limitaciones documentales reales que la propuesta ya reserva y sugerencias editoriales opcionales.

---

## 2. Clasificación de hallazgos

### A. Errores comprobados

**Científicos o técnicos: ninguno.**

**Documentales: dos.**

- **E1 · Localizador de WRF §1.2.** La propuesta (§4.4) conserva «WRF §1.2, p. 3 (PDF 20)». En el archivo local `WRF_TechNote_Jan2019.pdf`, §1.2 comienza en la **página impresa 3 / PDF 17**; el PDF 20 corresponde a la página impresa 6, continuación de §1.2. La misma formulación aparece en `IA/C7/CODEX/consolidacion/INVENTARIO_EXPERIMENTAL_C7.md` y en `PROPUESTA_4_5_1.md`. **Corrección:** «§1.2, p. 3 (PDF 17)» si se cita el inicio, o «§1.2, pp. 3–6 (PDF 17–20)» si se cita la sección completa. No afecta a la prosa propuesta, que no contiene localizadores.
- **E2 · Base del manuscrito.** El encabezado de la propuesta dice «Base del manuscrito: `15a5dd4`, con §§4.3.1–4.3.2 incorporadas definitivamente». `15a5dd4` es un ancestro que no contiene §4.5.1; la incorporación de §4.5.1 corresponde a `bc4c7d5` («Incorpora el diseño de simulaciones, dominios y períodos en §4.5.1»). El árbol de trabajo contiene además cambios sin confirmar en `capitulos/03_metodologia.tex` que corresponden a la versión revisada de §4.5.1. **Corrección:** actualizar la base al estado que el investigador consolide, con §4.5.1 incluida. No afecta a la prosa, que sí es coherente con la §4.5.1 del árbol de trabajo.

### B. Precisiones necesarias

1. **P1 · Atribución de la confirmación del investigador.** `INCORPORACION_4_5_1.md` registra que el investigador confirma el **mismo dominio geográfico** y aprueba la revisión editorial y la figura A; las demás características comunes (versiones, 9 km, 220×200, 50 hPa, 15 capas, 998/300 hPa, forzamiento horario) se describen como «documentadas comunes». La propuesta (§3 y §1) habla de «la configuración común de los dieciséis períodos confirmada por el investigador en §4.5.1». Conviene no atribuir a esa confirmación la totalidad de la configuración. **Reformulación sugerida:** «la configuración común documentada para los dieciséis períodos y el dominio geográfico común confirmado por el investigador en §4.5.1». La tabla única de esquemas físicos se sostiene por la convergencia de los registros históricos y ARGENCON; la confirmación del dominio es un fundamento complementario, no la prueba de las opciones físicas.
2. **P2 · Reparto WPS/REAL en la interpolación.** La prosa dice que WPS «interpoló las variables sobre la malla de WRF» y que REAL «generó el estado inicial». WPS `metgrid` interpola **horizontalmente** a la malla de WRF y escribe `met_em` en los niveles de presión; REAL completa la **interpolación vertical** a los niveles eta de WRF y genera `wrfinput_d01`/`wrfbdy_d01` (`PIPELINE`, §§4–5). **Precisión:** «WPS interpoló horizontalmente las variables sobre la malla de WRF; REAL completó la interpolación vertical y generó el estado inicial…». La descripción de REAL se documenta para 2019–2020; los registros de 2024 quedan reservados en §5.
3. **P3 · Alturas y presión reconstruida.** La prosa dice que la interfaz «obtuvo las alturas a partir del geopotencial», y el expediente (§4.3) dice «Calcula alturas a partir de PH + PHB». En `meteo-prepwrf.F90` (ll. 1183–1196), la altura de masa se obtiene de `PH + PHB` **y** de una interpolación en log-presión entre interfaces que usa `plim_wrf`/`pres_wrf`, es decir, la presión reconstruida. La reserva sobre la coordenada híbrida alcanza también a las alturas, no sólo a la presión y a la temperatura. **Precisión:** añadir «y la presión reconstruida» o extender explícitamente la reserva de la coordenada híbrida a las alturas. La temperatura sí menciona la presión reconstruida en el expediente.
4. **P4 · Precipitación: referencia temporal.** El código (`meteo-prepwrf.F90`, ll. 1280–1296) calcula `m_lspc = lspc_wrf − wrf_lsp0` y `m_copc = copc_wrf − wrf_cop0`, donde `wrf_lsp0`/`wrf_cop0` se fijan en el primer estado del archivo WRF (`itimeslot == 0`). La interfaz transmite precipitación acumulada desde ese primer estado; CHIMERE forma los incrementos horarios en `locvalues`. La frase «diferencias temporales de las acumulaciones» es correcta en sentido amplio, pero si se quiere precisión conviene decir «respecto del primer estado del archivo». No es un error.
5. **P5 · Cita del marcador de malla.** El código (`meteo-prepwrf.F90`, l. 637) imprime «WRF and CHIMERE are using **the** same horizontal grid». La propuesta (§4.3) y `PIPELINE` §7.3 citan «using same horizontal grid», sin «the». Es una precisión documental menor; la prosa no cita el marcador.

### C. Limitaciones documentales reales (pendientes de cluster)

1. **Archivos FNL y WPS de septiembre de 2024.** El `PIPELINE` documenta 2019–2020 (ds083.3, 0,25°, seis horas, 2924 ciclos, WPS 4.1, `namelist.wps`, 32 niveles `met_em` y 4 de suelo). ARGENCON §III.A confirma GDAS/FNL 0,25°, forzamiento de borde cada seis horas y WPS con geogrid/ungrib/metgrid, pero no identifica los archivos GRIB2, la versión de WPS ni el `namelist.wps` de 2024. La reserva de §5 es correcta.
2. **Parámetros complementarios de ejecución de 2024.** Los `rsl.out.0000` y namelists históricos documentan los seis esquemas y los parámetros secundarios (radiación cada 10 min, PBL/cúmulos cada paso, `icloud=1`, 21 categorías de uso del suelo, física urbana desactivada, hielo marino fraccional). Los registros equivalentes de 2024 no están en los artefactos locales. La reserva es correcta.
3. **Fechas de REAL/WRF, reinicios y calentamiento de los dieciséis períodos.** El registro histórico indica `restart=.false.` y salida de reinicio configurada cada 1440 min, pero la ejecución principal no inició desde `wrfrst`; ese intervalo de escritura no establece un calentamiento uniforme ni prueba reinicios diarios. Los registros parciales anteriores a E01/E10 y la diferencia de E03 no bastan para fijar una regla común. La propuesta hace bien en no fijar un período uniforme y en reservar la comprobación.
4. **Interfaz aplicada por período.** El código y el parfile histórico documentan `online=0`, `idiagblh=0`, `idiagflux=0`, `accurmet=low → iwmet=1`, la lectura de PBLH/UST/flujos y el cálculo de `Kz` por CHIMERE. Faltan el cotejo de `prepwrf.nml`, parfiles y código compilado de cada período, la continuidad de los 25 estados horarios y la aplicación concreta de los indicadores de diagnóstico. La reserva de §5 es correcta.
5. **Equivalencia de la presión con la coordenada híbrida.** La interfaz implementa `p = ZNU·(PSFC − P_TOP) + P_TOP` en niveles de masa y `ZNW` en interfaces (`calc_pres_plim`, ll. 1099–1125; `sigmh_wrf = ZNU`, `sigmf_wrf = ZNW`, ll. 444–445 y 750–751). Con `hybrid_opt=2`, la coordenada híbrida de WRF es `p_d = B(η)(p_s − p_t) + [η − B(η)](p0 − p_t) + p_t` (WRF Tech Note, §2.1, ec. 2.2, p. impresa 8 / PDF 22), que no coincide en general con `η(p_s − p_t) + p_t`. La propuesta **acierta** al decir que queda por cotejar la equivalencia con `P + PB` y al no atribuir identidad entre ambas representaciones. Es una limitación técnica real, no un error de la propuesta.
6. **REAL en 2024.** ARGENCON no menciona REAL; el `PIPELINE` lo documenta para 2019–2020. La descripción de la prosa es el procedimiento estándar y la configuración común fue confirmada por el investigador, pero los registros de REAL de 2024 quedan pendientes. La comprobación de §5 («Contrastar fechas de REAL y WRF…») cubre esta limitación.

### D. Sugerencias editoriales opcionales

1. **S1 · Alcance de ARGENCON en la oración de la tabla.** La oración «parametrizaciones físicas de WRF empleadas en las reconstrucciones y descritas en el trabajo de ARGENCON» es verdadera para las denominaciones, pero puede sugerir que ARGENCON documenta las reconstrucciones históricas. Conviene precisar que ARGENCON §III.A documenta septiembre de 2024 y los `rsl.out.0000` históricos documentan 2019–2020, y que la tabla común se funda en su convergencia. La §4.2 de la propuesta ya lo dice.
2. **S2 · Citas de documentación técnica.** Si se desea, la descripción del núcleo no hidrostático y de la interfaz puede citar la nota técnica WRF (Skamarock et al., 2019) y la documentación de CHIMERE v2023r3 (o las referencias [4], [11] y [12] de ARGENCON). Es opcional: las claves actuales (`ncep2015gdasfnl`, `baezrincon2026argencon`) son suficientes para la configuración y la propuesta evita introducir claves nuevas.
3. **S3 · Rutas relativas.** `paraguay/informe_avance_wrf_chimere_2019_2020.pdf` y `paraguay/analisis_E01_E15/ARQUITECTURA_PIPELINES.md` existen bajo `/home/dbaez/paraguay/...`, no bajo la raíz del repositorio (`/home/dbaez/investigacion_tesis`). Conviene usar rutas absolutas o indicar la base.
4. **S4 · `\cite`.** Sustituir `[ncep2015gdasfnl]` y `[baezrincon2026argencon]` por `\cite{...}` al incorporar; ambas claves existen en `bibliografia/referencias.bib`. La propuesta ya lo anuncia.
5. **S5 · Leyenda de la tabla.** «Configuración común de las simulaciones» en lugar de «Configuración de las simulaciones propias» refleja mejor las dos campañas; opcional. La fila combinada «Radiación de onda corta y larga | RRTMG» es correcta y coincide con las seis filas propuestas; el expediente ya distingue `ra_lw_physics` y `ra_sw_physics`.

---

## 3. Continuidad con §4.5.1 y deslinde con §4.5.3 (punto 1)

**Conforme, con E2 y P1.**

- La prosa no repite versiones, extensión del dominio ni dimensiones de las mallas: remite correctamente a §4.5.1. Es coherente con el texto de §4.5.1 del árbol de trabajo: WRF 4.3.3, CHIMERE v2023r3, dominio regional, 9 km, 220×200 puntos escalonados, 219×199 celdas de masa, 44 capas/45 interfaces, techo de 50 hPa, 15 capas CHIMERE, 998/300 hPa, forzamiento horario fuera de línea y salidas diarias de 24 registros.
- No hay conflicto notacional: la prosa no introduce ecuaciones ni símbolos que compitan con §4.5.1. Los símbolos de código del expediente (`ZNU`, `ZNW`, `P_TOP`, `PSFC`, `PH`, `PHB`) quedan fuera de la prosa.
- El deslinde con §4.5.3 es claro: la propuesta declara que los inventarios de emisiones y las condiciones iniciales y de contorno químicas corresponden a §4.5.3, y en §5 distingue el calentamiento meteorológico de la inicialización química. No describe emisiones, especiación, BC/IC químicos ni remoción.
- La propuesta no invade §4.5.4/§4.5.5 ni Resultados: no presenta productos simulados, operadores de comparación, figuras ni cifras empíricas. Reserva los detalles de productos y marcas horarias para las secciones siguientes.
- **E2:** la base `15a5dd4` del encabezado no contiene §4.5.1. **P1:** la confirmación del investigador registrada es del dominio geográfico común, no de la totalidad de la configuración.

---

## 4. Configuración meteorológica y seis esquemas físicos (punto 2)

**Conforme.**

| Elemento | Registro local | Veredicto |
|---|---|---|
| Forzamiento | NCEP GDAS/FNL, ds083.3 (d083003), rama Analysis, 0,25°, ciclos 00/06/12/18 UTC, GRIB2 `gdas1.fnl0p25...`; 2924 ciclos 2019–2020 y `2021010100` aparte (`PIPELINE` §§3, 21) | **Coincide** |
| ARGENCON | «NCEP GDAS/FNL 0.25°» y «6-hourly meteorological boundary conditions»; WPS con geogrid, ungrib y metgrid; dominio único no hidrostático, 9 km, 220×200, 45 niveles/50 hPa, salidas horarias (§III.A) | **Coincide** |
| WPS | WPS 4.1, `namelist.wps`, `interval_seconds=21600`, 220×200, 9 km, Lambert; `met_em` cada seis horas, 32 niveles atmosféricos y 4 de suelo; `mod_levs`; árbol continuo y subconjuntos episódicos (`PIPELINE` §§4, 21) | **Coincide** |
| REAL | `real_nO.exe`, 20 MPI, `met_em` → `wrfinput_d01`/`wrfbdy_d01`, marcador `SUCCESS COMPLETE REAL`; `restart=.false.`, salida de reinicio cada 1440 min sin reinicio inicial (`PIPELINE` §§5, 6.1) | **Coincide** |
| Dinámica y salida | Núcleo ARW no hidrostático, `hybrid_opt=2`, paso adaptativo 30/10/50 s, +5 %, CFL 1,2/0,84, alineación al instante de salida, `history_interval=60`, 24 registros/archivo (`PIPELINE` §§6.1, 6.3) | **Coincide** |
| Seis esquemas | Thompson (`mp_physics=8`), Tiedtke modificado (`cu_physics=6`), RRTMG LW/SW (`ra_lw_physics=4`, `ra_sw_physics=4`), MYJ (`bl_pbl_physics=2`), Janjic/Eta similarity (`sf_sfclay_physics=2`), Noah (`sf_surface_physics=2`) (`PIPELINE` §6.2; ARGENCON §III.A) | **Coincide** |

La tabla de la propuesta tiene seis filas y combina RRTMG LW/SW en una sola, lo que coincide con la enumeración de ARGENCON. Los identificadores del *namelist* se conservan en el expediente §4.2 y no se trasladan a la prosa, como corresponde.

**Precisión P2:** la prosa atribuye a WPS la interpolación «sobre la malla de WRF»; conviene decir «horizontalmente» y atribuir a REAL la interpolación vertical. **P4:** la precipitación se obtiene por diferencia respecto del primer estado del archivo WRF, no necesariamente entre estados consecutivos.

---

## 5. Rigor técnico de la interfaz WRF–CHIMERE (punto 3)

### 5.1 Presión (`calc_pres_plim`) frente a `hybrid_opt=2`

- `calc_pres_plim` (`meteo-prepwrf.F90`, ll. 1099–1125): `pstar = PSFC − P_TOP`; `pres_wrf = sigmh_wrf·pstar + P_TOP` (l. 1109); `plim_wrf = sigmf_wrf·pstar + P_TOP` (l. 1121). `sigmh_wrf` y `sigmf_wrf` son `ZNU` y `ZNW` (ll. 444–445 para `wrfinput`; ll. 750–751 para `wrfout`). La fórmula que cita la propuesta es **exacta**.
- La nota técnica WRF (§2.1, ec. 2.2, p. impresa 8 / PDF 22) define la coordenada híbrida como `p_d = B(η)(p_s − p_t) + [η − B(η)](p0 − p_t) + p_t`. La interfaz usa `η(p_s − p_t) + p_t`; la diferencia es `[η − B(η)](p0 − p_t)` (equivalente a `(B − η)(p_s − p0)`). Con `hybrid_opt=2` no hay igualdad automática con `P + PB`.
- La propuesta **no afirma equivalencia**: dice que «queda por cotejar su equivalencia con la presión diagnóstica P + PB» y que «evita atribuir identidad entre ambas representaciones». La prosa sólo describe que la interfaz reconstruyó las presiones a partir de las coordenadas verticales y la presión superficial. **Conforme.** La comprobación pendiente de §5 es la adecuada.

### 5.2 Alturas, temperatura, vientos y precipitación

- **Alturas** (ll. 1183–1196): `orog = (PH(1) + PHB(1))/g`; `z1`/`z2` de `PH + PHB`; `dz` por interpolación en log-presión con `plim_wrf`/`pres_wrf`; `alti_wrf = z1 + dz − orog`. La descripción «a partir del geopotencial» es verdadera pero incompleta: la altura depende también de la presión reconstruida. **Precisión P3.**
- **Temperatura** (l. 1227): `temp_wrf = (T + 300)·(pres_wrf/p00)^(R/cp)`. `T + 300` es temperatura potencial; la conversión a temperatura del aire usa la presión reconstruida. La prosa («transformó la temperatura potencial en temperatura del aire») y el expediente (§4.3: «T + 300 y presión reconstruida») son correctos.
- **Vientos**: `do_uv_rot_sm` (`interp_tools.F90`, ll. 812–847) promedia U/V escalonados a la malla de masa y los rota a componentes geográficas; `do_uv_rot_2d` (l. 1322) rota los vientos de 10 m. La descripción de la propuesta es correcta.
- **Precipitación** (ll. 1280–1296): `wrf_lsp0`/`wrf_cop0` se fijan en `itimeslot == 0`; `m_lspc = lspc_wrf − wrf_lsp0`, `m_copc = copc_wrf − wrf_cop0`. El comentario del código indica que la interfaz pasa precipitación acumulada y CHIMERE interpola la acumulada hasta la hora siguiente. La frase «diferencias temporales de las acumulaciones» es correcta en sentido amplio; **precisión P4**: la referencia es el primer estado del archivo.

### 5.3 Malla horizontal común, adaptación vertical y flujos/capa límite

- **Malla horizontal:** `test_wrf_grid` fija `iwrfgrid`; el log imprime «WRF and CHIMERE are using the same horizontal grid» (l. 637) y `PIPELINE` §7.3 confirma que no se activó el remapeo horizontal genérico. La prosa («sin remapeo horizontal adicional») es correcta. **P5:** la cita del expediente omite «the».
- **Adaptación vertical:** `calc_hlay_w` (`calc_turb.F90`, ll. 786–826) interpola alturas y velocidad vertical en presión; `layave` (`interp_tools.F90`, ll. 928–982) promedia por espesores de intersección con integración trapezoidal. `PIPELINE` §7.3 confirma la transferencia 44 → 15 capas. La descripción de la propuesta es correcta; no es una mera extracción de niveles.
- **Unidades:** `met2chim` convierte a las unidades internas de CHIMERE (`PIPELINE` §7.3). **Conforme.**
- **Flujos y capa límite:** el parfile histórico fija `online=0`, `idiagblh=0`, `idiagflux=0` (`PIPELINE` §13). El código lee `PBLH` (ll. 842–848), `UST` (ll. 825–831), `HFX` (ll. 834–840) y `LH` cuando están presentes; CHIMERE calcula `Kz` en `calc_Kz` (`calc_turb.F90`, ll. 852–944). `accurmet=low` se traduce a `iwmet=1` (`PIPELINE` §7.3). La descripción de la propuesta es correcta.

---

## 6. Calentamiento y comprobaciones pendientes (punto 4)

**Conforme.**

- No hay evidencia local de un intervalo uniforme de calentamiento. El `restart=.false.` y el intervalo de salida de reinicio de 1440 min no establecen un calentamiento común ni prueban reinicios diarios. Los registros parciales anteriores a E01/E10 y la ventana de análisis de E03 no fijan por sí solos una regla. La decisión de no fijar un período uniforme es **pertinente**.
- Las comprobaciones reservadas para la recuperación de cluster son válidas y están bien dirigidas:
  1. manifiesto, nombres/tiempos GRIB2, versión de WPS y `namelist.wps` de 2024;
  2. namelists y `rsl.out.0000` de los dieciséis períodos para paso adaptativo, intervalos de parametrizaciones y opciones secundarias;
  3. fechas de REAL/WRF, reinicios y criterios de inclusión de horas, distinguiendo el calentamiento meteorológico de la inicialización química de §4.5.3;
  4. `prepwrf.nml`, parfiles, código compilado y registros por período; continuidad de estados horarios, indicadores de diagnóstico y equivalencia de la presión con la coordenada híbrida.
- La advertencia sobre la diferencia entre período simulado y período analizado de E03, y sobre los registros parciales, es lógica y no introduce cautelas redundantes. La propuesta no confunde la cadencia de análisis de seis horas, el paso de integración y la frecuencia horaria de salida.

---

## 7. Bibliografía y localizadores (punto 5)

**Claves conformes.**

- `ncep2015gdasfnl` existe en `bibliografia/referencias.bib` (National Centers for Environmental Prediction et al., 2015; NCEP GDAS/FNL 0.25 Degree Global Tropospheric Analyses and Forecast Grids; DOI 10.5065/D65Q4T4Z). Está empleada en §4.2.3 y verificada en `PROPUESTA_4_2_3.md`. **Conforme.**
- `baezrincon2026argencon` existe (Báez, Diego y Rincón, Ángel; ARGENCON 2026; trabajo presentado, VIII Congreso IEEE ARGENCON 2026, Córdoba, 11–13 de noviembre). El PDF local confirma título, autores y §III.A. **Conforme.**
- Las referencias [4], [5] y [6]–[10] de ARGENCON identifican la nota técnica ARW, el producto FNL y los antecedentes de Thompson, Tiedtke modificado, RRTMG, Janjic y Noah. La propuesta acierta al no trasladarlas automáticamente al capítulo 4.
- La prosa **no contiene localizadores de página ni detalles de auditoría**: sólo cita las dos claves y remite a la tabla. **Conforme.**
- En el expediente, el localizador de WRF §1.2 «PDF 20» es incorrecto (E1); el de CHIMERE §3.7, p. 26 es correcto para las notas 7–8 sobre `idiagblh`/`idiagflux` (el encabezado de §3.7 está en la p. 25). El rango `meteo-prepwrf.F90` ll. 1100–1265 es adecuado para `calc_pres_plim` y la parte pertinente de `convert_wrf_fields`.

---

## 8. Separación de unidades y alcance (punto 6)

**Correcta.**

- La propuesta se limita a §4.5.2: configuración meteorológica, inicialización/laterales, opciones físicas, resolución temporal y transferencia a CHIMERE.
- No invade §4.5.3: no describe inventarios de emisiones, especiación, condiciones químicas iniciales/laterales ni remoción; sólo declara que corresponden a §4.5.3 y distingue el calentamiento meteorológico de la inicialización química.
- No invade §4.5.4/§4.5.5 ni Resultados: no presenta productos simulados, operadores de comparación, figuras ni cifras empíricas; reserva los detalles de productos y marcas horarias.
- No invade §4.3.3–§4.3.5: no trata estabilidad instrumental, representatividad, contraste espacial de registros ni agregación horaria/admisibilidad.
- La tabla es de configuración, no de resultados; la única cifra de integración en el expediente (paso adaptativo, 24 registros por archivo) es trazabilidad operativa, no un hallazgo empírico.

---

## 9. Cierre

La propuesta puede incorporarse tras corregir **E1** (localizador WRF: PDF 17, no 20), **E2** (base del manuscrito con §4.5.1) y atender **P1–P5** (atribución de la confirmación del investigador, reparto WPS/REAL, alturas y presión reconstruida, referencia temporal de la precipitación y cita del marcador de malla). Las limitaciones de la Sección C quedan correctamente reservadas para la recuperación de cluster, y las sugerencias S1–S5 son opcionales.

No se modificó la propuesta original ni el manuscrito; no se realizaron commits ni pushes; no se inició §4.5.3.

*Dictamen detenido para discusión con el investigador.*
