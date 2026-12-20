# Consolidación científica y editorial de §4.5.2

**Configuración meteorológica e interfaz con el transporte químico**

19 de diciembre de 2026. El investigador aprueba los fundamentos científicos, la redacción en cuatro párrafos y la tabla de seis parametrizaciones físicas de §4.5.2 tras la validación independiente favorable ([DICTAMEN_4_5_2.md](DICTAMEN_4_5_2.md)). Se autoriza la incorporación provisional en `capitulos/03_metodologia.tex` para revisión editorial personal, sin publicación todavía.

**Base real del manuscrito (corrección E2):** commit `bc4c7d5` («Incorpora el diseño de simulaciones, dominios y períodos en §4.5.1») más los cambios locales vigentes sin confirmar en `capitulos/03_metodologia.tex` y `ESTADO_TESIS.md` correspondientes a la corrección editorial de configuración única de §4.5.1, que permanecen íntegros.

---

## 1. Documentos preservados y alcance de la validación

| Original preservado | SHA-256 |
|---|---|
| [PROPUESTA_4_5_2.md](PROPUESTA_4_5_2.md) | `54b1102eb371d395385d014a634085489c8c5e9a67c3ad24a0245e76b825b153` |
| [DICTAMEN_4_5_2.md](DICTAMEN_4_5_2.md) | `51ce861f5effd5a75130a4f0bd61bfc7d58ab3d409d2a8967a933bf0207c1047` |

Se preservan íntegros ambos originales. El dictamen independiente no comprobó errores científicos ni técnicos en la prosa ni en la tabla; identificó dos errores documentales (E1 y E2), cinco precisiones necesarias (P1–P5), seis limitaciones documentales pendientes de `cluster` y cinco sugerencias editoriales opcionales (S1–S5). La atribución de la validación se conserva en este expediente; el manuscrito no incluye nombres de agentes ni identificadores de *namelist*.

---

## 2. Decisiones editoriales aprobadas e implementación

### 2.1 Ajustes aplicados en la prosa y la tabla del manuscrito (`capitulos/03_metodologia.tex`)

| Punto del dictamen | Aplicación exacta en §4.5.2 |
|---|---|
| **P2** (reparto WPS/REAL) | Se precisa que WPS interpoló **horizontalmente** las variables sobre la malla de WRF y que REAL **completó la interpolación vertical** y generó el estado inicial y las condiciones de contorno laterales. |
| **P3** (alturas y presión reconstruida) | Se precisa que la interfaz obtuvo las alturas a partir del geopotencial **y la presión reconstruida**. |
| **P4** (referencia temporal de precipitación) | Se precisa que la precipitación se obtuvo por diferencia de las acumulaciones **respecto del primer estado del archivo**. |
| **S1** (alcance de ARGENCON) | La oración de remisión a la tabla declara que las parametrizaciones físicas son coincidentes entre las reconstrucciones históricas y la campaña de septiembre de 2024 documentada en `\cite{baezrincon2026argencon}`, evitando sugerir que ARGENCON documenta 2019–2020. |
| **S4** (citas y referencia cruzada) | Se emplean exclusivamente `\cite{ncep2015gdasfnl}` y `\cite{baezrincon2026argencon}` (claves ya existentes, sin añadir nuevas) y referencia cruzada `Tabla~\ref{tab:parametrizaciones_fisicas_wrf}`. |
| **S5** (nota de la tabla) | Se adopta «Configuración común de las simulaciones. Véase también `\cite{baezrincon2026argencon}` para la campaña de septiembre de 2024. Elaboración propia.» |
| **Composición** | Se utiliza `GDAS\slash FNL` para permitir un corte de línea limpio sin aviso *Overfull*, y título corto en `\subsection[...]{...}` para el índice. No se introducen ecuaciones ni figuras nuevas. |

### 2.2 Correcciones documentales aplicadas en este expediente

