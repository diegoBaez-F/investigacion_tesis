# Propuesta científica para la evaluación sistemática de las simulaciones WRF–CHIMERE (2019–2020 y septiembre de 2024)

**Fecha:** 25 de diciembre de 2026 | **Entorno:** `cluster` y GitHub (`Debian` inaccesible)  
**Estado:** documento para discusión y aprobación del investigador. **No se han ejecutado nuevos análisis ni modificado el manuscrito (`~/tesis_maestria`).**  
**Base documental:** marco teórico (§2), estado del arte (§3, [consolidación de brechas](../../ESTADO_DEL_ARTE/SINTESIS_BRECHAS/CONSOLIDACION_FINAL_BRECHAS.md)), metodología (§4.5, [PROPUESTA_4_5_5.md](../../METODOLOGIA/PROPUESTA_4_5_5.md), [CONSOLIDACION_4_5_4.md](../../METODOLOGIA/CONSOLIDACION_4_5_4.md), [CONSOLIDACION_4_5_5.md](../../METODOLOGIA/CONSOLIDACION_4_5_5.md)), inventarios físicos ([WRF UNIDAD_01](../WRF/OPENCODE/UNIDAD_01.md), [CHIMERE UNIDAD_01](OPENCODE/UNIDAD_01.md), [GFAS UNIDAD_04](../GFAS/OPENCODE/UNIDAD_04.md)) y resultados consolidados de caracterización (§5.1 incendios FIRMS/VIIRS–GFAS y §5.2 transporte HYSPLIT).

---

## 1. Propósito, alcance y principio de separación

Las reconstrucciones atmosféricas WRF 4.3.3 – CHIMERE v2023r3 disponibles (`9 km` Lambert, `219 × 199`, `15` niveles químicos y `44` meteorológicos, forzadas con análisis FNL, emisiones de incendios GFAS v1.2, antropogénicas CAMS, biogénicas MEGAN, polvo GOCART y bordes LMDz4-INCA3) representan la base física del Eje I (caracterización atmosférica de episodios) y el insumo directo del Eje III (integración físico-estadística con aprendizaje automático).

Esta propuesta formula un protocolo sistemático de evaluación que mantiene **dos separaciones metodológicas obligatorias**:

1. **Separación por campaña y red observacional:**
   - **Campaña episódica `2019–2020` (`E01`–`E15`, `144` días únicos / `3.456` horas únicas):** evaluada frente a la red LME–FIUNA (11 estaciones, producto horario propio `cubre_6`) y estaciones meteorológicas de superficie (`DINAC/Meteostat`).
   - **Campaña continua `septiembre de 2024` (`30` días):** caso independiente y extremo, evaluado frente a la red automática MADES (agrupaciones Asunción/Central y Ciudad del Este/Hernandarias), meteorología de superficie (`DINAC/Meteostat` Asunción y sensores de viento MADES) y observaciones satelitales de columna (`TROPOMI` ya disponibles para esa campaña).
2. **Respeto estricto al sello experimental FIUNA (Partición 2A):**
   - **`E01`–`E10` (`2019-07-19` a `2020-03-19`)** pertenecen íntegramente a **`desarrollo_completo`** (`2019-04-01` a `2020-05-01 UTC`). Admiten diagnóstico completo de sesgos, fases, sensibilidad a operadores, análisis de representatividad estación–celda y diseño de métricas/reglas.
   - **`E11`–`E15` (`2020-07-27` a `2020-11-27`)** pertenecen íntegramente a **`prueba_principal` sellada** (`2020-05-01` a `2021-01-01 UTC`). **No deben abrirse** contra FIUNA para diseñar criterios, ajustar sesgos ni seleccionar variables. Su evaluación contra FIUNA queda reservada a una **única pasada congelada** bajo el protocolo cerrado previamente sobre `E01`–`E10` (mientras que los diagnósticos puramente meteorológicos WRF vs. Meteostat o balances internos de emisiones que no tocan `PM₂,₅` FIUNA sí pueden verificarse separando explícitamente `E01`–`E10` de `E11`–`E15`).

