# Síntesis de fundamentos para el diseño experimental de predicción horaria de PM₂.₅ (FIUNA)

**Fecha:** 21 de diciembre de 2026  
**Propósito:** articular, a partir del conocimiento ya acumulado, los fundamentos científicos que orientan el diseño experimental de la predicción horaria de `PM₂.₅` en la red FIUNA. El documento no propone una configuración definitiva ni justifica retrospectivamente una selección de modelos; identifica decisiones justificables ahora y cuestiones que requieren contrastación experimental.  
**Alcance:** tesis de maestría. No se realizaron nuevas búsquedas bibliográficas, no se ejecutaron experimentos, no se consultaron datos reservados de prueba y no se modificó el manuscrito.

## Fuentes revisadas

- Manuscrito (contexto): `tesis_maestria/capitulos/02_marco_teorico.tex` (C1–C3: calidad del aire/PM; C5–C7: representación, aprendizaje supervisado, secuencial/atención, generalización/modelos de referencia, integración física–estadística y evaluación); `tesis_maestria/capitulos/03_estado_del_arte.tex` (observaciones, simulación/pronóstico físico-químico, predicción sobre registro, integración física–estadística, síntesis); `tesis_maestria/capitulos/03_metodologia.tex` §4.1, §4.2.1, §4.2.3–§4.2.4, §4.3.1–§4.3.3, §4.3.5–§4.3.6, §4.6.1.
- Expedientes de metodología/investigación: `METODOLOGIA/DICTAMEN_4_1_Y_HIPOTESIS.md`; `METODOLOGIA/CONSOLIDACION_4_3_3.md`; `METODOLOGIA/CONSOLIDACION_4_6_1.md`; `METODOLOGIA/PROPUESTA_4_6_1.md`; `METODOLOGIA/REVISION_EDITORIAL_TRANSVERSAL_CAPITULO_4.md`.
- Bloques teóricos C3–C7 (investigación): `IA/C3/CODEX/INFORME_FINAL_C3.md`, `IA/C4/CODEX/INFORME_FINAL_C4.md`, `IA/C5/CODEX/INFORME_FINAL_C5.md`, `IA/C6/CODEX/INFORME_FINAL_C6.md`, `IA/C7/CODEX/INFORME_FINAL_C7.md` (e informes consolidados asociados).
- Evidencia empírica FIUNA: `CARACTERIZACION_DATOS/FIUNA/CARACTERIZACION_HORARIA_DESARROLLO_2A/INFORME.md` (bloque `desarrollo_completo` 2A, 2019-04-01T00:00:00Z a 2020-05-01T00:00:00Z, sin reserva de prueba ni 2021). Manifesto de particiones: `METODOLOGIA/PARTICIONES_TEMPORALES_FIUNA_2A/MANIFIESTO_PARTICIONES_2A.json` (esquema 2A, preliminar).

## Marco de decisión (restricciones transversales)

- **Hipótesis aprobadas (§4.1):** H1 vincula episodios con transporte/acumulación/mezcla/remoción; H2 postula valor predictivo adicional de meteorología e indicadores de incendios/transporte disponible al corte, dependiente del horizonte y del régimen; H3 postula que reconstrucciones atmosféricas contienen información física/temporal aprovechable por ML en episodios distintos a los de ajuste. Las cautelas del dictamen 4.1 siguen vigentes: distinguir hipótesis sustantiva, cautela y compromiso de decisión; H1b (dilución/incorporación por mezcla) requiere evidencia vertical y no debe tratarse como hipótesis superficial cerrada; la procedencia temporal (ex ante vs. condicionada a reconstrucción) debe declararse en cada experimento.
- **Unidad y variable objetivo preliminares (§4.6.1):** concentración superficial media horaria de `PM₂.₅` (`µg m⁻³`), unidad primaria estación–hora por horizonte; series regionales y AQI móvil complementarios. Convención temporal aprobada preliminarmente: origen `t_n` al cierre de la última hora de referencia, `Δt=1 h`, blanco `[t_n+(h-1)Δt, t_n+hΔt)`, `h=1` primera hora posterior al origen; distinguir corte, emisión y hora de validez.
- **Separación temporal y fuga:** el diseño debe respetar disponibilidad al corte (C3/C7), no usar información futura/etiquetas/umbrales calculados fuera del entrenamiento del pliegue (O5 de 4.3.6), y separar reconstrucción/corrección retrospectiva/predictibilidad condicionada/pronóstico genuino (§4.1.4, C7).
- **Calidad de datos:** la admisibilidad y agregación horaria dependen de §4.3.1–§4.3.5 (UTC reconstruida, incertidumbre subhoraria residual, duplicados, estabilidad instrumental, cobertura `>=6` observaciones válidas por hora). La representatividad es instrumental/operativa, no metrológica absoluta.