- **E1 (localizador de WRF §1.2):** en `/home/dbaez/Descargas/WRF_TechNote_Jan2019.pdf` (Skamarock et al., 2019, NCAR/TN-556+STR, DOI `10.5065/1dfh-6p97`), §1.2 comienza en la **p. 3 (PDF 17)** y abarca **pp. 3–6 (PDF 17–20)** (en sustitución de la referencia anterior «p. 3 (PDF 20)»).
- **E2 (base del manuscrito):** base real registrada en el encabezado (`bc4c7d5` + cambios locales vigentes de la corrección editorial de §4.5.1), en sustitución de `15a5dd4`.
- **P1 (atribución de la confirmación del investigador en §4.5.1):** en `INCORPORACION_4_5_1.md` inicial, la confirmación del investigador se refiere al **dominio geográfico común**; la tabla única de seis esquemas físicos se fundamenta en la convergencia entre los registros históricos (`rsl.out.0000` de 2019–2020) y ARGENCON 2026 (§III.A), junto con la posterior corrección editorial de configuración única en §4.5.1.
- **P5 (cita exacta del marcador de malla):** el código fuente (`meteo-prepwrf.F90`, l. 637) imprime literalmente `WRF and CHIMERE are using the same horizontal grid` (con el artículo *the*).
- **S3 (rutas explícitas):** los complementos documentales fuera de la raíz de `investigacion_tesis` se consignan con rutas absolutas: `/home/dbaez/paraguay/informe_avance_wrf_chimere_2019_2020.pdf` y `/home/dbaez/paraguay/analisis_E01_E15/ARQUITECTURA_PIPELINES.md`.

---

## 3. Trazabilidad técnica y reserva extendida sobre la coordenada híbrida

- **Forzamiento, WPS, REAL e integración WRF (`PIPELINE_CIENTIFICO_WRF_CHIMERE.md`, §§3–6 y 19; `argencon_2026_final.pdf`, §III.A):** NCEP GDAS/FNL (`ds083.3` / `d083003`, análisis 0,25°, ciclos 00/06/12/18 UTC, 2924 ciclos validados para 2019–2020 y ciclo de cierre del 01/01/2021); WPS 4.1 (`geogrid`, `ungrib` con `Vtable.GFS`, `mod_levs`, `metgrid`, `met_em` cada 6 h con 32 niveles atmosféricos y 4 de suelo) para interpolación horizontal; REAL (`real_nO.exe`, `wrfinput_d01` y `wrfbdy_d01`) para interpolación vertical e inicialización; núcleo ARW no hidrostático (`hybrid_opt=2`), paso adaptativo (30/10/50 s, +5 %, CFL 1,2/0,84) y salidas horarias (`history_interval=60`, 24 registros por archivo).
- **Seis esquemas físicos (`rsl.out.0000` de WRF 4.3.3 y ARGENCON §III.A):** Thompson (`mp_physics=8`), Tiedtke modificado (`cu_physics=6`), RRTMG (`ra_lw_physics=4`, `ra_sw_physics=4`), Mellor–Yamada–Janjic (`bl_pbl_physics=2`), Janjic / Eta Similarity (`sf_sfclay_physics=2`) y Noah LSM (`sf_surface_physics=2`). Parámetros secundarios históricos conservados en expediente (radiación cada 10 min, PBL/convección cada paso, `icloud=1`, 21 categorías de uso del suelo, física urbana desactivada y hielo marino fraccional).
- **Interfaz WRF–CHIMERE (`chimere_v2023r3.tar.gz`: `meteo-prepwrf.F90`, `calc_turb.F90`, `interp_tools.F90`; `CHIMEREdoc_v2023.pdf`, §3.7, pp. 25–26):**
  - Presión (`calc_pres_plim`, ll. 1099–1125): `pres_wrf = ZNU·(PSFC − P_TOP) + P_TOP` y `plim_wrf = ZNW·(PSFC − P_TOP) + P_TOP`.
  - **Reserva extendida de la coordenada híbrida (`hybrid_opt=2`):** con `hybrid_opt=2`, la coordenada híbrida de WRF es $p_d = B(\eta)(p_s - p_t) + [\eta - B(\eta)](p_0 - p_t) + p_t$ (WRF Tech Note, §2.1, ec. 2.2, p. 8 / PDF 22), que en general difiere de $\eta(p_s - p_t) + p_t$. Como la presión reconstruida interviene en la conversión de temperatura potencial a temperatura del aire (`temp_wrf`, l. 1227) **y también** en el cálculo de alturas de masa mediante interpolación en log-presión entre interfaces (`alti_wrf` a partir de `PH + PHB`, `plim_wrf` y `pres_wrf`, ll. 1183–1196), la reserva documental sobre la equivalencia frente a la presión diagnóstica `P + PB` se extiende explícitamente a **presión, temperatura y alturas**.
  - Vientos (`do_uv_rot_sm`, `do_uv_rot_2d`), precipitación (`m_lspc = lspc_wrf − wrf_lsp0`, `m_copc = copc_wrf − wrf_cop0` respecto del primer estado del archivo `itimeslot == 0`, ll. 1280–1296), malla horizontal común (`WRF and CHIMERE are using the same horizontal grid`, l. 637), adaptación vertical 44 → 15 capas (`calc_hlay_w`, `layave`), conversión de unidades (`met2chim`), lectura de `PBLH`, `UST`, `HFX`, `LH` (`online=0`, `idiagblh=0`, `idiagflux=0`, `accurmet=low → iwmet=1`) y cálculo de `Kz` por CHIMERE (`calc_Kz`).

