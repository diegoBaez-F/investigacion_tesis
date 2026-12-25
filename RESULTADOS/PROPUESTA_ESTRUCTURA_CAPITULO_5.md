# Propuesta de estructura del Capítulo 5 · Resultados

**Fecha:** 25 de diciembre de 2026 | **Estado:** Estructura general aprobada por el investigador (**Opción A**, `§§5.1–5.9`) junto con las decisiones editoriales de §5.1; fronteras inferenciales, validación científica independiente y experimentos de Ejes II–III pendientes.  
**Restricciones editoriales y científicas aplicadas:**
- No se modifica el manuscrito (`~/tesis_maestria`) ni se inician experimentos de aprendizaje automático ni nuevas adquisiciones.
- Se distinguen explícitamente, en cada sección, **(a) resultados obtenidos**, **(b) posibles interpretaciones físicas** (presentadas estrictamente como hipótesis abiertas, nunca como conclusiones establecidas) y **(c) limitaciones metodológicas, instrumentales y de soporte**.
- No se anticipa la pertinencia, utilidad incremental ni superioridad de predictores o arquitecturas de inteligencia artificial para los Ejes II y III.
- **La selección definitiva de resultados, interpretaciones, limitaciones, orden editorial y conclusiones queda íntegramente reservada al investigador.**

---

## 1. Principios de organización y relación con el Capítulo 4

La estructura propuesta refleja los tres ejes de investigación definidos en §4.1 (`capitulos/03_metodologia.tex`), manteniendo separación estricta entre **resultados descriptivos/diagnósticos**, **evaluación retrospectiva de simulaciones** y **experimentos predictivos aún no ejecutados**:

| Eje e hipótesis | Secciones aprobadas del Cap. 5 (Opción A) | Estado actual de evidencia |
|---|---|---|
| **Eje I (H1):** Caracterización observacional y de procesos atmosféricos | **5.1** Observaciones superficiales de la red LME–FIUNA (`§§5.1.1–5.1.5`) · **5.2** Contraste observacional FIUNA–MADES (`2021`) y extensión condicionada MADES (`2024–2026`) · **5.3** Incendios y emisiones (`FIRMS/VIIRS`, `GFAS v1.2`) · **5.4** Transporte lagrangiano (`HYSPLIT`) · **5.5** Dispersión, mezcla vertical y remoción · **5.6** Evaluación de simulaciones `WRF–CHIMERE` · **5.7** Síntesis físico-observacional de episodios | **FIUNA (§5.1):** decisiones editoriales aprobadas; expedientes núcleo ejecutados con verificación determinista interna y **validación científica independiente pendiente** (estatus equivalente a preliminar); **MADES (§5.2):** contraste `2021` ejecutado, ampliación `2024–2026` condicionada; **Incendios (§5.3) y Transporte (§5.4):** incorporados preliminarmente en `04_resultados.tex` (actuales §5.1–§5.2, revisión profunda y renumeración pendientes); **Dispersión/mezcla/remoción (§5.5):** ejecutado (`45b95a3`); **`WRF–CHIMERE` (§5.6):** consolidado (`3c85e87`, `E11`–`E15` sellados frente a FIUNA); **Síntesis Eje I (§5.7):** pendiente de §4.4.5. |
| **Eje II (H2):** Predicción horaria mediante aprendizaje automático | **5.8** Predicción horaria de $\mathrm{PM}_{2,5}$ y desempeño en transiciones | **Pendiente experimental (P).** No existe base experimental válida ejecutada (`ESTADO_TESIS.md`); las corridas preliminares previas se conservan solo como antecedente histórico no utilizable como evidencia. |
| **Eje III (H3):** Integración de simulaciones y aprendizaje automático | **5.9** Integración supervisada de reconstrucciones `WRF–CHIMERE` y observaciones | **Pendiente experimental (P).** Sin experimentos ejecutados; su diseño y ejecución quedan condicionados al cierre del Eje I y a la aprobación del protocolo de §4.7–§4.8. |

### Decisión editorial aprobada sobre el orden de secciones y la ubicación de MADES (Opción A)
En `capitulos/04_resultados.tex` figuran actualmente dos secciones incorporadas de manera preliminar: §5.1 (*Caracterización satelital de incendios y emisiones*) y §5.2 (*Regímenes de transporte lagrangiano*). Queda fijada como **decisión editorial aprobada la Opción A**, situando primero la caracterización observacional superficial para establecer la variabilidad de las concentraciones medidas antes de los forzantes externos y las simulaciones:
- **§5.1** exclusiva de la red LME–FIUNA (`§§5.1.1–5.1.5`), con decisiones editoriales cerradas en [PROPUESTA_5_1_FIUNA.md](PROPUESTA_5_1_FIUNA.md).
- **§5.2** dedicada a la red MADES (contraste observacional `FIUNA–MADES 2021` y extensión condicionada `2024–2026`).
- **§5.3** Incendios y emisiones (`FIRMS/VIIRS`, `GFAS v1.2`), **§5.4** Transporte lagrangiano (`HYSPLIT`), **§5.5** Dispersión, mezcla vertical y remoción, **§5.6** Evaluación de simulaciones `WRF–CHIMERE`, **§5.7** Síntesis físico-observacional de episodios (Eje I), **§5.8** Eje II y **§5.9** Eje III.

La renumeración efectiva de las actuales §5.1–§5.2 de `04_resultados.tex` hacia §5.3–§5.4 se aplicará cuando se intervenga el manuscrito.

### Convención de estados de madurez
- **IP:** Incorporado preliminarmente en `04_resultados.tex`; pendiente de revisión profunda del investigador y validación independiente.
- **E:** Expediente reproducible ejecutado en `investigacion_tesis`; pendiente de revisión científica del investigador, validación independiente y selección editorial.
- **C:** Evidencia parcial o condicionada al cierre de adquisiciones, cotejos instrumentales o secciones metodológicas previas.
- **P:** Pendiente experimental; se define únicamente la estructura receptora para preservar coherencia con el Capítulo 4, sin anticipar resultados ni diseños de IA.

---

## 2. Estructura detallada por sección (tripartición estricta)

### Sección 5.1 · Caracterización observacional de la red LME–FIUNA

