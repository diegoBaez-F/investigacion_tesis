# Propuesta de particiones temporales de entrenamiento, validación y prueba (FIUNA)

21 de diciembre de 2026. Propuesta documentada para discusión previa a la fijación definitiva de las particiones experimentales de §4.8 y al inicio de cualquier entrenamiento. Se apoya en las decisiones aprobadas sobre el producto horario ([CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md](CONSOLIDACION_PRODUCTO_HORARIO_FIUNA.md)), el marco teórico consolidado (C2, C7), el estado del arte (§3.5, R02–R03), las hipótesis aprobadas H1–H3 (§4.1), la convención temporal de §4.6.1, los inventarios de episodios (`01_episodios_2019_2020.csv`) y una consulta breve de antecedentes en `puente216` e `ia5090`. No se entrenan modelos ni se fijan particiones de manera definitiva.

## 1. Consulta breve de antecedentes experimentales

Se inspeccionaron únicamente documentos y listados fácilmente accesibles, sin reconstruir ni depurar corridas históricas:

- **`puente216`** (`/home/fcarles/pm25_project`, nov 2025 – feb 2026): scripts exploratorios tempranos centrados en `Estacion4` (`est4_18m.py`, ventanas 48 h, frecuencias de 5 y 30 min, horizontes 6/12/24 h y cálculo AQI), anteriores a la reconstrucción temporal UTC y al producto horario propio v1.
- **`ia5090`** (`/data/students/diego.baez/foundation_models_lab`, may–nov 2026): laboratorio de modelos fundacionales (`TabFM`, `TimesFM 3.0`) y resúmenes de campañas `clei2023` y `Villa Elisa` (MADES). En concordancia con los artefactos ya registrados en `PROPUESTA_4_6_1.md` §3.2, la exploración regional FIUNA 2019–2020 utilizó validación `2020-01-16` a `2020-04-30` y prueba `2020-05-16` a `2020-12-31` UTC.
- **Antecedente `cluster` inventariado en C7 (`EXP02`–`EXP05`):** registró ajuste hasta `2020-Q3` y prueba en `2020-Q4`.
- **Implicación para el nuevo diseño:** ningún antecedente operó sobre `fiuna_horario_exploratorio_v1` ($\ge 6$ lecturas/hora en UTC). Además, como se consigna en `EVALUACION_AUSENCIAS_2020/INFORME.md`, las concentraciones desde `2020-05-01` hasta `2020-12-31` permanecieron fuera de la evaluación de sensibilidad de ausencias (donde únicamente se leyeron metadatos de máscara de cobertura de 2020), aunque los diagnósticos exploratorios previos de la tesis ya examinaron resúmenes agregados de 2019–2021.

## 2. Fundamentos teóricos, del estado del arte y de hipótesis

1. **Relojes, elegibilidad y causalidad temporal (C2, C7, §4.6.1):**
   - Bajo la ecuación (4.13), el origen nominal $t_n$ marca el cierre de la última hora de referencia y cada etiqueta futura $Y_{s,n,h}$ tiene soporte $I_{n,h}=[t_n+(h-1)\Delta t,\,t_n+h\Delta t)$ para $h \in \{1, 3, 6, 12, 24\}\text{ h}$.
   - Conforme a C7 (`INVESTIGACION_CONSOLIDADA_C7.md`), para un corte de ajuste $a_k$, solo son elegibles en el conjunto de entrenamiento $D_k$ los orígenes $i$ cuya etiqueta haya concluido al corte ($t_i + h\Delta t \le a_k$, lo que impone una frontera causal exacta de al menos $h_{\max} = 24\text{ h}$ entre el último origen de entrenamiento y el corte de validación o prueba). Asimismo, ninguna transformación global (escalado, selección de variables, imputación de predictores o ajuste de hiperparámetros) puede estimarse fuera del conjunto de entrenamiento permitido al corte.
   - Siguiendo a Bergmeir, Hyndman y Koo (2018) (auditado en C7), se descarta la validación cruzada aleatoria (*K-fold*) por no reproducir disponibilidad ex ante, transiciones de episodios ni cambios de régimen; y se sigue la distinción de Tashman (2000) entre separación cronológica fija y validación progresiva de origen móvil / ventana expansiva. Como precisa C7, un margen de separación fijo no garantiza independencia estadística total, pero el cumplimiento estricto de $t_i + h\Delta t \le a_k$ evita la fuga directa de etiquetas y ventanas futuras.