---

## 1. Representación del problema predictivo

### Fundamentos teóricos desarrollados
- C3 formaliza la generalización bajo dependencia temporal: la ley de evaluación debe corresponder al uso real (copia independiente, continuación temporal, regla ajustada); el tamaño efectivo depende de autocorrelación y del observable; las referencias deben ser admisibles al corte.
- C7 distingue estimando, origen de pronóstico, recepción de etiquetas y tipos de resultado (reconstrucción, corrección retrospectiva, predictibilidad condicionada, pronóstico genuino). También separa diagnóstico de episodios de verificación sobre todos los orígenes admisibles.
- El marco teórico (cap. 2) fija la escala física: promedios horarios, no invertibilidad de la agregación temporal, diferencia entre concentración física y evaluación sanitaria/AQI, y naturaleza multiescala del aerosol.

### Evidencia aportada por el estado del arte
- Los estudios comparados no son directamente jerarquizables por usar variables objetivo, soportes, horizontes, referencias y protocolos distintos (Asunción AQI/PM, Lima, Santiago, Arequipa, Buenos Aires, humo EE. UU., etc.).
- El desempeño depende de la tarea: predecir continuación de serie, sitio con entradas enmascaradas, transferencia entre ciudades o decisión operativa son problemas distintos.
- La literatura advierte que mejorar métricas agregadas no equivale a anticipar transiciones o episodios; y que evaluación/protocolos mal alineados producen conclusiones engañosas.

### Evidencia empírica obtenida de FIUNA
- Producto horario validado con cobertura `pm25_cubre_6`; en desarrollo 2A hay 96.423 horas-estación válidas (93.523 núcleo 10 estaciones; 2.900 de Estación 1 solo ene–abr 2020), 9.504 horas calendario, solo 19 huecos internos y 96.080 orígenes comunes a los 5 horizontes (`comun_5h`).
- Fuerte heterogeneidad por estación (niveles, ciclos, disponibilidad de Estación 1, patrón rural Cerrito). La cobertura metrológica no es homogénea y Cerrito carece de variables meteorológicas originales.
- La distribución de incrementos es de colas pesadas y asimétrica; episodios y cambios de régimen existen pero no dominan todas las horas.

### Decisiones que pueden justificarse actualmente
- Mantener como **tarea principal** la predicción de `PM₂.₅` horario por estación y horizonte (estación–hora), con origen/corte/validez explícitos.
- Mantener AQI móvil solo como **tarea complementaria potencial**, no como blanco principal ni compromiso definitivo.
- Formular y reportar experimentos por horizonte (`h=1,3,6,12,24`) y por estación/grupo, además de agregados; no colapsar todo en una sola métrica global.
- Tratar las series regionales como análisis complementario, no como sustituto de la evaluación estación–hora.

### Cuestiones que todavía requieren contrastación experimental
- Predicción directa del nivel `c_{t+h}` vs. predicción de incremento `Δ_h c_t` vs. anomalía respecto de perfil horario-estacional estimado en entrenamiento.
- Modelos locales por estación vs. modelo global con identificador/codificación de estación vs. esquemas jerárquicos/transferencia.
- Si conviene modelar la red conjunta (multisalida/multisitio) o modelos independientes, dado el trade-off entre coherencia espacial y heterogeneidad.
- Cómo tratar Estación 1 (corta, solo verano-otoño 2020) y Cerrito (rural, sin meteo local): inclusión con enmascaramiento, modelo aparte o solo evaluación secundaria.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** mantener la rejilla 1–24 h y la convención temporal de §4.6.1.
- **No justificado aún:** fijar AQI móvil como tarea definitiva; usar agregados regionales como métrica principal; asumir que un único modelo global es adecuado para todas las estaciones.
- **Contradicción a evitar:** evaluar en población/soporte distinto al de entrenamiento sin declararlo (p. ej., mezclar estaciones/períodos no comparables) o interpretar resultados condicionados a insumos no disponibles al corte como pronóstico operativo.