**Estado:** `E` (decisiones editoriales cerradas en [PROPUESTA_5_1_FIUNA.md](PROPUESTA_5_1_FIUNA.md); los cuatro expedientes núcleo FIUNA —`PRODUCTO_HORARIO_EXPLORATORIO_V1`, `EVALUACION_AUSENCIAS_2020`, `CARACTERIZACION_HORARIA_DESARROLLO_2A` y `CARACTERIZACION_OBSERVACIONAL_MULTIFRACCION_DESARROLLO_2A`, `ffcef20`— cuentan con verificación determinista interna, pero mantienen **validación científica independiente pendiente**, estatus equivalente a preliminar).

- **Subsecciones aprobadas (exclusivas de LME–FIUNA):**
  - *5.1.1. Soporte efectivo, reconstrucción temporal, cobertura y sensibilidad al submuestreo* (extensión compacta `~1` pág. + Tabla `5.1.A`; incluye en Nivel A una nota breve sobre incidencias de integridad cruda de `2021`, sin estadísticas de concentración de `may.–dic. 2020`).
  - *5.1.2. Magnitud, variabilidad y ciclos temporales de $\mathrm{PM}_1$, $\mathrm{PM}_{2,5}$ y $\mathrm{PM}_{10}$ (`desarrollo_completo` 2A).*
  - *5.1.3. Estructura de dependencia temporal y variabilidad multihorizonte (`desarrollo_completo` 2A).*
  - *5.1.4. Coherencia espacial, estructura granulométrica y estabilidad instrumental (`desarrollo_completo` 2A; remisión breve hacia §5.5.2 para `PM–HR`, sin duplicar medianas `rho_within`).*
  - *5.1.5. Persistencia de concentraciones elevadas y episodios multisitio (`desarrollo_completo` 2A; casos extremos `18/06/2019` y `01/10/2019` resumidos empíricamente, con desarrollo interpretativo diferido a §5.7 / Cap. 6).*
- **Paquete tabular y gráfico aprobado:** `5` tablas (`5.1.A`–`5.1.E`) y `5` figuras principales (`01`, `03`, `04`, `05`, `08`), con `06` (`Estacion4`) reservada a anexo y descarte de la figura opcional `5.1.6` (incrementos multihorizonte solo en Tabla `5.1.C`). `§§5.1.2–5.1.5` quedan `100 %` cerradas al bloque `desarrollo_completo` 2A.

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **Soporte 2A FIUNA (`2019-04-01` a `2020-05-01 UTC`):** `96.423` estaciones-hora válidas con `cubre_6` idénticas en las tres fracciones (`2.900` en `Estacion1` y `93.523` en `2–11`; `9.100 h` completas en el núcleo `2–11` y `2.893 h` comunes en las `11` estaciones desde ene. 2020). Ningún valor negativo ni inversión granulométrica. Nota breve en §5.1.1 (Nivel A) sobre incidencias de integridad cruda de `2021`, sin estadísticas de concentración de `may.–dic. 2020`.<br>• **Niveles y contrastes espaciales (`9.100 h` completas `2–11`):** medianas de serie agregada de tráfico `4,20 / 5,59 / 9,57 µg m⁻³` (`PM₁/PM₂,₅/PM₁₀`), frente a Ñu Guasu (`2,66 / 3,66 / 6,44`) y Cerrito (`4,61 / 5,94 / 9,67`). En semestre abril–septiembre, tráfico `5,07 / 6,69 / 11,84` frente a `3,36 / 4,56 / 7,86` en octubre–marzo.<br>• **Dependencia temporal y espacial (anomalías centradas por fase):** mediana de ACF a `1 h` de `0,830` (`PM₁`), `0,818` (`PM₂,₅`) y `0,661` (`PM₁₀`); mediana de Spearman entre pares tráfico–tráfico `0,738` (`PM₂,₅`), fondo urbano–tráfico `0,664` y fondo rural–tráfico `0,498`.<br>• **Estabilidad granulométrica:** en `Estacion4` tras `19–21/04/2020`, la igualdad `PM₂,₅ = PM₁₀` en marcas de `5 min` pasó de `1,19 %` a `58,66 %` y la diferencia mediana horaria `PM₁₀ − PM₂,₅` de `1,766` a `0,015 µg m⁻³` (remisión breve a §5.5.2 para la asociación `PM–HR`).<br>• **Episodios multisitio (núcleo `2–11`, P90 local):** `341` episodios verificados de `PM₂,₅` (`1.653 h` confirmadas, mediana `3 h`, máximo `29 h`, `132 h` con las `10` estaciones simultáneamente sobre P90); resumen empírico de extremos el `17–18/06/2019` (multisitio, HR `91–98 %`) y `01/10/2019` (extremo localizado en Ñu Guasu). |
| **Posibles interpretaciones físicas (en discusión; NO conclusiones)** | • La mayor concentración en abril–septiembre y los incrementos nocturnos podrían reflejar la combinación de estabilidad atmosférica nocturna, menor altura de mezcla y mayor frecuencia de incendios regionales.<br>• La menor persistencia a corto plazo de `PM₁₀` frente a `PM₁`/`PM₂,₅` podría responder conjuntamente a mayor sedimentación/variabilidad de fuentes gruesas locales y a sensibilidad instrumental en la cola óptica gruesa.<br>• Los máximos extremos de `PM₁₀` con HR `>91 %` (`18/06/2019`) podrían incorporar artefactos de crecimiento higroscópico o niebla sobre contadores ópticos OPC–N2, coexistiendo con acumulación real de aerosol (desarrollo interpretativo diferido a §5.7 / Cap. 6). |
| **Limitaciones metodológicas e instrumentales** | • **Reserva experimental 2A:** bloque acotado a `13` meses (`abr. 2019–abr. 2020`, dos abriles); no constituye climatología de largo plazo ni incluye `prueba_principal` (`may.–dic. 2020`) ni `2021` en las distribuciones de `§§5.1.2–5.1.5`.<br>• **Naturaleza instrumental:** las tres fracciones FIUNA proceden del mismo sensor óptico OPC–N2 (no son mediciones gravimétricas ni químicas independientes); los cocientes `PM₁/PM₂,₅` y `PM₂,₅/PM₁₀` son operacionales.<br>• **Independencia muestral:** ni los `55` pares de estaciones ni las horas consecutivas son observaciones independientes; los fondos urbano y rural son sitios únicos. |
| **Pendientes antes de incorporar al manuscrito** | 1. Programar la **validación científica independiente** de los cuatro expedientes núcleo FIUNA antes de consolidar el texto definitivo.<br>2. Aplicar los ajustes cosméticos menores (tildes, coma decimal y uniformidad tipográfica) sobre las `5` figuras aprobadas (`01`, `03`, `04`, `05`, `08`). |