2. **Alineación con hipótesis H1–H3 (§4.1) y estado del arte (§3.5, R02–R03):**
   - **H2** requiere contrastar el aporte incremental de meteorología, incendios y transporte sobre la historia local de $\text{PM}_{2{,}5}$ según el horizonte y las condiciones atmosféricas. Por tanto, **tanto el desarrollo como la prueba final deben contener variabilidad estacional y episodios de actividad ígnea representativos**, permitiendo evaluar tanto la población horaria completa como el inicio, permanencia y disipación de episodios (Liou et al., 2020; Pérez-Carrasquilla et al., 2023).
   - **H3** exige evaluar la corrección o aprovechamiento de reconstrucciones WRF–CHIMERE en **episodios distintos de los usados para el ajuste**, por lo que conservar episodios completos sin fraccionarlos entre particiones facilita la coherencia entre el Eje II y el Eje III.

## 3. Estructura estacional, cobertura y distribución de episodios en 2019–2020

Sobre el período principal aprobado (`2019-04` a `2020-12`, **158.983 estaciones-hora `cubre_6`**; 98,67 % del intervalo), los 15 episodios documentados en `01_episodios_2019_2020.csv` y la evolución mensual de `cobertura_y_niveles_mensuales.tsv` muestran una asimetría clara:

| Bloque temporal (UTC) | Estaciones | Est.-hora `cubre_6` (% intervalo) | Horas `Estacion1` | Mediana de red P50 / P95 ($\mu\text{g}\,\text{m}^{-3}$) | Episodios documentados (`01_episodios_2019_2020.csv`) |
|---|---:|---:|---:|---|---|
| `2019-04` a `2019-10` | 10 | 49.858 (99,99 %) | 0 | 5,33–8,18 / 18,0–42,7 | **E01** (jul, Baja), **E02** (ago, Mod), **E03–E05** (sep–oct, 3 Alta), **E06** (inicio 30 oct, Alta) |
| `2019-11` a `2019-12` | 10 | 14.640 (100,00 %) | 0 | 3,88–5,21 / 17,4–17,5 | **E06** (cierre 6 nov, Alta), **E07** (dic, Baja), **E08** (28 dic–4 ene, Baja) |
| `2020-01` a `2020-02` | 11 | 15.837 (100,00 %) | 1.437 | 3,60–3,75 / 15,4–18,1 | **E08** (cierre 4 ene, Baja), **E09** (feb, Baja) |
| `2020-03` a `2020-04` | 11 | 16.088 (99,90 %) | 1.463 | 4,73–4,89 / 23,0–23,8 | **E10** (2–19 mar, 17 d, Mod; pico sim. Asunción 170) |
| `2020-05` a `2020-06` | 11 | 16.100 (99,98 %) | 1.464 | 3,11–4,08 / 15,2–17,5 | Sin episodios inventariados (otoño tardío–invierno temprano) |
| `2020-07` a `2020-09` | 11 | 24.280 (99,97 %) | 2.206 | 3,51–8,75 / 16,9–39,4 | **E11** (27 jul–3 ago, Mod), **E12** (24–31 ago, Alta), **E13** (2 sep–5 oct, 33 d, Alta) |
| `2020-10` a `2020-12` | 11 | 22.180 (91,32 %) | 2.208 | 2,25–4,63 / 10,1–21,9 | **E13** (cierre 1–5 oct), **E14** (11–18 oct, Mod), **E15** (20–27 nov, Mod); **huecos E7 y E10** (nov: 84,3 % red) |

**Observaciones críticas sobre la distribución:**
1. **Estacionalidad bimestral/anual:** los dos máximos anuales de quema de biomasa y $\text{PM}_{2{,}5}$ ocurren en **agosto–octubre de 2019** (`E02`–`E06`) y **agosto–octubre de 2020** (`E11`–`E14`, especialmente `E13` de 33 días).
2. **Asimetría de `Estacion1`:** no tiene datos en 2019; aporta 2.900 h en ene–abr 2020 y 4.364 h en ene–jun 2020. En modelos independientes por estación, `Estacion1` requiere un mínimo razonable de entrenamiento en 2020; en modelos globales/compartidos, su incorporación desde 2020-01 es directa.
3. **Problema de `2020-Q4` aislado:** situar la prueba final únicamente en `2020-10`..`2020-12` (como en el antecedente `EXP02`–`EXP05`) excluye el pico de incendios de 2020 (`E11`–`E13`), concentra los únicos huecos largos de la red (`Estacion7` y `Estacion10`, cobertura 91,32 %) y coincide con el descenso generalizado de fin de año.