## 2. Selección de variables de entrada

### Fundamentos teóricos desarrollados
- C2/C7 (marco de integración) establecen que añadir una variable solo tiene valor si aporta información condicional al corte sobre el objetivo; la ganancia depende del estimando y puede ser nula o negativa en ajuste finito.
- C7 distingue mecanismos de integración física–estadística (extracción al receptor, corrección residual, emulación, restricciones) y exige declarar objeto alterado y verificador.
- El marco físico indica controles relevantes: emisiones, transporte/advección, mezcla de capa límite, humedad/precipitación/remoción, radiación/ciclo diurno-estacional.

### Evidencia aportada por el estado del arte
- La meteorología y los indicadores de incendio/transporte pueden mejorar pronósticos, pero el efecto depende de horizonte, codificación, calidad y disponibilidad del forzante (AirPhyNet/PM2.5-GNN/Buenos Aires/Aburrá).
- Variables satelitales o de reanálisis pueden no aportar mejora incremental bajo ciertos protocolos (TROPOMI en Buenos Aires; ablaciones con ERA5 muestran sensibilidad de implementación).
- Los sistemas de humo/CTM sufren rezago, incertidumbre de emisiones/inyección y sesgos; su uso ex ante exige prueba de disponibilidad.

### Evidencia empírica obtenida de FIUNA
- Estructura temporal fuerte: ciclo diurno y modulación hora×semestre explican hasta ~19% de varianza en núcleo (más en algunas estaciones), con patrón bimodal urbano y patrón rural distinto en Cerrito.
- Dependencia espacial simultánea alta en área metropolitana (Spearman anomalías ~0.69–0.74 en pares urbanos) y señal regional con Cerrito (~0.52), pero CCF incondicional no muestra desfase lineal fijo exploitable.
- Calidad de datos: humedad relativa afecta respuesta OPC-N2 (diagnóstico por estratos); hay cambios de nivel/corridas/ceros y heterogeneidad entre estaciones; la incertidumbre subhoraria UTC residual se conserva.
- Disponibilidad local: FIUNA provee PM y meteo local en 10 estaciones (Cerrito sin meteo); fuentes externas disponibles en expediente: Meteostat/ERA5/GDAS/FIRMS/TROPOMI/CAMS/WRF-CHIMERE, con coberturas y latencias heterogéneas.

### Decisiones que pueden justificarse actualmente
- **Núcleo mínimo defendible (siempre disponible al corte):** historia reciente de `PM₂.₅` de la estación, codificación cíclica de hora, indicador/ codificación estacional (mes o semestre), identificador de estación/tipología.
- **Candidatos físicos a contrastar en bloques** (no todos obligatorios): meteorología observada/reanálisis disponible al corte (temperatura, presión, viento, humedad, precipitación cuando exista), agregados espaciales contemporáneos de la red (solo con control causal de faltantes), indicadores de fuego/transporte (FIRMS/HYSPLIT) y productos de modelo (CAMS/WRF-CHIMERE) únicamente con etiqueta clara de disponibilidad.
- Evaluar aportes por **ablación incremental** sobre la misma partición/horizonte/referencia, no por incorporación indiscriminada.

### Cuestiones que todavía requieren contrastación experimental
- Valor real de variables meteorológicas locales vs. reanálisis vs. pronóstico meteorológico, considerando latencia y calidad.
- Aporte de FIRMS/HYSPLIT/CAMS/CHIMERE para transiciones/episodios, especialmente bajo H2/H3.
- Cómo codificar humedad y viento sin introducir fuga ni sobreajuste (valores instantáneos, agregados, rezagos, interacciones).
- Tratamiento de faltantes de covariables (máscara, imputación causal, restricción de muestra) y su efecto.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** priorizar la historia de PM y calendario/ciclo; probar covariables atmosféricas por horizonte.
- **Débil o prematuro:** incluir todas las fuentes externas por defecto; usar campos de reanálisis retrospectivo como si fueran pronóstico disponible; usar indicadores de incendios sin verificar latencia efectiva al corte.
- **Contradicción a evitar:** concluir apoyo a H2/H3 por usar predictores no disponibles operacionalmente (información ex post) o por comparar modelos con conjuntos de información distintos sin control.