---

### Sección 5.2 · Contraste observacional FIUNA–MADES (`2021`) y caracterización condicionada de la red MADES (`2024–2026`)

**Estado:** `E` para el contraste diario `FIUNA–MADES 2021` (`CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/`); `C` para la caracterización ampliada de la red MADES (`2024–2026`, condicionada al cierre de adquisición y depuración). Ubicación independiente fijada por aprobación de la **Opción A**.

- **Subsecciones propuestas:**
  - *5.2.1. Contraste observacional diario FIUNA–MADES (`2021`) y análisis de sensibilidad a cobertura y desfase.*
  - *5.2.2. Caracterización observacional condicionada de la red MADES (`2024–2026`).*

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **Contraste FIUNA–MADES 2021 (cobertura `≥75 %`, MADES no negativo):** `297` días comunes en `PM₂,₅` y `299` en `PM₁₀`; medias FIUNA inferiores a MADES en todos los meses comparables (p. ej., ago. `2021`: `43,86` en MADES vs. `0,96–14,32` en FIUNA); coincidencia de días elevados (`>P90` propio) el `20–21/08/2021` en las `11` estaciones; transiciones locales abruptas en `Estacion3` (`13/09`) y `Estacion6` (`27/03`) sin contraparte equivalente en MADES.<br>• **Extensión MADES `2024–2026`:** condicionada al cierre de adquisición y verificación de metadatos (sin cifras definitivas todavía). |
| **Posibles interpretaciones físicas e instrumentales (en discusión; NO conclusiones)** | • Las diferencias sistemáticas de magnitud entre redes podrían reflejar la combinación de principios instrumentales distintos, calibración, emplazamiento microambiental y cobertura efectiva, mientras las coincidencias de días elevados sugieren sensibilidad compartida a episodios regionales intensos. |
| **Limitaciones metodológicas e instrumentales** | • **Contraste 2021:** el libro XLS legado de MADES mantiene pendiente la confirmación definitiva de estación exacta, unidad explícita, huso y soporte de integración; los desplazamientos `−6` a `+6 h` no identificaron un desfase único común; existen `145` inversiones `PM₂,₅ > PM₁₀` en MADES `2021`.<br>• **Extensión `2024–2026`:** cobertura temporal y calidad instrumental pendientes de cierre de expediente. |
| **Inferencias a discutir con el investigador** | 1. Decidir si §5.2 se redacta inicialmente con el contraste `2021` o espera al cierre de `2024–2026`.<br>2. Confirmar el alcance del cotejo adicional de metadatos del libro XLS legado de MADES `2021`. |

---

### Sección 5.3 · Caracterización satelital de incendios y emisiones (`FIRMS/VIIRS` y `GFAS v1.2`)

**Estado:** `IP` (actualmente incorporada como §5.1 en `capitulos/04_resultados.tex`, pp. 218–222, Tablas 5.1–5.3 y Figuras 5.1–5.3; expediente `2ed61fc`, `CARACTERIZACION_DATOS/GFAS/CARACTERIZACION_INCENDIOS_FIRMS_GFAS/`). Pendiente de revisión profunda del investigador y renumeración aprobada hacia §5.3 (Opción A).

- **Subsecciones propuestas:**
  - *5.3.1. Variabilidad estacional e interanual en `FIRMS/VIIRS` (`2019–2025`) y `GFAS v1.2` (`2019–2020`).*
  - *5.3.2. Contraste interinstrumental entre `FIRMS/VIIRS` y `GFAS v1.2` por escala espaciotemporal.*
  - *5.3.3. Emisiones y alturas de inyección en los episodios `E01`–`E15` y en el caso separado `septiembre de 2024`.*

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **`FIRMS/VIIRS` (`2019–2025`, `cont_comun` continental `306 × 263` celdas `0,1°`, `36` días sin filas tratados como cobertura indeterminada):** marcada estacionalidad julio–octubre y fuerte variabilidad interanual; máximos anuales en `2020` y `2024`; sensibilidad a `confidence ∈ {n, h}` documentada.<br>• **`GFAS v1.2` (`2019–2020`, colección base `19` variables, integración esférica exacta):** totales de masa (`PM₂,₅`, `CO`, `BC`, `OC`, `NOₓ`), potencia media diaria `P_G`, cocientes `CO/PM₂,₅` y `BC/OC`, y partición espacial: el **`43,5 %`** de la emisión continental de `PM₂,₅` en `2019–2020` (`55,3 %` en `E04`, `48,4 %` en `E13`) y el **`56,8 %`** en `septiembre de 2024` ocurren fuera de la huella Lambert `WRF–CHIMERE`.<br>• **Distinción entre masa acumulada e intensidad media diaria:** p. ej., `E03`/`E04` (`~34–35 kt d⁻¹` de `PM₂,₅` en `7–8 d`) frente a `E13` (`22,7 kt d⁻¹` en `33 d`, mayor acumulado) y `2024-09` (`46,8 kt d⁻¹` en `30 d`).<br>• **Alturas de inyección diagnósticas GFAS (`m AGL`):** salto de `~550–800 m` al ponderar por masa de `PM₂,₅` respecto de la mediana por celda (`mami = 1.333–2.293 m`, `apt = 1.966–3.242 m`), con cobertura condicional del `29,6 %` de celdas activas.<br>• **Contraste interinstrumental `S_V` vs. `P_G` (`2019–2020`):** incremento sistemático de la concordancia al agregar espacio y tiempo (de celda-día `0,1°` con `>98 %` ceros a regional diario `r = 0,906`, `ρ = 0,962` en `cont_comun`, bloques de `7 d` y mensual). Equivalencia `NetCDF` vs. `GRIB` verificada en `2024-09-01..12`. |
| **Posibles interpretaciones físicas (en discusión; NO conclusiones)** | • La elevada fracción de emisiones externas al dominio `WRF–CHIMERE` sugiere que el transporte transfronterizo desde fuentes situadas fuera de la malla podría contribuir sustancialmente a la carga regional durante episodios intensos, pero la magnitud de su arribo a receptores paraguayos depende de trayectorias, mezcla y remoción.<br>• El aumento de `mami`/`apt` al ponderar por masa sugiere que los incendios más intensos tenderían a inyectar humo a mayor altitud en el modelo de pluma de GFAS, aunque la inyección efectiva en un CTM depende de su propia parametrización (ver §5.6). |
| **Limitaciones metodológicas e instrumentales** | • `FIRMS/VIIRS` y `GFAS v1.2` comparten fundamentos radiativos satelitales (VIIRS vs. MODIS asimilado): su comparación es **interinstrumental**, no validación independiente frente a inventarios de terreno.<br>• La suma diaria muestreada `S_V` (MW) depende del horario de pasada S-NPP y la nubosidad; **no equivale** a energía radiativa total (FRE) ni a masa quemada.<br>• `mami`/`apt` solo están definidas en `~29,6 %` de las celdas activas; `offire` quedó excluido de toda normalización; los `36` días sin registros `VIIRS` (incluido `2024-09-26`) son cobertura indeterminada, no ausencia comprobada de incendios.<br>• `GFAS` original no es equivalente literal de `EMISf`/`_fem` de CHIMERE; existe solapamiento nominal `E03`/`E04` en `2019-09-12`. |
| **Inferencias a discutir con el investigador** | 1. Revisión profunda de la redacción ya incorporada preliminarmente en `04_resultados.tex` (actual §5.1) para verificar que ninguna frase presente la fracción externa (`43,5 %` / `56,8 %`) como explicación causal cerrada de los niveles medidos en superficie.<br>2. Ejecutar la renumeración aprobada §5.1 → §5.3 (Opción A) al editar `04_resultados.tex`. |