## 4. Garantías de separación rigurosa entre entrenamiento, validación y prueba final

Para cualquier alternativa adoptada se proponen cinco reglas vinculantes:

1. **Separación de roles sin retorno:** el conjunto de **Entrenamiento** ajusta parámetros del modelo y transformaciones; el conjunto de **Validación** se utiliza exclusivamente para selección de hiperparámetros, longitud de ventana de entrada, selección de variables y parada temprana; el conjunto de **Prueba final** permanece sellado durante todo el desarrollo y se evalúa **una sola vez** con la configuración congelada.
2. **Frontera causal sin fuga de etiquetas ni ventanas:** para todo corte temporal $a_k$ que separa un bloque de ajuste de uno de evaluación, se exigen orígenes $t_i + h_{\max}\Delta t \le a_k$ en el bloque previo (mínimo **24 h** de margen de cierre para $h_{\max}=24\text{ h}$; se somete a discusión ampliar un margen adicional de 48–72 h si se desea reducir dependencia inmediata en el borde sin partir episodios). En evaluación, cada origen $t_n \ge a_k$ solo consume historia causal $\le t_n$.
3. **No fragmentación de episodios críticos:** los cortes entre bloques se fijan fuera de las ventanas de los episodios principales (`E01`–`E15`) siempre que sea posible, evitando que un mismo episodio sea parcialmente visto en ajuste/validación y parcialmente evaluado en prueba.
4. **Protocolo explícito de reajuste antes de Prueba:** una vez seleccionados hiperparámetros en Validación, se documentará de antemano si el artefacto final evaluado en Prueba se reajusta sobre `Entrenamiento + Validación` (congelado al corte $a_{\text{prueba}}$) o si se evalúa además una política de reajuste escalonado `a(n)` sobre el tramo de prueba (Tashman, 2000; C7), reportando siempre ambos si se comparan y sin alterar hiperparámetros.
5. **Trazabilidad de `Estacion1` y de comparaciones pareadas:** las comparaciones entre modelos o grupos de covariables (H2) se ejecutan exactamente sobre los mismos orígenes verificables comunes ($\mathcal{J}$ en C7), reportando métricas por horizonte, por estación (diferenciando las 10 estaciones con historia 2019 de `Estacion1`) y por régimen/episodio.

## 5. Alternativas de partición con fundamentos y tamaños muestrales

### 5.1 Particiones cronológicas fijas (una sola división Entrenamiento / Validación / Prueba)

| Alternativa | Entrenamiento (est.-h `c6` / episodios) | Validación (est.-h `c6` / episodios) | Prueba final (est.-h `c6` / episodios) | Ventajas y limitaciones principales |
|---|---|---|---|---|
| **1A · Reserva alineada a mayo 2020** (`2019-04..2020-01-15` \| `2020-01-16..2020-04-30` \| `2020-05-01..2020-12-31`) | ~68.458 est.-h (43,1 %); E01–E08 (temporada 2019 completa); `Estacion1` solo ~357 h | ~27.965 est.-h (17,6 %); E09 (Baja), E10 (17 d, Mod); 99,95 % cob.; `Estacion1` ~2.543 h | **62.560 est.-h (39,3 %)**; 8 meses; **toda la temporada 2020 (E11–E15)**; 96,72 % cob.; `Estacion1` 5.878 h | **Pro:** preserva intacto el tramo `2020-05`..`2020-12` no usado para concentraciones en `EVALUACION_AUSENCIAS_2020` y mantiene íntegra la temporada de incendios 2020 en Prueba. **Contra:** Validación única de verano–otoño sin episodio Alta GFAS; `Estacion1` casi sin datos en Entrenamiento inicial (solo se incorpora bien tras reajuste en Entr.+Val.). |
| **1B · Ciclo anual en entrenamiento + prueba en pico/post-pico** (`2019-04..2020-04-30` \| `2020-05-01..2020-07-31` \| `2020-08-01..2020-12-31`) | **96.423 est.-h (60,6 %)**; 13 meses; E01–E10; `Estacion1` 2.900 h (4 m) | **24.280 est.-h (15,3 %)**; 3 meses (may–jul); E11 (arranque 27 jul); 99,97 % cob. | **38.280 est.-h (24,1 %)**; 5 meses (ago–dic); **E12 (Alta), E13 (Alta 33 d), E14–E15 (Mod)**; 94,77 % cob. | **Pro:** 13 meses de entrenamiento (incluye ciclo anual completo y 4 meses de `Estacion1`) y Prueba cubre el núcleo de incendios 2020. **Contra:** corta E11 (27 jul–3 ago) en la frontera Val/Prueba (requeriría ajustar corte al `2020-07-25` o `2020-08-05`); Validación de solo 3 meses de baja/moderada actividad ígnea. |
| **1C · Antecedente histórico Q4** (`2019-04..2020-06-30` \| `2020-07-01..2020-09-30` \| `2020-10-01..2020-12-31`) | **112.523 est.-h (70,8 %)**; 15 meses; E01–E10; `Estacion1` 4.364 h | **24.280 est.-h (15,3 %)**; E11–E13 (casi todo el pico 2020) | **22.180 est.-h (14,0 %)**; cierre E13 (1–5 oct), E14–E15; **91,32 % cob.** (huecos E7/E10) | **Desaconsejada como esquema principal:** consume el pico de incendios 2020 en Validación, parte E13 en la frontera, y evalúa Prueba en el trimestre con menor cobertura y niveles en descenso. Solo útil como referencia histórica de contraste con `EXP02`–`EXP05`. |

