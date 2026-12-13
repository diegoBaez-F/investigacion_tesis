# Consolidación científica y editorial de U07

El investigador concluyó la discusión y autorizó la incorporación de los pasajes de Aurora en §3.4 tras la validación independiente. U07 cierra las siete unidades de correcciones bibliográficas de la segunda revisión personal, con aceptación provisional hasta la próxima revisión manual. La consolidación parte de la memoria `d381154df769c16aafda07d53fcd97fd8b4b0fde` y de investigación `c65085aaaea34c8e700f0e0bfea9e6afee84f70b`. Ambos agentes examinaron los pasajes de la memoria en `c90c218d7f17dc89539c325a1148fac9372c3b53`.

## Preservación y relación de registros

Se incorporaron los cuatro originales de OpenCode desde `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U07/`, con verificación de huellas en origen, destino e índice Git. La matriz tiene 15 registros y 12 columnas, con una fila de cabecera e identificadores únicos. Los seis documentos de Codex conservan sus bytes.

| Original de OpenCode | SHA-256 |
| --- | --- |
| [AFIRMACIONES_AUDITADAS.tsv](OPENCODE/U07/AFIRMACIONES_AUDITADAS.tsv) | `d41e927e0f14390ff09a7a8aba659e08f2bdf14a02ca1c89c45065123ba01d94` |
| [DISCREPANCIAS_Y_PENDIENTES.md](OPENCODE/U07/DISCREPANCIAS_Y_PENDIENTES.md) | `e90a0e7314ff6e3467be933240538ad62d1952174fd9babd323228e4bc1e0ae2` |
| [FASE1_INVESTIGACION_ORIGINAL.md](OPENCODE/U07/FASE1_INVESTIGACION_ORIGINAL.md) | `d282dea3ead2112c528635beaf5a280d7ea34610de3d43eea285ea497f8fc4fe` |
| [INFORME_INVESTIGACION.md](OPENCODE/U07/INFORME_INVESTIGACION.md) | `e262495e0dbf5b159bc5e331eecfdbeaaf7c1621a28d7e7570e4dba7f86289b3` |

Los identificadores conservan el prefijo `U07-` de cada matriz. Las unidades de ambos agentes difieren en granularidad. Algunas relaciones son contextuales y se indican como tales. [Matriz de Codex](CODEX/U07/AFIRMACIONES_AUDITADAS.tsv) · [Matriz de OpenCode](OPENCODE/U07/AFIRMACIONES_AUDITADAS.tsv)

| Codex | OpenCode | Correspondencia |
| --- | --- | --- |
| B01 | 01 | Configuración atmosférica, ajuste y localizadores de la versión publicada. |
| B02 | 02–04 | Porcentajes, excepciones a 12 horas y en altura, y ventana de evaluación. |
| B03 | 05, 12 | Cronometrajes por versión y eco en Tabla 3.2. |
| B04 | 14 | Metadatos de la entrada de Nature. |
| L01 | 06–07, 15 | Configuración, diseño de evaluación e identificación de la publicación de Li. |
| L02, L03 | 06, 12 | Duración de inferencia, hardware y conversión a GPU-h. |
| L04 | 07–08 | Verificadores y métricas frente a estaciones en China. |
| L05 | 09–10 | Sesgo regional, variabilidad y extremos. |
| A01, A02 | 11 (contextual) | FastCTM y d’Hondt permanecen fuera de edición. La fila mixta de Tabla 3.2 agrupa las contribuciones y los verificadores. |
| T01 | 11–12 | Pertinencia de la tabla y mezcla de cronometrajes y verificadores. |
| S01 | 13 | Escala espacial, sesgo y picos en §3.5. |
| S02 | 13 (contextual) | El eco de Berlinghieri acompaña el mismo pasaje de la síntesis. La auditoría de OpenCode de ese pasaje se limita a Li. |