---

### Sección 5.4 · Regímenes de transporte lagrangiano (`HYSPLIT`)

**Estado:** `IP` (actualmente incorporada como §5.2 en `capitulos/04_resultados.tex`, pp. 225–227, Tablas 5.4–5.5 y Figura 5.4). Pendiente de revisión profunda del investigador y renumeración aprobada hacia §5.4 (Opción A).

- **Subsecciones propuestas:**
  - *5.4.1. Climatología operativa, estacionalidad y estructura vertical del transporte hacia Asunción (`2019–2021` y `2024–2025`).*
  - *5.4.2. Corredores de procedencia, cizalladura direccional y movimientos verticales en `E01`–`E15` y `septiembre de 2024`.*

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **Régimen plurianual (`hysplit_asu_48h.parquet`, receptor Asunción, `48 h`, `100 / 500 / 1.000 m AGL`, `GDAS1 1°`):** predominio de sectores norte/noreste durante la estación seca-primaveral y presencia recurrente de cizalladura direccional entre `100` y `1.000 m AGL` (`31–33 %` de horas con divergencia `>45°` a `−48 h`).<br>• **Episodios `E01`–`E15` y `2024-09`:** caracterización cuantitativa de sectores predominantes de procedencia, distancia recorrida a `−48 h`, fracción de trayectorias con subsidencia (`50–92 %` según episodio, con `92,1 %` en `E02`) y mediana de cizalladura direccional `100–1.000 m` (hasta `41,7°–60,9°` en `E11`–`E13`). |
| **Posibles interpretaciones físicas (en discusión; NO conclusiones)** | • La coexistencia de cizalladura direccional pronunciada entre `100` y `1.000 m` y altas frecuencias de subsidencia sugiere que las masas de aire que arriban a distintos niveles sobre Asunción pueden proceder de corredores geográficos distintos y que el transporte en altura no garantiza por sí solo la mezcla hacia la superficie.<br>• Los corredores norte/noroeste durante `E03`, `E04`, `E13` y `2024-09` son geométricamente compatibles con el paso sobre regiones de incendios intensos, sin demostrar por sí mismos la contribución másica al receptor. |
| **Limitaciones metodológicas e instrumentales** | • **Receptor único (Asunción):** las trayectorias calculadas hacia Asunción no describen automáticamente el transporte hacia el este del país (Ciudad del Este/Hernandarias).<br>• **Resolución y física del modelo:** forzamiento global `GDAS1` (`1°`, `~110 km`), duración acotada a `48 h` (sin capturar recirculación o transporte multidiario más largo), velocidad vertical `OMEGA` sin parametrización de convección profunda ni remoción húmeda (`tm_rain = 0`), y ausencia de dispersión turbulenta (trayectoria cinemática puntual).<br>• **Brechas temporales:** ausencia de `GDAS1` en `2022` y `ene.–sep. 2023`, además de `2019-01-01..02`. |
| **Inferencias a discutir con el investigador** | 1. Revisión profunda de la actual §5.2 en `04_resultados.tex` para asegurar que la conectividad geométrica de trayectorias no se lea como atribución cuantitativa de fuentes ni como prueba de eficiencia de transporte.<br>2. Ejecutar la renumeración aprobada §5.2 → §5.4 (Opción A) al editar `04_resultados.tex`. |

---

### Sección 5.5 · Condiciones de dispersión, mezcla vertical y remoción de partículas

**Estado:** `E` (expediente reproducible `45b95a3`, `METODOLOGIA/DISPERSION_MEZCLA_REMOCION_4_4_4/`, `INFORME.md`, `30` tablas y `5` figuras PDF). Pendiente de revisión científica del investigador, validación independiente e incorporación metodológica de §4.4.4.