### 5.2 Esquemas híbridos: Validación temporal progresiva (ventana expansiva) en desarrollo + Prueba final fija

En lugar de seleccionar hiperparámetros sobre un único bloque de validación de 3 meses (expuesto a la particularidad de una sola estación del año), la validación temporal progresiva dentro del bloque de desarrollo promedia la selección sobre múltiples ventanas estacionales manteniendo un bloque de **Prueba final estrictamente sellado**:

#### Alternativa 2A (Candidata principal recomendada) — Desarrollo `2019-04`..`2020-04-30` (3 pliegues expansivos) + Prueba final `2020-05-01`..`2020-12-31`

- **Bloque de desarrollo (`2019-04` a `2020-04-30`):** 96.423 est.-h `c6` (60,6 % del total; 99,98 % cobertura; `Estacion1` 2.900 h; episodios E01–E10).
  - **Pliegue 1:** Ajuste `2019-04`..`2019-10-31` (49.858 est.-h; E01–E05 + inicio E06) → Validación `2019-11-01`..`2019-12-31` (14.640 est.-h; cierre E06, E07, E08; primavera tardía–verano). *(Nota: para no cortar E06, el corte puede situarse en `2019-11-07` o `2019-10-29`).*
  - **Pliegue 2:** Ajuste `2019-04`..`2019-12-31` (64.498 est.-h; E01–E08) → Validación `2020-01-01`..`2020-02-29` (15.837 est.-h; E09; verano; `Estacion1` entra en evaluación si el modelo es global o se evalúa en Pliegue 3 si es local).
  - **Pliegue 3:** Ajuste `2019-04`..`2020-02-29` (80.335 est.-h; E01–E09; `Estacion1` 1.437 h) → Validación `2020-03-01`..`2020-04-30` (16.088 est.-h; E10 Moderada de 17 d; otoño; `Estacion1` 1.463 h).
- **Reajuste final:** con hiperparámetros fijados por los 3 pliegues, reajuste sobre todo `2019-04`..`2020-04-30` (96.423 est.-h; `Estacion1` 2.900 h = 4 meses completos).
- **Prueba final sellada (`2020-05-01` a `2020-12-31`):** **62.560 est.-h `c6`** (39,3 %; 8 meses; 96,72 % cobertura; `Estacion1` 5.878 h). Contiene **íntegramente la temporada de incendios 2020 (E11–E15)** sin fragmentar ningún episodio y coincide exactamente con la frontera de reserva de concentraciones de `EVALUACION_AUSENCIAS_2020`.

#### Alternativa 2B — Desarrollo `2019-04`..`2020-06-30` (4 pliegues expansivos) + Prueba final `2020-07-01`..`2020-12-31`

- **Bloque de desarrollo (`2019-04` a `2020-06-30`):** 112.523 est.-h `c6` (70,8 %; 99,98 % cobertura; `Estacion1` 4.364 h = 6 meses). Añade a los 3 pliegues anteriores un **Pliegue 4:** Ajuste `2019-04`..`2020-04-30` (96.423 est.-h; `Estacion1` 2.900 h) → Validación `2020-05-01`..`2020-06-30` (16.100 est.-h; otoño tardío–invierno temprano; `Estacion1` 1.464 h).
- **Prueba final sellada (`2020-07-01` a `2020-12-31`):** **46.460 est.-h `c6`** (29,2 %; 6 meses completos; 95,64 % cobertura; `Estacion1` 4.414 h). Mantiene **íntegros E11–E15** (toda la temporada de incendios 2020) en Prueba, con mayor tamaño de entrenamiento (especialmente para `Estacion1`, que alcanza 6 meses antes de Prueba y 4 meses en el Pliegue 4).
- **Contrapartida frente a 2A:** `2020-05`..`2020-06` pasa de Prueba a Validación (Pliegue 4), reduciendo la Prueba de 8 a 6 meses y cruzando la frontera `2020-05-01` empleada en `EVALUACION_AUSENCIAS_2020` (aunque `may–jun` no tiene episodios inventariados y su consulta previa fue nula en el ensayo de ausencias).