## 3. Retardos y ventanas temporales

### Fundamentos teóricos desarrollados
- C3: la memoria efectiva depende de la dependencia temporal; no se debe confundir tamaño nominal con información independiente. También advierte contra reglas universales de “tamaño de entrenamiento” por autocorrelación.
- C4/C5: árboles/boosting usan representaciones tabulares de rezagos/estadísticos; RNN/TCN/Transformers difieren en acceso a memoria, costo y riesgo de sobreajuste; la ventana útil es una hipótesis empírica acotada por estructura temporal.
- C7: toda ventana/feature debe ser construible con información disponible al origen.

### Evidencia aportada por el estado del arte
- Los estudios usan ventanas diversas (horas a días) y el beneficio depende del horizonte y arquitectura; no hay ventana universal.
- En señales horarias contaminadas, retardos cercanos y ciclos diarios suelen ser informativos; horizontes más largos reducen la ventaja de la persistencia reciente.

### Evidencia empírica obtenida de FIUNA
- ACF de anomalías (Pearson): mediana 0.818 (1 h), 0.509 (3 h), 0.254 (6 h), 0.100 (12 h), eco 0.124 (24 h), cola débil 0.035–0.058 (48–96 h), ~0 (168 h). Spearman decae más lento en cola.
- PACF OLS de anomalías: concentración en `k=1` (+0.818), `k=2` (-0.093), pequeño `k=3` (+0.028), lóbulo diurno modesto `k≈19–25` (máx. +0.025 cerca de 20 h, negativo en 25 h), despreciable para 28–48 h.
- La persistencia pierde frente al homólogo 24 h en MAE desde 6 h y es peor a 12 h (inversión de fase diurna); a 24 h se realinea.
- El bloque de desarrollo tiene alta continuidad (pocas horas faltantes internas), lo que permite construir ventanas contiguas, pero existen huecos y censura en rachas.

### Decisiones que pueden justificarse actualmente
- No justificar ventanas autorregresivas >168 h para el núcleo de modelado; la evidencia disponible respalda memoria útil desde horas recientes hasta escala diaria y cola sinóptica débil <1 semana.
- Diseñar un **conjunto parsimonioso de rezagos/rasgos** para modelos tabulares: `c_t, c_{t-1}, c_{t-2}, c_{t-3}`, diferencias recientes (`c_t-c_{t-1}`, `c_t-c_{t-3}`), rezagos homólogos (`t-23,t-24,t-25`, y `t-48`), y estadísticos móviles sobre 6/24/72 h calculados causalmente.
- Para modelos secuenciales, contrastar longitudes candidatas acotadas (p. ej. 24, 72, 168 h) en validación temporal, no asumir que la mayor ventana es mejor.
- Incluir homólogo 24 h como insumo/base potencial, dado el patrón diurno y la inversión de fase.

### Cuestiones que todavía requieren contrastación experimental
- Longitud óptima por horizonte y por familia de modelo (tabular vs. secuencial).
- Ganancia real de estadísticos móviles/ventanas resumidas frente a secuencia cruda.
- Forma de manejar bordes con faltantes: exigir ventana completa, permitir máscara, o imputar causalmente.
- Si retardos espaciales de otras estaciones aportan valor más allá de agregados contemporáneos (y bajo qué régimen).

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** explorar ventanas cortas/medianas y retardos diarios.
- **No respaldado:** proponer ventanas muy largas por defecto (>168 h) o incluir muchos rezagos sin control de complejidad.
- **Contradicción a evitar:** usar ventanas que crucen información no disponible al corte (p. ej., estadísticas centradas o futuras) o seleccionar la ventana mirando desempeño en prueba/reserva.

## 4. Estrategias de predicción multihorizonte

### Fundamentos teóricos desarrollados
- C3/C7: el error y el estimando cambian con el horizonte; la evaluación debe ser por horizonte y con referencias admisibles.
- C5: modelos secuenciales pueden producir salidas multi-paso de distintas formas; la complejidad y propagación de error dependen de la estrategia.
- C6: modelos fundacionales pueden ofrecer cero-shot o adaptación, pero su semántica de salida/horizonte/contexto debe verificarse.