- **Subsecciones propuestas:**
  - *5.5.1. Ciclos observados de ventilación superficial (`DINAC/Meteostat`) y altura de capa límite (`ERA5 BLH`).*
  - *5.5.2. Asociaciones empíricas condicionadas entre $\mathrm{PM}_{2,5}$ (`FIUNA` desarrollo 2A), viento, `BLH`, humedad relativa y giros bruscos de viento* (sede exclusiva de las medianas `rho_within` de `PM–HR`, remitidas desde §5.1.4).
  - *5.5.3. Diagnóstico de estabilidad térmica, inversiones, transiciones (`E03`, `E05`) y activación de deposición seca y húmeda (`WRF–CHIMERE`, `E01`–`E10`).*

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **Base empírica `2019–2020` (`17.544 h`):** `DINAC` (`86218/SGAS`) aporta `17.371` rapideces, `15.020` direcciones, `17.404` HR y `15.933` vectores horarios; `ERA5 BLH` proporciona continuidad horaria (`17.544` valores en `25,25° S, 57,50° O`).<br>• **Asociación `PM–HR` dentro de mes y fase (FIUNA desarrollo 2A, `19` pares sitio–semestre):** medianas de correlación de rangos `0,085` (`PM₁`), `0,041` (`PM₂,₅`) y `−0,039` (`PM₁₀`); al restringir a `HR ≤ 80 %`, pasan a `0,023`, `0,014` y `−0,068`.<br>• **Contraste estratificado viento regional × `BLH` (corte de tercil inferior, anomalías de `PM₂,₅`, remuestreo por bloques de `7` y `14 d`):** diferencia positiva («ambos bajos» menos «ambos por encima») en los `11` sitios FIUNA, abarcando `1,74–9,90 µg m⁻³`.<br>• **Giros bruscos de viento (`≥90°`, `43` eventos, `439` contrastes estación–giro frente a controles del mismo mes/hora):** mediana de diferencia `+1,35 µg m⁻³`, pero con fuerte dispersión entre eventos (`−14,29` a `+21,77 µg m⁻³`); p. ej., en el giro de `E03` la mediana FIUNA descendió (`14,69 → 8,47 µg m⁻³`), mientras que en `E05` aumentó (`9,66 → 15,78 µg m⁻³`) aun cuando CHIMERE descendió (`8,59 → 4,04 µg m⁻³`).<br>• **Estabilidad vertical simulada (`WRF`, `E01`–`E10`, `2.016` horas-episodio en `86218`):** `632` horas con inversión térmica entre los niveles de masa `1` y `4`; número de Richardson de capa definido en `1.829` horas.<br>• **Deposición simulada (`CHIMERE`, `332` intervalos únicos de `6 h` en Asunción, `E01`–`E10`):** los `99` intervalos con `topc > 0` coincidieron exactamente con depósito húmedo positivo de `BCAR`, `OCAR`, `PPM` y `DUST` (y `0` en los `233` intervalos secos); el depósito seco fue positivo en los `332` registros. |
| **Posibles interpretaciones físicas (en discusión; NO conclusiones)** | • Las anomalías positivas de `PM₂,₅` cuando coinciden bajo viento y baja `BLH` son compatibles con una menor ventilación horizontal y vertical que favorecería la acumulación local, pero podrían estar parcialmente confundidas con estacionalidad residual, procedencia del aire, emisiones locales y humedad.<br>• La heterogeneidad de respuesta de `PM₂,₅` ante giros `≥90°` sugiere que un giro de viento puede asociarse tanto a limpieza posfrontal como a advección de masas cargadas o resuspensión local, impidiendo tratar el giro local como sinónimo de ventilación limpia.<br>• La diferencia de comportamiento entre `E03` y `E05` ilustra cómo la evolución observada durante una transición puede apartarse de la simulada por el modelo químico. |
| **Limitaciones metodológicas e instrumentales** | • **Correlación `PM–HR`:** los registros ópticos no permiten separar el efecto físico del crecimiento higroscópico/composición del aerosol de la respuesta instrumental del sensor.<br>• **Ausencia de pluviometría horaria observada:** `DINAC` registra solo `2` horas con precipitación informada en `2019–2020`, impidiendo validar empíricamente la remoción húmeda o definir controles observados sin lluvia.<br>• **Forzamiento compartido en deposición:** la coincidencia `99/99` entre lluvia `WRF`/`CHIMERE` y depósito húmedo caracteriza la consistencia interna del esquema numérico, **no** constituye validación independiente ni cuantifica la eficiencia real de lavado atmosférico.<br>• **Incertidumbre de emplazamiento y celda:** discrepancia de `~12 km` en las coordenadas históricas atribuidas a `WMO 86218` (cambia el MAE térmico en `E08` de `3,50` a `2,46 °C`) y diferencia de hasta `1.028,75 m` (mediana `19,25 m`) entre dos celdas `ERA5 BLH` adyacentes. La verificación de `PBLH` carece de radiosondeos locales. |
| **Inferencias a discutir con el investigador** | 1. Resolución o tratamiento editorial de la discrepancia de coordenadas de `86218` (ficha instrumental pendiente).<br>2. Selección de casos de transición (`E03`, `E05` u otros) que ilustren mejor la heterogeneidad sin sobreinterpretar episodios individuales.<br>3. Separación clara entre la evidencia empírica (`DINAC`/`FIUNA`) y los diagnósticos puramente simulados (`WRF`/`CHIMERE` deposición y perfiles). |

---

### Sección 5.6 · Evaluación sistemática de las simulaciones atmosféricas (`WRF–CHIMERE`)

**Estado:** `E` (expediente consolidado `3c85e87`, `CARACTERIZACION_DATOS/CHIMERE/EVALUACION_WRF_CHIMERE/`, `INFORME.md`, `7` tablas `.tsv`, `3` figuras PDF/PNG). Mantiene separación estricta entre campañas (`2019–2020` vs. `2024-09`) y sello experimental 2A (`E11`–`E15` cerrados respecto de FIUNA).

- **Subsecciones propuestas:**
  - *5.6.1. Verificación meteorológica homogénea de `WRF 4.3.3` (`E01`–`E15` y correcciones de `septiembre de 2024`).*
  - *5.6.2. Evaluación de `PM₂,₅` superficial de `CHIMERE` frente a `FIUNA cubre_6` en `E01`–`E10` (`desarrollo_completo`) y representatividad intra-celda.*
  - *5.6.3. Evaluación separada del episodio extremo `septiembre de 2024` (`CHIMERE` frente a `MADES` y columnas `TROPOMI NO₂/CO`).*
  - *5.6.4. Diagnóstico físico vertical (`_fem`, `_out` 3D) y de condiciones químicas de borde (`IBC`, `LMDz4-INCA3`) en `E01`–`E10` y `E13`.*