---

## 2. Fundamentación científica: marco teórico, estado del arte y caracterización previa

| Fuente y localizador | Fundamento físico / empírico | Implicación directa para la evaluación WRF–CHIMERE |
|---|---|---|
| **Marco teórico §2.1–§2.3** (Seinfeld y Pandis, 2016; Vallero, 2008; Vera et al., 2006) | La concentración superficial resulta del balance entre emisión, advección, mezcla en capa límite, transformación química y deposición. | Evaluar primero la **meteorología WRF** (ventilación, dirección de viento, `PBLH`) antes de atribuir errores de `PM₂,₅` en CHIMERE a las emisiones o a la química. |
| **Estado del arte §3.2 y §3.4** (Archer-Nicholls et al., 2015; Vara-Vela et al., 2021; Bertrand et al., 2023; Dong et al., 2026; Yang et al., 2023) | En episodios de humo, los errores de emisión, altura de inyección y dispersión se compensan; la columna simulada y las fases (acumulación/disipación) aportan señal diagnóstica más allá del valor en superficie. | Evaluar por separado **magnitud** (sesgo/RMSE), **fase temporal** (correlación, desfases en inicio/pico/disipación) y **estructura vertical** (superficie vs. columna integrada). |
| **Caracterización §5.1** (`FIRMS/VIIRS` y `GFAS v1.2`) | El **`43,5 %`** de la emisión de `PM₂,₅` en `2019–2020` (`55,3 %` en `E04`, `48,4 %` en `E13`) y el **`56,8 %`** en `2024-09` ocurren **fuera del dominio Lambert `WRF–CHIMERE`**. Las alturas AGL ponderadas por masa alcanzan `mami = 1.333–2.293 m` y `apt = 1.966–3.242 m`. | Cuantificar el peso relativo de los **bordes químicos (`IBC`)** frente a las emisiones internas (`_fem`) y diagnosticar la distribución vertical efectiva en los `15` niveles de CHIMERE. |
| **Caracterización §5.2** (HYSPLIT 48 h) | Fuerte **cizalladura direccional** `100–1000 m AGL` (`31–33 %` de horas con divergencia `>45°` a `-48 h`; hasta `41,7°–60,9°` de mediana en `E11`–`E13`) y predominio de subsidencia (`50–92 %`). | La verificación del viento WRF debe asegurar **rotación geográfica correcta** (`COSALPHA/SINALPHA`) y complementar la superficie con diagnóstico de capa límite y niveles bajos. |
| **Caracterización observacional** (§4.3.3–§4.3.6, `INFORME.md` H1) | `PM₂,₅` FIUNA muestra fuerte modulación por `BLH` y viento local; varias estaciones urbanas comparten una misma celda CHIMERE (`9 km`); en `2024-09`, MADES presenta cobertura incompleta y diferencias de emplazamiento. | Distinguir explícitamente **evaluación por estación** frente a **media de red** y documentar el error de representatividad celda–estación (variabilidad intra-celda). |

---

## 3. Dictamen de reutilización de resultados históricos