---

## 4. Seis limitaciones documentales pendientes de `cluster`

Se conservan íntegramente las seis limitaciones registradas en [DICTAMEN_4_5_2.md](DICTAMEN_4_5_2.md) (§2.C) para su cotejo al recuperar el acceso a `cluster`:

1. **Archivos FNL y WPS de septiembre de 2024:** falta identificar el manifiesto de adquisición, nombres y tiempos GRIB2, versión de WPS y `namelist.wps` usados en 2024.
2. **Parámetros complementarios de ejecución de 2024:** faltan los `namelist.input` y `rsl.out.0000` de 2024 (y su cotejo sistemático en los dieciséis períodos) para confirmar paso adaptativo, intervalos de parametrizaciones y opciones secundarias (incluida la opción urbana).
3. **Fechas de REAL/WRF, reinicios y calentamiento de los dieciséis períodos:** `restart=.false.` y la salida de reinicio cada 1440 min no fijan un calentamiento uniforme ni prueban reinicios diarios; queda pendiente contrastar fechas de arranque, reinicios y horas incluidas en el análisis, distinguiendo el calentamiento meteorológico de la inicialización química (§4.5.3).
4. **Interfaz aplicada por período:** falta cotejar `prepwrf.nml`, *parfiles*, código compilado y registros de cada período para confirmar la continuidad de los 25 estados horarios y los indicadores de diagnóstico.
5. **Equivalencia de presión, temperatura y alturas con la coordenada híbrida:** queda pendiente verificar documentalmente la diferencia entre la reconstrucción sigma-presión de `calc_pres_plim` y la presión diagnóstica `P + PB` bajo `hybrid_opt=2`, junto con su efecto en temperatura y alturas.
6. **Registros de REAL en 2024:** ARGENCON no menciona explícitamente REAL; queda pendiente recuperar los registros de ejecución de REAL correspondientes a septiembre de 2024.

---

## 5. Verificación de compilación y cierre provisional

Compilación en copia aislada (`/tmp/tesis_compilar_452`) con `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` (XeLaTeX y Biber, limpieza previa de auxiliares):

- **Páginas:** 220 (antes 219).
- **Bibliografía:** 141 referencias, sin nuevas claves (`ncep2015gdasfnl` resuelve `[133]` y `baezrincon2026argencon` resuelve `[141]`).
- **Avisos:** 5 *Overfull*, 69 *Underfull* y el aviso preexistente de `xdvipdfmx`, sin ningún aviso nuevo ni referencias indefinidas.
- **Inspección visual:** páginas PDF 203–204 (impresas 202–203); §4.5.2 inicia en la página impresa 202 tras la Tabla 4.4 de §4.5.1, la Tabla 4.5 aparece al comienzo de la página impresa 203 y el Capítulo 5 inicia en la 204.
- **Integridad:** cambio en `capitulos/03_metodologia.tex` limitado a 37 líneas añadidas tras §4.5.1, preservando intactos los cambios locales vigentes de §4.5.1 y todas las secciones anteriores.