### Evidencia aportada por el estado del arte
- El rendimiento se degrada con el horizonte en muchos estudios; la ventaja de modelos complejos puede aparecer solo en ciertos plazos.
- La persistencia es fuerte a muy corto plazo; para horizontes intermedios puede ser engañosa si ignora la fase diaria.
- Comparaciones multihorizonte deben evitar mezclar métricas no equivalentes.

### Evidencia empírica obtenida de FIUNA
- Errores de referencia por horizonte (`red_11`, MAE/RMSE µg/m³): persistencia 1 h 3.16/7.73, 3 h 5.85/13.07, 6 h 7.79/16.40, 12 h 8.63/17.90, 24 h 7.18/16.52. Homólogo 24 h ~7.12–7.18/16.33–16.52.
- **Inversión de jerarquía:** en 6 h y 12 h la persistencia simple es peor que el homólogo 24 h; en 24 h vuelven a coincidir.
- ACF/PACF muestran que la información útil inmediata se diluye rápido pero persiste componente diurna.

### Decisiones que pueden justificarse actualmente
- Mantener evaluación separada para `h=1,3,6,12,24`.
- Exigir baselines por horizonte: persistencia y homólogo 24 h (mínimo).
- Contrastar estrategias multihorizonte simples antes de arquitecturas complejas: modelos directos por horizonte vs. modelo multi-salida; recursivo solo si se justifica y se controla propagación de error.

### Cuestiones que todavía requieren contrastación experimental
- Directo por horizonte vs. multi-salida conjunta vs. recursivo/iterado vs. secuencia-a-secuencia.
- Si conviene compartir parámetros entre horizontes o entrenar modelos especializados.
- Consistencia temporal entre predicciones de distintos horizontes (coherencia de trayectoria) y su valor práctico.
- Costo/beneficio de estrategias para 6–12 h, donde la fase diurna domina el error de persistencia.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** rejilla 1,3,6,12,24 h.
- **No resuelto:** elegir una estrategia multihorizonte única sin evidencia comparativa.
- **Contradicción a evitar:** usar solo persistencia como baseline en 6–12 h (subestima la dificultad real y puede inflar mejoras aparentes) o usar solo homólogo 24 h en 1–3 h.

## 5. Selección de familias de modelos de aprendizaje automático

### Fundamentos teóricos desarrollados
- C4: árboles/ensambles capturan no linealidades e interacciones tabulares, son fuertes en datos estructurados; su extrapolación fuera del rango observado es limitada (predicción constante por hojas/regiones).
- C5: RNN/LSTM/GRU, convoluciones causales, atención y Transformers ofrecen mecanismos para dependencias temporales y contextos largos, pero requieren cuidado con máscaras causales, sobreajuste, costo y datos.
- C6: modelos fundacionales de series temporales aportan preentrenamiento/transferencia, pero introducen incertidumbre sobre dominio, exposición a datos, semántica de salida, licencias y adaptación.
- C3/C7: capacidad predictiva debe juzgarse por riesgo fuera de muestra bajo protocolo válido, no por flexibilidad nominal.

### Evidencia aportada por el estado del arte
- No hay ganador universal: en Sudamérica y estudios externos, árboles/boosting, lineales regularizados, LSTM/GRU o modelos físicos/estadísticos ganan según tarea y horizonte.
- Los modelos fundacionales pueden rendir bien en zero-shot en algunos corpus, pero fallan en casos/decisiones específicas y no garantizan superioridad en una red local.
- Modelos complejos pueden degradar con transferencias de dominio o cuando el protocolo es débil.

### Evidencia empírica obtenida de FIUNA
- Tamaño efectivo moderado: 96.080 orígenes comunes (red) en 13 meses de desarrollo, 11 estaciones heterogéneas; Estación 1 muy corta.
- Señal utilizable pero no enorme: dependencia fuerte a 1–3 h, ciclo diurno marcado, componente espacial simultánea; también ruido, colas pesadas, cambios de nivel y heterogeneidad.
- La relación espacial útil con Cerrito parece condicionada por régimen meteorológico, no por desfase lineal fijo.