La [fe de erratas de OpenCode](OPENCODE/U07/INFORME_INVESTIGACION.md#5-fe-de-erratas-de-la-fase-1) se preserva junto con Fase 1. La segunda mención de 150 000 pasos figura en *Methods*, PDF 9 sin paginación impresa. El ajuste autorregresivo figura en *Methods*, PDF 10 sin paginación impresa. La mención de «4–8 weeks» corresponde a la p. 1186 / PDF 7 y al tiempo de desarrollo del experimento. Las pp. impresas 1180–1187 corresponden al PDF 1–8.

## Bodnar et al.

Se adopta la exposición aprobada para Nature [123] con remisión a pp. 1181–1182, Fig. 2 y suplemento I.1 (pp. 39–40 / PDF 40–41). Nature y Crossref coinciden en Anna Allen, volumen 641, número 8065 y pp. 1180–1187. Se conserva la clave `bodnar2025eaaurora` y se retira la nota que vinculaba la paginación al preprint. El ejemplar arXiv:2405.13063v3 sigue identificado en el expediente. [Publicación de Nature](https://doi.org/10.1038/s41586-025-09005-y) · [Metadatos de Crossref](https://api.crossref.org/works/10.1038/s41586-025-09005-y)

**Porcentajes y denominadores.** El texto principal comunica 95 % de objetivos dentro de un margen del 20 % de RMSE y 74 % igualando o superando el pronóstico CAMS. El suplemento I.1 y la Fig. I18 indican 96 % y 76 %, respectivamente. A tres días, el artículo comunica 89 % de variables en el contraste correspondiente. La Fig. 2b muestra los campos de composición por nivel y plazo. La Fig. I18 muestra asimismo meteorología. Esa diferencia entre paneles es comprobable visualmente. La interpretación de Codex que asignaba la diferencia 74/76 % a poblaciones distintas queda como hipótesis, pues las fuentes no definen de forma suficiente el cómputo del denominador ni explican la diferencia. La reconstrucción propia de OpenCode cuenta 142 campos (12 bidimensionales y 10 variables en 13 niveles). De ellos, 73 son de composición (65 campos de gases en niveles y 8 bidimensionales) y 69 meteorológicos (65 en niveles y 4 bidimensionales). El recuento distingue variables, niveles y plazos. No recupera por sí solo las poblaciones exactas de cada porcentaje. En la memoria, el 74 % y el 89 % se atribuyen al texto principal. La verificación corresponde al RMSE ponderado por latitud frente al análisis CAMS, con el pronóstico CAMS como comparador. Se explicitan las excepciones de ozono en altura y a 12 horas en la capa baja.

**Configuración y ajuste.** La variante global de 0,4° con paso de 12 h incluye meteorología de superficie y en 13 niveles (50 a 1000 hPa), perfiles y columnas totales de CO, NO, NO₂, SO₂ y O₃, y PM₁, PM₂,₅ y PM₁₀ superficiales (suplemento B.7 y tablas C2–C5). Los mapas adicionales de emisiones antropogénicas son medias mensuales de 2019 de NH₃, CO, NO + NO₂ y SO₂, incorporadas como campos fijos, junto a variables de calendario. CAMS emplea emisiones variables durante la simulación. La documentación del modelo resume la procedencia de los pesos, y las particularidades de la adaptación se conservan con los localizadores del suplemento.

El régimen general de 6 h se preentrenó durante 150 000 iteraciones en 32 A100. El inicializador de 12 h para calidad del aire siguió el mismo esquema durante 80 500 iteraciones. El ajuste de corto plazo (49 500 iteraciones en total, con objetivo MAE ponderado) usó EAC4 de enero de 2003 a diciembre de 2021 remallado a 0,4° y luego análisis CAMS de octubre de 2017 a mayo de 2022. El ajuste de despliegue autorregresivo usó LoRA durante 6500 iteraciones en 16 GPU. Li describe sintéticamente 2015–2022 para los datos de ajuste. El detalle de las etapas se toma de Bodnar. Para su prueba, el texto principal de Bodnar dice mayo–noviembre de 2022 y el suplemento, Tabla C5 y Fig. I18, junio–noviembre (366 estados en C5). El suplemento también llama «cinco meses» a ese intervalo, que comprende seis meses inclusivos. Li prueba retrospectivamente en 2025 con el *checkpoint* público de calidad del aire, cuya revisión exacta queda indeterminada. [Suplemento de Nature](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-09005-y/MediaObjects/41586_2025_9005_MOESM1_ESM.pdf)

**Cronometraje.** El arXiv v3 (PDF 5) registra ≈1,1 s por hora de plazo y ≈50 000 veces. Nature (p. 1182 / PDF 3) registra ≈0,6 s por hora de plazo y ≈100 000 veces. Ambos indican una GPU A100. El cambio y las condiciones finas de cronometraje quedan sin explicación publicada. El cociente deriva indirectamente de una referencia al coste del IFS. Multiplicar segundos de ejecución por hora de plazo por un factor adimensional conserva la unidad de segundos por hora de plazo. Las cantidades 55 000 y 60 000 de la reconstrucción de Fase 1 tienen esa unidad bajo el supuesto de un factor comparable. Su interpretación allí como segundos de una corrida completa es dimensionalmente incorrecta y no permite establecer el coste de CAMS. El tiempo transcurrido de una corrida, el consumo agregado de recursos (GPU-h o CPU-h) y el entrenamiento describen magnitudes o etapas distintas. La prosa omite el cronometraje y el cociente de Bodnar.

## Li et al.

Se adopta la exposición aprobada con localizadores a §§2.1–2.2 y 4 (pp. 2–3 y 9 / PDF 3–4 y 10), §3.2 y Fig. 3 (pp. 4 y 7 / PDF 5 y 8), y §§3.1 y 4 para resultados regionales y episodios. Se conserva la entrada `li2026eaaurora`. Las salidas se archivaron cada 12 h sobre malla global de 0,4° hasta +120 h desde el análisis CAMS, con 73 inicializaciones en la evaluación por plazo. Los ≈120 s son inferencia de una corrida global de cinco días en una NVIDIA A6000. La equivalencia aritmética con una GPU es 120/3600 ≈0,0333 GPU-h y los autores redondean a 0,03 GPU-h. Las diez salidas permiten expresar un promedio de 12 s por intervalo por simple división, sin medición separada de los pasos. Los cronometrajes de Harder que Li cita quedan en el registro interno. [Artículo de Li](https://doi.org/10.1088/1748-9326/ae90c2)

Frente a **análisis CAMS**, el pronóstico CAMS obtuvo menor NRMSE a todos los plazos. Aurora mostró menor magnitud de sesgo hasta unas 72 h y menor pendiente ajustada del NRMSE (2,4 × 10⁻³ frente a 3,3 × 10⁻³), sin invertir el orden de NRMSE. El otro contraste usa **3540 estaciones** de OpenAQ y CNEMC. En China, la serie de medias del panel 3a y las distribuciones por estación del panel 3b tienen agregaciones diferentes. La denominación «mediana de los sesgos medios por estación» se comprueba en las líneas centrales de las cajas, sobre los sesgos por estación descritos en la leyenda. Los NRMSE individuales de estación se calculan con la media de su referencia, mientras los de la serie agregada se refieren a esa serie.

| Producto sobre China (CNEMC) | Fig. 3a · NRMSE de la serie media | Fig. 3a · Correlación | Fig. 3b · Mediana de sesgos medios (µg/m³) | Fig. 3b · Mediana de NRMSE por estación |
| --- | ---: | ---: | ---: | ---: |
| Análisis CAMS | 0,24 | 0,90 | +4,2 | 0,73 |
| Pronóstico CAMS | 0,26 | 0,87 | +5,0 | 0,79 |
| Aurora | 0,25 | 0,86 | +3,7 | 0,74 |
| GEOS-CF | 0,35 | 0,80 | +11,1 | 0,97 |

Los valores de 3a y de 3b se leen de las etiquetas publicadas de cada panel. El menor sesgo de Aurora frente al análisis CAMS coexiste con un NRMSE algo mayor en la serie media y en la mediana por estación. El PE es el sesgo medio relativo frente a observaciones en la evaluación de la Fig. 2 (+54,4 % en Asia Oriental en julio–septiembre, −29,8 % en Europa en enero–marzo). La variabilidad espacial de la Fig. 1b se refiere a campos globales de medias diarias. Los cocientes de desviación estándar Aurora/análisis CAMS de T1 son regionales y estacionales.

| Región (T1) | Ene.–mar. | Abr.–jun. | Jul.–sep. | Oct.–dic. |
| --- | ---: | ---: | ---: | ---: |
| Norteamérica | 0,81 | 0,56 | 0,70 | 0,90 |
| Europa | 0,94 | 0,73 | 0,82 | 0,68 |
| Asia Oriental | 0,96 | 0,95 | 1,03 | 0,99 |
| India | 0,98 | 0,73 | 1,12 | 1,07 |

La Fig. 4 y la discusión señalan una mayor proximidad de Aurora a las medias y máximos observados durante la mayor parte del episodio de bruma de 13–21 de diciembre de 2025 en el norte y este de China. Son máximos regionales evaluados cada 12 h. Las Figs. S4–S5 examinan octubre de 2023 a abril de 2024 y documentan subestimación en tres episodios, con fechas 27 de diciembre–2 de enero, 13–19 de enero y 6–12 de febrero. Las Figs. S1–S3 son diagnósticos de meteorología, sesgo y sus asociaciones. Las magnitudes leídas visualmente sin etiqueta explícita, como los picos cercanos a 380 µg/m³ del análisis CAMS en la Fig. 4a, tienen carácter aproximado. OpenCode documentó la inspección de las imágenes EMF+ al convertir a PDF una copia del anexo. Esta comprobación complementa el cotejo de Codex de la Tabla T1 y de los pies. El caso de polvo en Irak en Bodnar (Fig. I21) verifica campos de PM₁₀ contra análisis CAMS. La caracterización de precisión similar es de los autores y OpenCode registró los RMSE impresos superiores de Aurora en los tres mapas mostrados. Los alcances detallados permanecen en el expediente. [Anexo de Li](https://doi.org/10.1088/1748-9326/ae90c2/data1) · [Fase 1 de OpenCode](OPENCODE/U07/FASE1_INVESTIGACION_ORIGINAL.md)

## Ecos para la revisión estructural

- **Tabla 3.2.** Los ≈1,1 s por hora de plazo de Bodnar remiten al preprint. Los ≈120 s de Li corresponden a la corrida global completa. Asociar cada resultado a su verificador, sea simulador padre, análisis CAMS o estaciones, según la decisión futura sobre la tabla.
- **§3.5.** Precisar que el sesgo anual de China es frente a CNEMC, que la menor variabilidad espacial en la Fig. 1b corresponde a un contraste global y que T1 distingue regiones y estaciones del año. Los resultados sobre episodios comparan agregados y máximos regionales con la cadencia ensayada.
- **Cadencia.** Distinguir el paso nativo de 12 h de esta configuración de Aurora de la reconstrucción de mayor frecuencia en Berlinghieri. Esa reconstrucción forma parte de su evaluación de decisiones durante episodios de humo. Los demás antecedentes, las tablas 3.1 y 3.2 y §3.5 permanecen en su versión de partida.