| Artefacto / evaluación histórica | Campaña | Dictamen | Reservas y correcciones requeridas antes de incorporar |
|---|---|---|---|
| **Validación Meteostat `E01`–`E15`** (`VALIDACION_METEOSTAT_E01_E15.md` y CSV, cierre 05/11/2026) | `2019–2020` | **Reutilizable parcialmente** (pares y cobertura) | No consolidó tabla homogénea de métricas de error/correlación para los 15 episodios; verificar el código de reducción MSL y rotación de viento; tener en cuenta que Meteostat puede incluir rellenos de modelo. |
| **Evaluación histórica `PM₂,₅` LME–FIUNA** (`informe_actualizado_lme.pdf`, `wrf_chimere_pm25_paraguay.zip`) | `2019–2020` | **Antecedente / no reutilizable directo como definitivo** | Se ejecutó sobre el producto intermedio publicado previo (criterios de soporte distintos al producto horario propio `cubre_6` de §4.3.5) y mezcló `E01`–`E15` sin separación de la partición 2A ni deduplicación explícita del día compartido `2019-09-12` (`E03`/`E04`). |
| **Evaluación meteorológica Asunción y MADES (`ARGENCON 2026`)** (`argencon2026_pm25`, `04_data_processed/validation/meteorology/`) | `2024-09` | **Reutilizable con 2 correcciones obligatorias** | (1) `validate_meteostat_asu_wrf.py` comparó **`PSFC` (superficial)** contra `pres` de Meteostat (**MSLP**); debe recalcularse sobre MSLP homogénea. (2) En 2024 no consta rotación `COSALPHA/SINALPHA` de `U10/V10`; verificar antes de interpretar sesgos angulares. |
| **Evaluación regional `PM₂,₅` MADES (`ARGENCON 2026`)** (`01–16 sep`, A/C y CDE/Her.) | `2024-09` | **Reutilizable** (base confirmada para `01–16 sep`) | Cubre solo los primeros `16` días (`299 h` en CDE/Her.) y usa medias regionales con mínimo `1` estación. Con la adquisición controlada MADES (`P1` completada), puede verificarse si el mes completo (`01–30 sep`) y la desagregación por estación amplían el contraste. |
| **Evaluación multiorbital `TROPOMI NO₂/CO` (`ARGENCON 2026`)** (`28` días, `raw` vs. `AK`) | `2024-09` | **Reutilizable** | Conservar la reserva de que `CO` con AK incorpora contribución *a priori* y documentar la regla exacta de selección diaria de órbita respecto al script de métricas. |
| **Pilotos `MODIS AOD` y `TROPOMI` en `E01`** | `2019` (`E01`) | **Exploratorio / no incorporar** | Limitados a un único episodio invernal de baja emisión (`24,6 kt` `PM₂,₅`), sin inspección visual cerrada ni métricas cuantitativas en `TROPOMI E01`, y ya retirados de §4.5 (`32e0d08`). |
| **Análisis de representatividad (`R01`, mar. 2020 y sep. 2024)** | `E10` y `2024-09` | **Patrimonio conceptual / diferido a §4.7** | Los ajustes aditivos locales/comunes pertenecen al posprocesamiento (Eje III), no a la evaluación del modelo crudo. |

---

## 4. Procesos y variables que admiten contraste observacional frente a nuevos análisis requeridos

### 4.1. Campaña `2019–2020` (`E01`–`E15`, con separación estricta `E01`–`E10` vs. `E11`–`E15`)