### Decisiones que pueden justificarse actualmente
- Adoptar una **estrategia de complejidad creciente**: baselines ingenuos/lineales -> modelos tabulares regulares/ensambles -> modelos secuenciales -> (solo si se justifica) adaptación de fundacionales.
- Priorizar familias con buen comportamiento en datos tabulares y tamaño moderado para la primera línea experimental: regresión lineal/ridge/lasso, ARX/autorregresivo con exógenas, árboles/Random Forest/Gradient Boosting/XGBoost/LightGBM (según implementación auditable).
- Considerar modelos secuenciales (LSTM/GRU/TCN/Transformer pequeño) como contraste focalizado, no como punto de partida obligatorio.
- Tratar modelos fundacionales como **exploración condicionada** a auditoría de procedencia, licencia, variables, horizonte y coste; no como eje central por defecto.

### Cuestiones que todavía requieren contrastación experimental
- Ganancia marginal de no linealidad (árboles/boosting) sobre lineales con buenos rasgos.
- Ganancia marginal de secuenciales sobre tabulares con rezagos/estadísticos diseñados.
- Viabilidad de modelo global multiestación vs. modelos por estación.
- Si un fundacional adaptado aporta algo frente a baselines fuertes y modelos locales bien regularizados.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** incluir ensambles de árboles y modelos lineales de referencia.
- **Prematuro:** seleccionar de antemano una familia “ganadora” (p. ej. LSTM/Transformer/fundacional) o descartar tabulares.
- **Contradicción a evitar:** comparar modelos con distinta información de entrada/protocolo; usar arquitecturas complejas sin baseline lineal/ingenuo fuerte; usar modelos fundacionales sin auditoría de exposición de datos y compatibilidad de tarea.

## 6. Funciones de pérdida y estrategias de entrenamiento

### Fundamentos teóricos desarrollados
- C3: la función de pérdida define el riesgo; riesgo empírico, riesgo poblacional y desempeño observado bajo una regla de ajuste no son equivalentes.
- C4: árboles optimizan reducciones de impureza/pérdida; boosting sigue gradientes/pseudorresiduos; la pérdida elegida cambia la solución.
- C5: entrenamiento secuencial requiere máscaras y separación temporal; RevIN/normalización y manejo de no estacionaridad tienen supuestos.
- C7: la métrica debe alinearse al estimando (nivel, cambio, excedencia, decisión); optimizar una métrica puede dañar otra (p. ej. extremos vs. calibración).

### Evidencia aportada por el estado del arte
- MSE/RMSE penaliza errores grandes; MAE es más robusto; la elección afecta modelos y conclusiones, especialmente con colas pesadas.
- Estudios de preprocesamiento muestran que transformar objetivos/entradas puede mejorar métricas aparentes pero degradar el error frente a observaciones originales.
- Verificación de excedencias/episodios requiere métricas y poblaciones adecuadas; no basta con RMSE global.

### Evidencia empírica obtenida de FIUNA
- Colas pesadas y asimetría: RMSE/MAE entre ~2.07 y 2.44 (red) y mayores en algunas estaciones; P99 de ascenso muy alto (22 µg/m³ a 1 h; 48–52 µg/m³ a 6–12 h; mayores en Cerrito).
- Variación ordinaria pequeña (mediana |Δ1| ~1.19 µg/m³) convive con eventos extremos.
- Cambios de régimen/estacionalidad (hora×semestre) y heterogeneidad por estación.

### Decisiones que pueden justificarse actualmente
- Reportar **MAE y RMSE** conjuntamente en todos los experimentos.
- Usar como pérdida principal inicial una pérdida robusta o estándar según objetivo, pero contrastada: MAE/L1 y/o MSE/L2; considerar Huber o cuantílica como contraste cuando se prioricen colas/robustez.
- Definir umbrales de excedencia relativos por estación (`Q90/Q95`) calculados solo en entrenamiento del pliegue (o desarrollo completo solo al evaluar prueba final, cuando corresponda al protocolo aprobado).
- Entrenar con particiones temporales/expansivas predefinidas; toda normalización/escalado/imputación/selección de rasgos debe ajustarse dentro de entrenamiento.

