# EA4 — Registro de correcciones de interpretación

**Fecha:** 6 de diciembre de 2026.
**Alcance:** correcciones aplicadas a `INVESTIGACION_EA4.md` y `REGISTRO_FUENTES_EA4.tsv`. No se amplió la búsqueda, no se descargaron documentos nuevos y no se modificó el manuscrito ni se hicieron commits.

## 1. Criterio general

La versión anterior trataba como «fuga» cualquier uso de información temporal y mezclaba tres categorías distintas:

1. **Error de procedimiento demostrado:** el artículo declara una práctica incompatible con la información disponible al corte o con la separación validación/test (C2/C3).
2. **Riesgo metodológico no verificable:** la práctica podría ser admisible o no según un detalle que la fuente no publica (C2/C3).
3. **Deficiencia documental:** falta la definición, el corte, la ventana o el tratamiento necesario para reconstruir el protocolo (C2/C3).

También se separó el **optimismo por definición del target de evaluación** (evaluar contra una serie suavizada, corregida o preprocesada) de la **fuga de información** (usar datos no disponibles en el origen). Ambos afectan la comparabilidad, pero no son lo mismo.

## 2. Correcciones sustantivas

| # | Afirmación anterior | Corrección | Base |
|---|---|---|---|
| C-01 | El `Year` es fuga porque «aprende tendencias que no existen en operación». | El año es conocido en el origen y no es fuga por sí mismo. Con solo dos años puede actuar como indicador de régimen o tendencia; su transportabilidad fuera de 2019–2020 es un riesgo C1/C3, no una violación temporal automática. | C1 (estacionariedad/régimen), C3 (generalización) |
| C-02 | AQI2.5 como feature y target es «autopredicción parcial». | Los retardos del objetivo hasta \(t\) son autorregresión legítima. Solo el target contemporáneo o futuro, o una ventana que incluya \(t+h\), constituyen fuga. La composición exacta de la ventana no se documenta: deficiencia documental, no fuga demostrada. | C2 (información al corte), C4 (representación por ventanas) |
| C-03 | Carlés 2023 tiene «fuga múltiple». | Se distingue: F1 escalado con todo el dataset y F2 selección de features con todo el periodo son errores de procedimiento demostrados (C2); F5 uso del test para seleccionar es error de protocolo demostrado (C3); F6 CV mejor que test es una observación no concluyente; F7 ausencia de referencia y F8 MAPE con ceros son deficiencias. El año (F3) y los retardos del target (F4) no son fuga. | C1–C4 |
| C-04 | La CV «prueba» selección sobre test. | La CV de 5 pliegues se ejecuta sobre «the best XGBoost models», después de seleccionar con el test. No es validación independiente, pero que sea ligeramente mejor que el test no prueba por sí solo fuga ni selección sobre test; puede reflejar cambio de periodo. | C3 |
| C-05 | Carlés 2024 reporta métricas «internamente inconsistentes». | G1 es una inconsistencia de reporte: el resumen dice 91 %/86 % de «accuracy» y la conclusión/Table 2 reportan R² 0,94/0,83. No se define «accuracy»; no es legítimo equipararla a R² ni convertir 0,94 en 94 % de aciertos. | C3 (reporte), C2 (definición de pérdida) |
| C-06 | La corrección de humedad y la recalibración mensual son fuga. | Son riesgos C2, no errores demostrados. Si el AQI objetivo se calcula sobre PM2,5 corregida, la corrección define un target distinto y rompe comparabilidad; si solo corrige la entrada, es una transformación de features. La calibración mensual de sensores es admisible si usa solo datos anteriores al origen y es fuga temporal si incorpora el mes completo o datos posteriores. El póster no documenta el reloj ni el target exacto. | C2, C7 (cruce físico, no desarrollado aquí) |
| C-07 | Los features estadísticos `*_6h_*` y `*_24h_*` usan futuro. | No se puede decidir con el texto: una ventana *trailing* es admisible y una centrada usa futuro. Es riesgo + deficiencia documental. | C2 |
| C-08 | Carlés 2024 permite concluir progreso o retroceso frente a 2023. | La comparación está confundida: cambian algoritmo, target, features, frecuencia, split y unidad de análisis. No permite atribuir el cambio a una mejora metodológica. | C3 |
| C-09 | El R² negativo es un problema de reporte. | Es un resultado válido: indica desempeño peor que la media de referencia. No es un error de métrica ni de reporte. | C3 |
| C-10 | El horizonte de 10 min de Mamani es un «nowcast» y por eso no debe compararse. | Es un *nowcast* (corto plazo inmediato); la comparación con 6–24 h no es directa, pero eso limita la comparabilidad, no invalida el estudio. | C3, C5 |
| C-11 | Evaluar contra la serie preprocesada es fuga. | Milli (2026) muestra que es optimismo por definición del target: la tarea cambia y el MAE baja 4–55 % sin fuga de test. En Carlés 2024, si el AQI se calcula sobre PM2,5 corregida por humedad, el target evaluado es un producto corregido; debe declararse (C2), no llamarse fuga sin evidencia. | C2, C3 |
| C-12 | «La literatura regional no tiene un estándar de reporte». | En el corpus recuperado no se observa un estándar único; la afirmación no se extiende a toda la literatura regional. | C3 |
| C-13 | «No existe un estudio paraguayo...». | En la evidencia recuperada no se identificó un estudio paraguayo de pronóstico de PM2,5 con protocolo causal completo, referencias y test intocado. La ausencia es una limitación de la búsqueda, no una prueba de inexistencia. | C3 |
| C-14 | «Solo Aira, Peralta, Wang y Bharadwaj publican código/datos». | Entre los recuperados también Berlinghieri (2026) declara código y datos públicos; Montalvo (2022) y Mamani (2026) publican datos parciales. La lista se limita al corpus. | C3 |
| C-15 | «Un benchmark europeo/estadounidense sobreestima el desempeño». | Bharadwaj et al. advierten que un benchmark limitado a esas redes parecería funcionar bien y quedaría sin validar donde la contaminación es peor. Es una advertencia de cobertura, no una ley general. | C3, C6 |
| C-16 | El satélite «no aporta mejora» en Aira. | No aporta mejora medible en la ingestión evaluada (columna troposférica cruda con retardo); los autores acotan el resultado a ese diseño. | C2, C6 |
| C-17 | Recalde et al. (2026) no tiene PDF y solo se registra por metadata. | **Corregido:** el ejemplar existe en `medicion_atmosferica/Recalde2026.pdf` (16 pp.; SHA-256 `37eaca842f37d6d3d0e48fbbeaf4366df2ec89ffc48d6868223fbc8778b43678`) y fue estudiado en EA1–EA2. Se reutiliza para disponibilidad y limitaciones de datos, no para métricas de modelo. | EA1–EA2; verificación directa |
| C-18 | Carlés 2023 reporta R². | El artículo reporta MAE, MAPE y RMSE; no reporta R². Se corrigió la ficha. | Verificación del PDF |
| C-19 | Mamani usa split 70/30. | Usa 70 % train, 15 % validación y 15 % test, además de `TimeSeriesSplit` k=5. | Verificación del PDF |
| C-20 | Hoyos: el RMSE «duplica» el MAE; MAE filtrado 1,3–4,3 (LSTM) y 1,6–6,4 (MLP); Spearman 0,97–0,99. | El RMSE supera ampliamente al MAE; el MAE filtrado es 1,3–4,6 (LSTM) y 1,6–6,6 (MLP); el Spearman es 0,96–0,99. | Verificación de Tablas 3–4 |
| C-21 | Peralta usa «media del último valor» y «falta persistencia real». | La referencia es la media de las últimas observaciones (último valor a 1 h; 24 valores a 24 h), no persistencia pura ni climatología. Se corrigió la etiqueta y la lección. | Verificación del PDF |
| C-22 | Peña-Ancavil: «ningún modelo reproduce los picos». | El artículo dice que los máximos locales abruptos no son reproducidos por completo por ningún modelo. Se ajustó la formulación. | Verificación del PDF |
| C-23 | Berlinghieri: «todos aportan información sobre la timing». | Varios aportan información parcial sobre el momento; no todos, y ninguno es uniformemente mejor. | Verificación del PDF |
| C-24 | Bharadwaj: los TSFM «superan» a los baselines sin matiz. | En el agregado del benchmark los TSFM superan a los baselines clásicos; en CPCB, DLinear y PatchTST no superan a Seasonal Naive. La ventaja depende de la red y del contaminante. | Verificación del PDF |
| C-25 | Wang 2020 se compara contra 4 baselines; Chabalala 2026 pronostica a 1–6 días; la tabla de métricas de estación de Carlés 2023 es la VI. | Wang compara contra 5 (MLP, LSTM, GRU, GC-LSTM, nodesFC-GRU); Chabalala pronostica hasta 7 días; la tabla con el MAPE de la estación 9 es la V. Se corrigieron fichas, tabla comparativa y registro. | Verificación de los PDF |