### 5.3 Alternativa 3 — Validación temporal progresiva continua sobre todo 2019–2020 (sin bloque largo de prueba fija)

- Divide todo `2019-04`..`2020-12` en pliegues expansivos sucesivos (p. ej., 6 pliegues bimestrales desde nov 2019 hasta dic 2020).
- **Ventaja:** mide la estabilidad del desempeño a lo largo de 14 meses consecutivos incluyendo todos los regímenes.
- **Limitación decisiva:** si los mismos pliegues se usan para ajustar hiperparámetros, **se pierde la prueba final independiente**; garantizar separación estricta exigiría validación temporal anidada (*nested rolling CV*), multiplicando el coste computacional y dificultando una tabla única de prueba comparable con los episodios del Eje III. Resulta más adecuada como análisis complementario de estabilidad temporal que como partición principal.

## 6. Síntesis comparativa y puntos abiertos para discusión

| Criterio | 1A (Fija may–dic) | 1B (Fija ago–dic) | 1C (Fija Q4) | **2A (Progresiva 3p + Prueba may–dic)** | **2B (Progresiva 4p + Prueba jul–dic)** | 3 (Progresiva total) |
|---|---|---|---|---|---|---|
| Separación estricta Entr./Val./Prueba | Alta | Alta | Alta | **Muy alta** | **Muy alta** | Solo si es anidada |
| Temporada de incendios 2020 íntegra en Prueba | Sí (E11–E15) | Parcial (corta E11) | No (solo E14–E15) | **Sí (E11–E15)** | **Sí (E11–E15)** | Mezclada en pliegues |
| Selección multi-estacional en Validación | No (1 ventana) | No (1 ventana) | No (1 ventana) | **Sí (3 ventanas)** | **Sí (4 ventanas)** | Sí (anidada) |
| Soporte `Estacion1` al entrar a Prueba (tras reajuste) | 2.900 h (4 m) | 5.107 h (7 m) | 6.570 h (9 m) | **2.900 h (4 m)** | **4.364 h (6 m)** | Variable por pliegue |
| Coherencia con reserva `2020-05-01` de ausencias | **Exacta** | Parcial | No | **Exacta** | Usa may–jun en Val. | No |

### Decisiones pendientes para acordar con el investigador

1. **Elección entre 2A y 2B (o 1A si se prefiere validación fija simple):** decidir si priorizar la coincidencia exacta con la frontera de reserva `2020-05-01` y 8 meses de Prueba (**2A**) o ganar 2 meses adicionales de entrenamiento y un cuarto pliegue invernal temprano con mayor soporte para `Estacion1` (**2B**, Prueba de 6 meses `2020-07`..`2020-12` conservando íntegros E11–E15).
2. **Ajuste puntual del borde de E06 en el Pliegue 1:** fijar el corte del Pliegue 1 en `2019-10-29` o `2019-11-07` para no partir el episodio `E06` (`2019-10-30` a `2019-11-06`).
3. **Margen de frontera causal:** confirmar si se aplica la condición causal mínima exacta ($t_i + h_{\max}\Delta t \le a_k$, es decir 24 h para $h_{\max}=24\text{ h}$) o un margen ampliado (p. ej. 48–72 h) entre bloques.
4. **Política de reajuste en Prueba:** definir si la evaluación principal en Prueba usa un único artefacto congelado al fin del bloque de desarrollo (`2020-04-30` o `2020-06-30`) o si además se evalúa un esquema complementario de reajuste escalonado (p. ej. mensual o bimestral) sin re-selección de hiperparámetros.
5. **Tratamiento de `Estacion1` en modelos independientes por estación:** confirmar si `Estacion1` participa en la evaluación principal de Prueba (con 4 o 6 meses de entrenamiento) reportando siempre los totales con 10 estaciones (historia 2019–2020) y con 11 estaciones por separado.

No se entrenaron modelos, no se fijaron particiones definitivas y no se modificó el manuscrito. Queda a disposición del investigador para discusión.