| Recurso | SHA-256 |
|---|---|
| `capitulos/03_metodologia.tex` | `3a4651ed4a4fbbb1fbe7ff4cf0ddcbada8948a6c99d3a1917188bb63f9a91ee6` |
| `main.pdf` (provisional, excluido de Git) | `a0aa82b6851ce0c277105eb5f14e9267fe9357402629106cbebe5c2aed388f3c` |
| `main_anotado.pdf` (intacto, excluido de Git) | `369287ee80d4225c4e076e602bc2cc91d54c073895ed1c4b952631696218d398` |

No se realizan commits ni pushes hasta la revisión editorial personal del investigador. No se inicia §4.5.3.

---

## 6. Redacción incorporada provisionalmente

~~~latex
\subsection[Configuración meteorológica e interfaz con el transporte químico]{Configuración meteorológica e interfaz con el\\transporte químico}
\label{sec:configuracion_meteorologica_interfaz}

WRF se inicializó y forzó mediante los campos de análisis meteorológico NCEP GDAS\slash FNL, con resolución espacial de 0,25\(^{\circ}\) y temporal de seis horas \cite{ncep2015gdasfnl}. Estos campos proporcionan información tridimensional de la atmósfera y del estado de la superficie terrestre. El sistema de preprocesamiento WPS preparó las características geográficas del dominio, decodificó los campos meteorológicos e interpoló horizontalmente las variables sobre la malla de WRF. A partir de estos campos, REAL completó la interpolación vertical y generó el estado inicial atmosférico y del suelo y las condiciones de contorno laterales dependientes del tiempo.

La Tabla~\ref{tab:parametrizaciones_fisicas_wrf} resume las parametrizaciones físicas de WRF empleadas en las simulaciones, coincidentes entre las reconstrucciones históricas y la campaña de septiembre de 2024 documentada en \cite{baezrincon2026argencon}. WRF integró la evolución atmosférica mediante su núcleo dinámico no hidrostático y generó campos meteorológicos horarios.

\begin{table}[!htbp]
  \centering
  \caption{Parametrizaciones físicas de WRF empleadas en las simulaciones.}
  \label{tab:parametrizaciones_fisicas_wrf}
  \small
  \setlength{\tabcolsep}{6pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}ll@{}}
    \toprule
    Proceso & Esquema \\
    \midrule
    Microfísica de nubes & Thompson \\
    Convección & Tiedtke modificado \\
    Radiación de onda corta y larga & RRTMG \\
    Capa límite planetaria & Mellor--Yamada--Janjic (MYJ) \\
    Capa superficial & Monin--Obukhov, formulación de Janjic (Eta Similarity) \\
    Superficie terrestre & Noah (unified Noah LSM) \\
    \bottomrule
  \end{tabular}
  \begin{minipage}{0.94\textwidth}
    \footnotesize
    \vspace{3pt}
    Configuración común de las simulaciones. Véase también \cite{baezrincon2026argencon} para la campaña de septiembre de 2024. Elaboración propia.
  \end{minipage}
\end{table}

La interfaz meteorológica de CHIMERE leyó directamente las salidas de WRF y ordenó los campos según sus marcas temporales. Entre las variables transferidas se encuentran los componentes del viento, la temperatura, la presión, la humedad, los hidrometeoros, la precipitación, la radiación y las variables de intercambio con la superficie. La interfaz reconstruyó las presiones atmosféricas a partir de las coordenadas verticales y la presión superficial, obtuvo las alturas a partir del geopotencial y la presión reconstruida y transformó la temperatura potencial en temperatura del aire. Los componentes horizontales del viento se adaptaron a la malla de masa y se rotaron a componentes geográficas. La precipitación se obtuvo por diferencia de las acumulaciones respecto del primer estado del archivo.

La correspondencia de las mallas horizontales permitió transferir los campos sin remapeo horizontal adicional. La adaptación vertical comprendió la interpolación en presión de las alturas y velocidades verticales en las interfaces y el promedio de las variables de capa según los espesores de las capas de WRF intersectadas. Los campos se expresaron en las unidades internas de CHIMERE. La interfaz utilizó la altura de la capa límite, la velocidad de fricción y los flujos superficiales procedentes de WRF, mientras que CHIMERE calculó los coeficientes de difusión turbulenta empleados en el transporte químico.
~~~