## 3. Lectura C1–C7

- **C1 (procesos estocásticos, estacionariedad, régimen):** el año y los retardos del target son historia admisible; lo que se discute es su transportabilidad y el cambio de régimen. La diferencia validación/test no identifica por sí sola sobreajuste.
- **C2 (origen, información al corte, pérdida, calibración):** F1 y F2 son violaciones de admisibilidad al corte; G2–G4 son riesgos de definición/reloj de calibración; la evaluación contra un target corregido es un cambio de tarea, no fuga automática.
- **C3 (generalización, referencias, validación):** F5 es un error de protocolo; F7 es ausencia de referencia; F6 no es validación independiente; la comparación 2023/2024 no aísla cambios. Las generalizaciones se limitan al corpus.
- **C4 (ventanas y ensambles):** el uso del target como entrada es autorregresión si los retardos son ≤ \(t\); la composición de la ventana debe documentarse. Los árboles/boosting dominan en el caso de Mamani, no en toda la literatura.
- **C5 (secuencial/atención):** los modelos profundos suelen ganar por márgenes pequeños y sensibles al horizonte; el nowcast de 10 min no es comparable con 6–24 h.
- **C6 (transferencia/fundacionales):** los TSFM son competitivos en el agregado, pero la transferencia geográfica no está demostrada; Mamani (R² 0,90 → 0,55) y Bharadwaj (CPCB) son la evidencia principal.
- **C7 (integración física):** solo se identifican cruces (viento en Wang 2020; EnKF en López-Restrepo 2020; corrección de humedad en Carlés 2024). Su desarrollo queda para EA5.

## 4. Fuentes y trazabilidad

- `INVESTIGACION_EA4.md`: informe corregido.
- `REGISTRO_FUENTES_EA4.tsv`: registro actualizado; EA4-03 corregido con ruta, páginas, SHA-256 y localizadores.
- `README.md`: estado actualizado.
- PDFs: 12 ejemplares nuevos en `biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/`; Recalde en `biblioteca_tesis/medicion_atmosferica/Recalde2026.pdf`.

No se modificó el manuscrito ni se realizaron commits.