| Dimensión | Contenido delimitado |
|---|---|
| **Resultados obtenidos (verificados)** | • **Meteorología WRF `2019–2020` (`3.456 h` deduplicadas, Asunción `WMO 86218`):** `T2` sesgo `+1,32 °C` (`RMSE 3,10 °C`, `r = 0,932`); `MSLP` sesgo `−1,61 hPa` (`RMSE 2,09 hPa`, `r = 0,967`); `WSPD 10 m` sesgo `+0,56 m s⁻¹` (`RMSE 1,94 m s⁻¹`, `r = 0,659`); `WDIR` MAE `33,1°` (rotada) vs. `32,9°` (sin rotar); `PBLH` vs. `ERA5` `+343,8 m` (`r = 0,749`). Comportamiento homogéneo entre `E01`–`E10` y `E11`–`E15`.<br>• **Meteorología WRF `2024-09` (`720 h`, Asunción `WMO 86218`):** corregir `PSFC → MSLP` reduce el sesgo de presión de `−11,39` (`RMSE 11,55`) a `−1,86 hPa` (`RMSE 2,73 hPa`, `r = 0,944`); la rotación Lambert (`α = 0,378°`) tiene efecto `<0,2°` en `WDIR` (`37,68°` vs. `37,85°`); `T2` `+3,49 °C` (`r = 0,897`); `WSPD` `+0,99 m s⁻¹` (MADES est. `2–7`: `+0,75` a `+3,67 m s⁻¹`); `PBLH` vs. `ERA5` `+660,7 m` (`r = 0,612`).<br>• **`CHIMERE` vs. `FIUNA cubre_6` (`E01`–`E10`, operador estricto §4.5.4 sin `24 h` iniciales, `1.776 h`):** en `nucleo_urbano_9`, obs. `9,22` (`P90 = 18,75`) vs. mod. `8,61` (`P90 = 14,27 µg m⁻³`), sesgo `−0,60`, `MAE 4,80`, `RMSE 8,11`, `r = 0,391`, `ρ = 0,508`, desfase óptimo `0 h`; masa columnar hidrostática `M_col = 33,73 mg m⁻²` con `r_col = 0,242`, `ρ_col = 0,324`. En `Cerrito`, obs. `14,59` vs. mod. `6,16 µg m⁻³` (sesgo `−8,43`, `r = 0,149`, `ρ = 0,485`, `ρ_col = 0,349`, desfase `−2 h`).<br>• **Variabilidad intra-celda (`9 km`):** `5` estaciones FIUNA (`2, 4, 5, 6, 7`) caen en la misma celda CHIMERE `(77, 119)` (`mod_mean = 8,61 µg m⁻³`), mientras sus observaciones simultáneas tienen rango horario mediano de `5,62 µg m⁻³` (`P90 = 20,34 µg m⁻³`, `std` mediana `2,30 µg m⁻³`).<br>• **Caso separado `2024-09` (`CHIMERE` vs. `MADES`):** en el CSV completo disponible (`01–22 sep`, `408 h` válidas con brechas), Asunción/Central (est. `1–4`) presenta obs. `32,14` vs. mod. `14,22 µg m⁻³` (sesgo `−17,92`, `r = 0,408`, `ρ = 0,647`) y CDE/Hernandarias (est. `5–7`) obs. `27,21` vs. mod. `9,68 µg m⁻³` (sesgo `−17,53`, `r = 0,482`, `ρ = 0,756`). En la subventana de trazabilidad ARGENCON (`01–16 sep`, `299 h`), sesgo `−20,57` (`ρ = 0,707`) y `−23,16 µg m⁻³` (`ρ = 0,751`), respectivamente. Complemento multiorbital `TROPOMI NO₂/CO` (`28` días, ARGENCON 2026) reutilizable en este caso.<br>• **Diagnóstico vertical (`_fem`, `_out` 3D) y bordes (`IBC`) en `E01`–`E10` y `E13` (sin FIUNA):** `_fem` inyecta `59,9–77,6 %` bajo `450 m AGL` (`z_inj` media `309–499 m`, frente a `mami` GFAS `1.404–2.293 m`); en `_out` (Asunción), la capa superficial (`0–18 m`) contiene `0,46–0,85 %` de la masa columnar, `PBLH` concentra `19,1–33,7 %` y `66,7–80,9 %` reside por encima de `1.200 m AGL` (razón mediana `C₁ / C_col` entre `1,94` y `4,14`); en `IBC` (`LMDz4-INCA3`), la `std` diaria intra-mes de `CO` en el borde norte es `0,00 ppb` en todos los episodios contenidos en un mes (`CO_north = 120–384 ppb`, `BC+OC` fino de referencia `0,24–1,35 µg m⁻³`). |
| **Posibles interpretaciones físicas (en discusión; NO conclusiones)** | • La subestimación de extremos en `E01`–`E10` y de la magnitud media en `2024-09` (`56–64 %`) es físicamente compatible con la concurrencia de varios factores: (i) emisiones externas al dominio (`43,5–56,8 %`) representadas mediante bordes químicos climatológicos mensuales sin resolución de pulsos diarios; (ii) mayor profundidad de `PBLH` y mayor rapidez de viento en WRF; (iii) diferencias entre la inyección vertical `_fem` y las alturas de pluma observadas; y (iv) heterogeneidad subcelda (`9 km`) y diferencias instrumentales.<br>• **Reserva causal estricta:** el diagnóstico realizado **no demuestra** la fracción de error atribuible a cada uno de estos mecanismos, ya que sus efectos pueden superponerse o compensarse parcialmente en ausencia de simulaciones de sensibilidad controladas.<br>• La menor correlación de `M_col` frente a la capa superficial (`ρ_col = 0,324` vs. `ρ_sfc = 0,508`) y la gran proporción de masa por encima de `1.200 m` son consistentes con la presencia de aerosoles transportados en altura parcialmente desacoplados del nivel superficial. |
| **Limitaciones metodológicas e instrumentales** | • **Sello experimental 2A:** la evaluación `CHIMERE`–`FIUNA` cubre únicamente `E01`–`E10`; **`E11`–`E15` permanecen sellados** y solo podrán abrirse en una única pasada congelada bajo protocolo cerrado.<br>• **Representatividad espacial:** comparación punto-estación frente a celda de `9 km` (cuantificada por el rango intra-celda de `5,62 µg m⁻³`).<br>• **Referencia inter-modelo y sin calibración local:** `PBLH` WRF se compara con `ERA5 BLH` (no con radiosondeos); `Meteostat` puede contener rellenos de modelo; `FIUNA` y `MADES` son redes con principios instrumentales y coberturas distintas (`408 h` con brechas en `01–22 sep` en `2024-09`; extensión al mes completo pendiente).<br>• **Operador satelital `TROPOMI` (`2024-09`):** `CO` con *averaging kernel* incorpora contribución *a priori*; las columnas troposféricas no equivalen directamente a concentraciones superficiales. |
| **Inferencias a discutir con el investigador** | 1. Nivel de detalle de la evaluación `TROPOMI NO₂/CO` (`2024-09`) a reproducir en §5.6.3 (confirmar trazabilidad de la regla de selección diaria de órbitas).<br>2. Confirmar el criterio de exclusión de productos satelitales secundarios (`MODIS AOD`, `GOES-16`, `TROPOMI E01`, `HCHO/AER_AI`) del núcleo cuantitativo del Capítulo 5.<br>3. Definir en qué momento (y bajo qué reglas congeladas) se ejecutará la pasada única sobre `E11`–`E15` (`prueba_principal`).<br>4. Mantener en §5.6 el hallazgo vertical/columnar estrictamente como diagnóstico físico del modelo, sin afirmar todavía si mejorará o no una corrección estadística en Eje III. |