| Bloque físico | Variables WRF–CHIMERE | Referencia observacional / diagnóstica | Estado y trabajo nuevo requerido |
|---|---|---|---|
| **Meteorología de superficie (WRF)** | `T2`, `RH2` (derivada de `Q2/PSFC/T2`), rapidez y dirección a `10 m` (rotada con `COSALPHA/SINALPHA`), `MSLP` | `DINAC/Meteostat` horario (estaciones dentro del dominio, centro más próximo, ventanas exactas UTC, excluyendo calmas `<0,5 m s⁻¹` en dirección) | **Nuevo análisis acotado:** consolidar tabla unificada de sesgo, MAE, RMSE, `r` y MAE angular para `E01`–`E15` (reportando por separado `E01`–`E10` y `E11`–`E15`, deduplicando `2019-09-12` y auditando `E12` tras su reconstrucción). |
| **Capa límite y ventilación (WRF)** | `PBLH`, viento `10 m`, flujo de calor sensible (`HFX`) | `ERA5 BLH` horario en Asunción (comparación diagnóstica inter-modelo; no observación directa) | **Nuevo análisis acotado:** contrastar ciclo diurno y mínimos nocturnos de `PBLH` de WRF frente a `ERA5` en `E01`–`E10`, clave para explicar subestimaciones o sobreestimaciones nocturnas de `PM₂,₅`. |
| **Concentración superficial `PM₂,₅` (CHIMERE)** | `PM25` nivel 1 (operador horario exacto de §4.5.4; sensibilidad exclusión primeras `24 h` vs. ventana completa) | Producto horario propio **FIUNA `cubre_6`** (§4.3.5): por estación individual y por grupos (`nucleo_urbano_9` y `Cerrito`), más variabilidad intra-celda entre estaciones que comparten celda `9 km` | **Nuevo análisis en dos fases:** (1) ejecutar sobre **`E01`–`E10` (`desarrollo_completo`)**: sesgo, MAE, RMSE, `r`, `ρ`, cuantiles (`P50`, `P90`, `P95`), error de magnitud y desfase temporal en picos y transiciones; (2) **`E11`–`E15` (`prueba_principal`)** solo en pasada final congelada sin reajuste. |
| **Diagnóstico interno de procesos (CHIMERE)** | `_fem` (15 niveles), `_aem`, `_bem`, `_dem`, `_dep`, masa columnar de `PM₂,₅` (`_out` 3D) y bordes `IBC` | Sin observación directa (diagnóstico de consistencia física) | **Nuevo análisis acotado (`E01`–`E10`, extensible a `E13` sin usar FIUNA):** perfil vertical de inyección `_fem` vs. `mami`/`apt` de GFAS; razón superficie/columna de `PM₂,₅` (insumo para la hipótesis de Dong et al., 2026 en Eje III); balance cualitativo de aporte por bordes en episodios con `>45 %` de emisión externa (`E04`, `E13`). |

### 4.2. Campaña separada `septiembre de 2024` (`2024-09-01` a `2024-09-30`)

| Bloque físico | Variables WRF–CHIMERE | Referencia observacional | Estado y trabajo nuevo requerido |
|---|---|---|---|
| **Meteorología de superficie (WRF)** | `T2`, `RH2`, `U10/V10` (verificando rotación `COSALPHA/SINALPHA`), `MSLP` (corrigiendo `PSFC`→`MSLP`), `PBLH` | `DINAC/Meteostat` Asunción (`720 h`) + viento agregado vectorial de estaciones `MADES` (`2–7`) + `ERA5 BLH` | **Corrección puntual obligatoria:** rehacer la tabla meteorológica de 2024 con presión `MSLP` homogénea y viento rotado geográficamente, verificando el impacto sobre el MAE angular y comparando con la tabla ARGENCON. |
| **Concentración superficial `PM₂,₅` y gases (CHIMERE)** | `PM25` (y, si la cobertura MADES lo soporta, `PM10`, `CO`, `NO₂`, `O₃`) | Red automática `MADES`: (a) ventana ARGENCON `01–16 sep` (A/C y CDE/Her.); (b) verificación de extensión al mes completo `01–30 sep` usando la serie adquirida en `P1` (conservando las reservas instrumentales de §4.2.2) | **Reutilización + ampliación controlada:** conservar los resultados `01–16 sep` como referencia de trazabilidad y evaluar, una vez cerrada la caracterización MADES, si `17–30 sep` y los gases criterio (`CO`, `NO₂`, `O₃`) tienen cobertura suficiente para contrastar la química del humo en superficie. |
| **Columna troposférica y carga óptica** | Columnas `NO₂` y `CO` (`raw` y con `AK`) | `TROPOMI L2` (`28` días de sep. 2024, ya en `cluster`) | **Reutilización directa** de la evaluación multiorbital ARGENCON, añadiendo verificación de trazabilidad de la regla de selección diaria de órbitas. |

---

## 5. Examen crítico de la pertinencia de los productos satelitales disponibles

Se evalúan únicamente productos **ya existentes localmente** sin presuponer su incorporación al manuscrito:

| Producto satelital | Disponibilidad real en `cluster` | Pertinencia científica | Recomendación explícita |
|---|---|---|---|
| **`TROPOMI NO₂` y `CO` (2024-09)** | Completa (`03_data_raw/validation/tropomi/{co,no2}` y métricas ARGENCON) | **Alta para `2024-09`:** valida la geometría y el transporte regional de la pluma en columna con operadores AK ya implementados, complementando los pocos receptores superficiales MADES. | **Incorporar únicamente en el caso `2024-09`**, explicitando el rol del *a priori* en `CO` y la diferencia entre columna y superficie. |
| **`TROPOMI HCHO` y `AER_AI` (2024-09)** | Archivos descargados en `03_data_raw/validation/tropomi/{hcho,aer_ai}` sin evaluación cerrada | **Secundaria:** `HCHO` aporta sobre fotoquímica secundaria y `AER_AI` sobre aerosol absorbente cualitativo, pero requieren nuevos operadores y no responden directamente a la variable objetivo `PM₂,₅`. | **No incorporar** en el núcleo de evaluación (dejar como material de archivo/discusión). |
| **`TROPOMI` y `MODIS AOD` en `2019–2020`** | Solo piloto `E01` (`e01_modis_chimere_aod550_matchups.parquet`, `PILOTO_TROPOMI_E01`) | **Baja para el objetivo de la tesis:** `E01` es un episodio menor (`24,6 kt`); extender a 15 episodios implica alta carga operativa sin resolver la brecha superficie–columna ni aportar al protocolo predictivo de `PM₂,₅` FIUNA. | **No incorporar** a la evaluación sistemática `2019–2020` (mantener la decisión editorial `32e0d08`). |
| **`GOES-16 ABI AOD` y `AERONET Cuiabá-Miranda`** | Pruebas puntuales `ago 2020` (`GOES-16`) y `2024-09` nivel 1.5 (`Cuiabá-Miranda`, Brasil) | **Muy acotada:** `GOES-16` no cubre la campaña; `Cuiabá-Miranda` está en el extremo norte fuera de Paraguay y en nivel 1.5 (sin calibración final nivel 2.0). | **No incorporar** al núcleo cuantitativo (a lo sumo mención cualitativa si se discute la frontera norte de `2024-09`). |

---

## 6. Propuesta de ejecución escalonada para decisión del investigador

Antes de ejecutar código o redactar Resultados de WRF–CHIMERE, se someten a decisión tres puntos concretos:

1. **Bloque A — Verificación meteorológica homogénea (`WRF`, sin tocar `PM₂,₅` FIUNA):**
   - Consolidar métricas unificadas `WRF` vs. `Meteostat` para `E01`–`E15` (separando `E01`–`E10` y `E11`–`E15`, con rotación geográfica verificada y `MSLP` consistente) + comparación diagnóstica `PBLH` vs. `ERA5`.
   - Corregir `PSFC`→`MSLP` y verificar rotación `COSALPHA/SINALPHA` en `2024-09` (`Asunción` + `MADES`).
2. **Bloque B — Evaluación química superficial y vertical (`CHIMERE`):**
   - En **`2019–2020`**: ejecutar evaluación sistemática sobre **`E01`–`E10` (`desarrollo_completo`)** frente a FIUNA `cubre_6` (por estación, media de red, intra-celda, fase/magnitud y diagnóstico vertical `_fem`/`_out` superficie vs. columna). **Mantener `E11`–`E15` sellados** hasta cerrar el protocolo de evaluación final de la tesis.
   - En **`2024-09`**: consolidar la evaluación separada frente a MADES (ventana `01–16 sep` y extensión verificada `01–30 sep` tras cierre de caracterización MADES) e integrar la evaluación multiorbital `TROPOMI NO₂/CO` ya disponible.
3. **Bloque C — Alcance satelital:** confirmar la exclusión de `MODIS AOD`, `GOES-16`, `TROPOMI E01` y `TROPOMI HCHO/AER_AI` del núcleo de evaluación, concentrando los recursos en `WRF` + `CHIMERE` superficial/vertical + `TROPOMI NO₂/CO` en `2024-09`.