### Cuestiones que todavía requieren contrastación experimental
- Nivel directo vs. residual/anomalía/transformación logarítmica u otra estabilizadora (con inversión compatible para evaluación en escala original).
- Pérdida por horizonte: una sola pérdida para todos o ajuste por horizonte.
- Ponderación de eventos altos (weighted loss, cuantiles altos) vs. riesgo de degradar desempeño global.
- Estrategia de entrenamiento multiestación: compartir pesos, ponderar por estación/hora válida, o entrenar por estación.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** usar métricas múltiples y partición temporal.
- **Riesgoso/no aprobado:** optimizar solo RMSE (sensible a extremos) o solo MAE (puede suavizar picos) sin contraste; usar transformaciones que cambian el blanco evaluado sin reportar en escala original.
- **Contradicción a evitar:** seleccionar hiperparámetros por prueba; calcular escaladores/umbrales globales con todo el desarrollo+prueba; suavizar la serie objetivo y evaluar contra la serie suavizada como si fuera desempeño real.

## 7. Modelos de referencia

### Fundamentos teóricos desarrollados
- C3: persistencia y estacionalidad son referencias mínimas cuando hay dependencia y ciclos; deben construirse con información admisible al corte.
- C7: una referencia fuerte define el valor incremental; comparar solo contra modelos complejos no prueba utilidad.
- C4/C5: modelos lineales/autorregresivos constituyen comparadores interpretables de baja complejidad.

### Evidencia aportada por el estado del arte
- Varios trabajos muestran que referencias simples (persistencia/estacional/lineal) son difíciles de batir en ciertos horizontes.
- La falta de comparador ingenuo o su mala elección distorsiona la interpretación.

### Evidencia empírica obtenida de FIUNA
- Persistencia muy fuerte en 1 h (MAE 3.16) y razonable en 3 h; se degrada en 6–12 h por desfase diurno.
- Homólogo 24 h tiene MAE casi constante ~7.1–7.2 µg/m³ en todos los horizontes y supera a persistencia en 6–12 h.
- Ciclo hora×semestre y PACF con componente diaria justifican referencia estacional/diurna.

### Decisiones que pueden justificarse actualmente
- Conjunto mínimo obligatorio de referencias por horizonte:
  1. **Persistencia** (`c_{t+h}=c_t`).
  2. **Homólogo 24 h / Seasonal Naive diario** (`c_{t+h}=c_{t+h-24}`, con regla de fallback causal si falta).
  3. **Modelo lineal autorregresivo de referencia** con retardos inmediatos y homólogos 24 h (y términos calendáricos básicos), entrenado por pliegue.
- Reportar siempre la ganancia respecto de la mejor referencia ingenua del horizonte.

### Cuestiones que todavía requieren contrastación experimental
- Incluir climatología hora×semestre por estación como referencia adicional.
- Referencia “persistencia de anomalía” (perfil diurno + anomalía persistente).
- Referencias físicas simples: CAMS/CHIMERE como predictor directo o corrección residual (solo donde disponibilidad y alineación temporal lo permitan).

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** persistencia y modelos simples.
- **Insuficiente:** usar solo persistencia en todos los horizontes.
- **Contradicción a evitar:** declarar mejora “significativa” frente a una referencia débil elegida ex post.

## 8. Diseño de comparaciones experimentales y criterios de evaluación

### Fundamentos teóricos desarrollados
- C3: la evaluación debe respetar la estructura temporal/dependencia; el desempeño útil es fuera de muestra.
- C7: distinguir estimando, origen móvil, horizonte, recepción de etiqueta; pruebas pareadas de diferencias requieren cuidado con dependencia/solapamiento; no usar métricas condicionadas solo a excedencias observadas para comparar modelos de forma justa.
- C4/C5/C6: comparaciones deben controlar capacidad efectiva (hiperparámetros, ventanas, regularización) y no confundir complejidad con evidencia.

### Evidencia aportada por el estado del arte
- Buenos Aires/Aurora/humo muestran la importancia de particiones cronológicas, purga cuando corresponde, y evaluación por horizonte/subpoblación.
- Berlinghieri distingue detección de episodio de decisión operativa dentro del episodio; métricas agregadas pueden ocultar fallos críticos.
- La comparación entre CTM/ML/fundacionales depende del verificador (estaciones, análisis, simulador).