---

### Sección 5.7 · Síntesis físico-observacional de episodios (articulación del Eje I)

**Estado:** `C` (condicionada a la definición metodológica de §4.4.5, actualmente pendiente, y a la selección de episodios por el investigador).

| Dimensión | Contenido delimitado |
|---|---|
| **Propósito acotado** | Integrar en una tabla/síntesis comparativa la evidencia descriptiva de las secciones `5.1`–`5.6` sobre un conjunto acotado de episodios seleccionados por el investigador (p. ej., contrastando episodios con distinta intensidad de incendios, ubicación interna/externa de fuentes, cizalladura/subsidencia, ventilación local y desempeño de `WRF–CHIMERE`, manteniendo `E11`–`E15` sin cruce con FIUNA mientras permanezca el sello), y acoger —junto con el Cap. 6— el desarrollo interpretativo diferido de los extremos observacionales (`18/06/2019`, `01/10/2019`) resumidos empíricamente en §5.1.5. |
| **Límite epistemológico** | Presentar únicamente **coincidencias y divergencias observables entre dominios de evidencia** (observación superficial, incendios, trayectorias, dispersión y simulación), identificando explícitamente los episodios **indeterminados o discordantes** (p. ej., `E02`, `E05`, `18/06/2019`, `01/10/2019`) sin forzar una clasificación causal cerrada. |
| **Decisiones reservadas al investigador** | 1. Definir si §5.7 se incluye como sección de cierre del Eje I en Resultados o si su contenido integrador pasa directamente al Capítulo 6 (*Discusión*).<br>2. Seleccionar los episodios representativos (incluyendo casos negativos o discordantes). |

---

### Sección 5.8 · Predicción horaria de $\mathrm{PM}_{2,5}$ mediante aprendizaje automático (Eje II / H2)

**Estado:** `P` (**Pendiente experimental** — sin base experimental válida ejecutada).

- **Estructura receptora prevista (sin anticipar resultados, predictores ni arquitecturas):**
  - *5.8.1. Población evaluable efectiva, particiones temporales y desempeño de las referencias base.*
  - *5.8.2. Comparación controlada de desempeños por horizonte de pronóstico y por estación/grupo.*
  - *5.8.3. Evaluación del aporte incremental de los grupos de variables admisibles al origen de emisión.*
  - *5.8.4. Desempeño estratificado durante transiciones (inicio, persistencia y disipación de episodios).*
- **Restricciones estrictas:** no se presupone qué grupos de variables (historia local, meteorología, multifracción, red espacial, indicadores de incendios o transporte) aportarán ganancia incremental, ni a qué horizontes, ni qué familia de modelos resultará superior. Quedan contemplados explícitamente resultados positivos, nulos, negativos o inconclusos respecto de H2.

---

### Sección 5.9 · Integración de simulaciones atmosféricas y aprendizaje automático (Eje III / H3)

**Estado:** `P` (**Pendiente experimental** — sin experimentos ejecutados).

- **Estructura receptora prevista (sin anticipar resultados, predictores ni arquitecturas):**
  - *5.9.1. Población común modelo–observación y referencias crudas/básicas de comparación.*
  - *5.9.2. Evaluación de estimación y corrección retrospectiva fuera de episodio (magnitud, extremos y fase).*
  - *5.9.3. Contraste controlado de información física adicional y análisis de transferencia entre episodios o redes.*
- **Restricciones estrictas:** no se anticipa si la información vertical, columnar o meteorológica de `WRF–CHIMERE` producirá mejoras generalizables fuera de los episodios de ajuste, ni se presupone un método o arquitectura de integración. Se mantendrá separación explícita entre corrección retrospectiva (con forzamiento de análisis) y eventual aplicabilidad ex ante.

---

## 3. Registro consolidado de inferencias que requieren discusión con el investigador

Antes de redactar o consolidar las secciones pendientes del Capítulo 5 (y de revisar las preliminares actuales), se someten a decisión del investigador **ocho fronteras inferenciales críticas**:

| # | Evidencia disponible | Inferencia que NO debe presentarse como conclusión establecida | Decisión / discusión requerida con el investigador |
|---|---|---|---|
| **1** | Menores medias de `PM₂,₅`/`PM₁₀` en FIUNA que en MADES `2021` y transiciones abruptas en `Estacion3`, `4` y `6`. | Atribuir las diferencias a deriva calibrable conocida, fallo específico del sensor o sesgo de una sola red. | Determinar alcance descriptivo en §5.1 (FIUNA: `Estacion4` en §5.1.4 y nota breve de integridad `2021` en §5.1.1) y en §5.2 (contraste `2021` tal como está o tras cotejo adicional de metadatos MADES). |
| **2** | Extremos horarios de `PM₁₀` con `HR > 91 %` (`18/06/2019`) y correlaciones `PM–HR` débiles (`0,041` en `PM₂,₅`, `0,014` con `HR ≤ 80 %`, ubicadas en §5.5.2). | Separar cuantitativamente el crecimiento higroscópico real del aerosol frente a un artefacto óptico del OPC–N2. | Mantener resumen empírico en §5.1.5 (con desarrollo interpretativo diferido a §5.7 / Cap. 6) y cuantificación `PM–HR` en §5.5.2 sin corregir ni descartar arbitrariamente observaciones. |
| **3** | Anomalías positivas de `PM₂,₅` (`+1,74` a `+9,90 µg m⁻³`) en el estrato conjunto de bajo viento y baja `BLH`, y respuesta heterogénea a giros `≥90°` (`−14,29` a `+21,77 µg m⁻³`). | Afirmar una relación causal directa de ventilación/limpieza posfrontal desacoplada de emisiones, procedencia y humedad. | Acordar el peso de estas asociaciones estratificadas y la selección de transiciones de estudio (`E03`, `E05`). |
| **4** | `43,5 %` (`2019–2020`) y `56,8 %` (`2024-09`) de las emisiones `GFAS` fuera del dominio `WRF–CHIMERE`, junto con bordes `IBC` mensuales estáticos (`std = 0,00 ppb` intra-mes). | Cuantificar qué fracción del sesgo negativo de `PM₂,₅` en `CHIMERE` se debe específicamente a los bordes externos. | Confirmar que se formule como limitación estructural comprobada de los bordes y factor plausible concurrente, no como atribución causal aislada. |
| **5** | `PBLH` de WRF superior a `ERA5` (`+343,8 m` en `2019–2020`; `+660,7 m` en `2024-09`) y viento superficial sobrestimado (`+0,56` y `+0,99 m s⁻¹`). | Concluir que WRF sobreestima la capa límite real (al faltar sondeos) o que ese sesgo explica por sí solo la subestimación de `PM₂,₅`. | Mantener explícito el carácter inter-modelo de `WRF` vs. `ERA5` y la concurrencia no descompuesta con emisiones e inyección `_fem`. |
| **6** | Inyección efectiva `_fem` concentrada bajo `450 m AGL` (`59,9–77,6 %`) frente a `mami` GFAS (`1.404–2.293 m`) y `66,7–80,9 %` de masa columnar `_out` por encima de `1.200 m AGL`. | Afirmar que la parametrización `_fem` es errónea o anticipar que variables columnares/verticales mejorarán modelos de IA en Eje III. | Presentar ambos resultados como diagnóstico físico objetivo de la estructura vertical del modelo, dejando su eventual uso predictivo estrictamente abierto. |
| **7** | Correlación espacial entre estaciones FIUNA (`ρ ≈ 0,74` urbano, `0,50` con Cerrito) y `CCF` máxima en `0` o `−1 h`. | Inferir dirección física de transporte o advección intra-urbana a partir de correlaciones o desfases estadísticos. | Preservar la separación conceptual de §4.3.4 entre coherencia estadística, anticipación y advección física. |
| **8** | Disponibilidad de datos `E11`–`E15` (`prueba_principal`) y `MADES 2024–2026`. | Abrir `E11`–`E15` contra FIUNA antes de cerrar el protocolo o extrapolar `2019–2020` / `2024-09` como comportamiento general de Paraguay. | Ratificar el momento de apertura congelada de `E11`–`E15` y el alcance geográfico/temporal que asumirá la tesis. |

---

## 4. Frontera editorial propuesta entre Resultados (Cap. 5), Discusión (Cap. 6) y Conclusiones (Cap. 7)

| Capítulo | Qué incluye | Qué excluye estrictamente |
|---|---|---|
| **Cap. 5 · Resultados** | Cifras, tablas, figuras, poblaciones efectivas, denominadores, análisis de sensibilidad y limitaciones directamente ligadas al dato o al operador de cada análisis. Notas breves y explícitamente delimitadas sobre coherencia o divergencia observada entre resultados. | Discusión extensa con literatura previa, cierre de hipótesis físicas no demostradas, justificación retrospectiva de diseños de IA y conclusiones generales. |
| **Cap. 6 · Discusión** | Confrontación con el marco teórico (Cap. 2) y el estado del arte (Cap. 3), examen de hipótesis físicas alternativas y limitaciones transversales, contraste global de H1, H2 y H3 una vez completados los experimentos, e implicaciones para monitoreo y modelización en Paraguay. | Introducción de nuevos cálculos no reportados en Resultados o afirmaciones causales sin respaldo experimental. |
| **Cap. 7 · Conclusiones** | Síntesis concisa de los hallazgos establecidos en correspondencia estricta con objetivos e hipótesis, limitaciones estructurales y líneas futuras. **Redacción y alcance reservados íntegramente a la decisión final del investigador.** | Extrapolaciones fuera del soporte observado/evaluado o hallazgos dependientes de experimentos aún pendientes. |

---

## 5. Secuencia sugerida de revisión con el investigador

1. **Índice general del Capítulo 5 y decisiones editoriales de §5.1 (aprobados):** fijada la **Opción A** (§5.1 exclusiva de LME–FIUNA en `§§5.1.1–5.1.5`, §5.2 propia para MADES, Incendios §5.3, Transporte §5.4, Dispersión §5.5, `WRF–CHIMERE` §5.6, Síntesis Eje I §5.7, Eje II §5.8 y Eje III §5.9) junto con el cierre editorial de §5.1 (`PROPUESTA_5_1_FIUNA.md`).
2. **Resolver las ocho fronteras inferenciales de la Sección 3** y decidir qué tablas y figuras de los expedientes de `§5.2`, `§5.5` y `§5.6` pasan al cuerpo principal frente a anexos (las de `§5.1` quedan ya fijadas).
3. **Revisar en profundidad §5.3 y §5.4** (actuales §5.1 y §5.2 en `04_resultados.tex`) para alinearlas con la separación estricta entre resultado, hipótesis interpretativa y limitación, aplicando su renumeración al intervenir el manuscrito.
4. **Mantener §5.8 y §5.9 abiertas sin anticipar predictores ni arquitecturas** hasta que el investigador apruebe y ejecute el programa experimental de los Ejes II y III (§4.6–§4.8).