### Evidencia empírica obtenida de FIUNA
- Particiones 2A preliminares (manifesto): tres pliegues de desarrollo expansivo + validación (fold 1: entrena hasta 2019-10-29, valida hasta 2020-01-01 preservando E06/E07; fold 2: entrena hasta 2020-01-01, valida ene-feb 2020; fold 3: entrena hasta 2020-03-01, valida mar-abr 2020), ajuste final en desarrollo completo y prueba principal 2020-05-01 a 2020-10-31; 2021 reservado complementario.
- Estación 1 ausente en entrenamiento de fold 1 y parcialmente en fold 2; exige regla explícita para modelos globales/transferencia.
- Umbrales relativos por estación varían y derivan entre pliegues (deriva estacional): obliga a recalcularlos en entrenamiento.
- Rachas: mayoría cortas (mediana 2–3 h para Q90, τsep=0) pero con colas multihorarias; existen pocos casos censurados por borde/hueco.
- Espacialidad: alta coherencia simultánea metropolitana; señal regional con Cerrito no linealmente desplazada.

### Decisiones que pueden justificarse actualmente
- Usar **comparación cronológica** como eje principal. Las particiones 2A pueden usarse como diseño de trabajo preliminar, pero su adopción definitiva debe declararse antes de entrenar modelos finales.
- Evaluación mínima obligatoria: por horizonte, por estación y agregada; MAE y RMSE; comparación contra persistencia y homólogo 24 h.
- Evaluación complementaria de régimen/episodio: errores condicionados en horas de excedencia (Q90/Q95 definidos en entrenamiento), en transiciones de ascenso/descenso, y por estación/tipología; distinguir rachas verificadas/censuradas.
- Toda búsqueda de hiperparámetros/selección de variables/modelos debe ocurrir en pliegues de desarrollo; `prueba_principal` y 2021 permanecen fuera del ajuste.
- Documentar por experimento: datos/ventana, horizonte, origen/corte, variables y su disponibilidad, tratamiento de faltantes, pérdida, semillas/configuración, y población evaluada.

### Cuestiones que todavía requieren contrastación experimental
- Adopción final de 2A vs. alternativa de partición (no asumir 2A cerrada).
- Pruebas de diferencia pareada entre modelos (Diebold-Mariano/bloques/bootstrap) y sus supuestos ante dependencia/solapamiento.
- Métricas para excedencias: Brier/precision-recall/CSI/F1 deben usarse solo con reglas de decisión y poblaciones bien definidas; no evaluar solo sobre excedencias observadas.
- Cómo incorporar evaluación espacial/transferencia (dejar una estación fuera, o evaluación por grupos) sin confundirla con desempeño intraestación.
- Criterio de selección final: mejor promedio global, mejor robustez por estación, mejor desempeño en transiciones, o compromiso multicriterio.

### Pertinencia y contradicciones de propuestas previas
- **Pertinente:** particiones temporales, preservación de episodios en validación, reserva de prueba.
- **No aprobado definitivamente:** esquema 2A como único válido; cualquier umbral/corte ajustado tras ver resultados.
- **Contradicción a evitar:** validación aleatoria mezclada; fuga por escalado/umbrales globales; elegir modelo por prueba principal; reportar solo métricas agregadas que oculten fallos en 6–12 h o en episodios; mezclar evaluación ex ante con insumos retrospectivos.

## Síntesis operativa para la discusión

1. **Base ya defendible:** problema estación–hora de `PM₂.₅` horario, rejilla 1/3/6/12/24 h, partición cronológica, referencias ingenuas duales (persistencia + homólogo 24 h), reporte MAE/RMSE por horizonte y estación.
2. **Evidencia FIUNA más decisiva:** memoria corta dominante (1–3 h) + componente diurna/estacional + coherencia espacial simultánea metropolitana + colas pesadas; persistencia falla en 6–12 h por fase.
3. **Principio de diseño:** complejidad creciente y comparaciones controladas por información disponible al corte.
4. **Mayor riesgo metodológico:** fuga temporal/disponibilidad (features, escalado, umbrales, hiperparámetros, insumos físicos retrospectivos).
5. **Puntos a decidir con el investigador antes de experimentar:** adopción final de particiones; forma de la variable objetivo (nivel/incremento/anomalía); conjunto mínimo de covariables ex ante; política para Estación 1/Cerrito; criterio de selección multicriterio (global vs. robustez vs. episodios).

*Este informe sintetiza fundamentos y restricciones para diseñar los experimentos; no constituye aprobación de una configuración experimental ni reemplaza los protocolos de §4.6–§4.8 pendientes de redacción.*
