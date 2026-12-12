# Consolidación científica y editorial de U06

El investigador concluyó el estudio personal y autorizó la incorporación de los pasajes de §3.4 tras la validación independiente de OpenCode. El cierre tiene aceptación provisional hasta la próxima revisión manual. Los dos agentes examinaron el texto de la memoria en `b339f0c5eb2519bf79e795325b604ecad1ca56d6`. La incorporación parte de la memoria `8ed0d6e5c8e6e566ace0ac0ed3cee0f96c620773` y del expediente Codex publicado en `106fec9bf392bb13e16b7c25508c81fc6e5866ac`.

## Originales y relación de las auditorías

Se incorporaron los cuatro originales de OpenCode desde `/home/dbaez/investigacion_tesis/ESTADO_DEL_ARTE/REDACCION/SECCION_04/OPENCODE/U06/`. Se verificaron las mismas huellas SHA-256 en el origen, en la copia y en los archivos preparados para Git. Los seis archivos de Codex conservan su contenido y la rama `infraestructura-colab` conserva su HEAD.

| Original de OpenCode | SHA-256 antes y después |
| --- | --- |
| [AFIRMACIONES_AUDITADAS.tsv](OPENCODE/U06/AFIRMACIONES_AUDITADAS.tsv) | `a6a2b318bc15af9307e5dbf309f88e59c4d3bc716c80b2a5c3924a30f38737f5` |
| [DISCREPANCIAS_Y_PENDIENTES.md](OPENCODE/U06/DISCREPANCIAS_Y_PENDIENTES.md) | `e81ef8f4fc88a5cade780dd64f253dd351b9b8191b3c7c77c4411faad782faec` |
| [FASE1_INVESTIGACION_ORIGINAL.md](OPENCODE/U06/FASE1_INVESTIGACION_ORIGINAL.md) | `2da536aee6faf1f963a553d48ebe24dd3d23bab1a39a089da9cff1aac7d931c0` |
| [INFORME_INVESTIGACION.md](OPENCODE/U06/INFORME_INVESTIGACION.md) | `19a4a6eebbbbfccf665b1c0a32d50e8269d99427684a9ea29e43c5661fd341b5` |

La [matriz de Codex](CODEX/U06/AFIRMACIONES_AUDITADAS.tsv) separa 24 afirmaciones y decisiones. OpenCode agrupa 12 registros sobre §3.4 y dedica otros tres a ecos en la Tabla 3.2 y §3.5. La correspondencia se establece por contenido. Los identificadores de las dos últimas columnas conservan el prefijo `U06-` de cada matriz.

| Observación histórica | Decisión incorporada | Codex | OpenCode |
| --- | --- | --- | --- |
| 178-01 | Se conserva «Integración física y estadística» y su etiqueta. | M01 | 01 |
| 178-02 | Se mantienen las cinco vías y se explica que pueden coexistir. OpenCode consideró satisfactoria la introducción vigente. Se adopta la simplificación de Codex por ajustarse al criterio editorial del investigador. | M02 | 01 |
| 178-03 | Se retira la lista de preguntas metodológicas del arranque para evitar reiteraciones. OpenCode consideró satisfactoria la versión concisa que ya contenía esa lista. | M03 | 01 |
| 179-01 | Se conserva el viento histórico y se precisan los grafos, los contrastes, el ensayo de viento y el alcance físico. | H01–H06 | 02–04 |
| 179-02 | Se conservan las tres estaciones, cifras y alcance retrospectivo. Se corrigen el localizador de la ablación y la concordancia del verbo con el autor único. | A01–A03 | 05 |
| 179-03 | Se distinguen las mallas de entrada y de simulación, las métricas superficiales por estación y los máximos simulados. | I01–I04 | 06–07 |
| RP2-180-01 | Se conserva CHIMERE en el texto, con la composición histórica del ensamble, IFS y el diseño de ajuste y prueba. | B01–B04 | 08–09 |
| RP2-180-02 | Se precisan la sensibilidad de Lm, los dos máximos diarios y los resultados de excedencias. | B05–B08 | 10–12 |
| Ecos para revisión estructural | Se registran dentro del alcance de sus pasajes de origen. La edición queda reservada. | H03, H05, I03, B08 | 13–15 |

## AirPhyNet

**Formulación e interpretación.** La difusión usa pesos inversos de distancia y la advección usa relaciones dirigidas construidas a partir de la velocidad y dirección del viento de las 72 h previas. La ecuación diferencial neuronal combina ambas guías físicas en el estado latente. Las ecuaciones (2)–(8) muestran el alcance de dicha representación y §5 (p. 10) y A.7 (p. 16) documentan la omisión de reacciones químicas. La derivación de §3.3 (p. 5) usa \(k=0{,}1\) y §3.4 (p. 6) incluye \(k\) entre los parámetros entrenables. A.2 (p. 13) llama por errata a \(W_p\) matriz de distancia en su última descripción. La ecuación y la tabla de notación la vinculan con el campo de flujo, mientras \(W_d\) corresponde a distancia.

**Tabla 2, p. 8.** De cada par se calcula \(100(1-E_{\mathrm{AirPhyNet}}/E_{\mathrm{comparador}})\) con los errores impresos. La selección estricta del menor error externo coincide con el subrayado en 11 de las 12 celdas. Los promedios siguientes son medias aritméticas de las seis columnas de cada métrica.

| Criterio o fuente | MAE (%) | RMSE (%) |
| --- | ---: | ---: |
| Media de la fila de porcentajes impresos | 8,3483 | 8,1267 |
| Recálculo con los comparadores subrayados | 8,3574 | 8,1361 |
| Recálculo con los menores errores externos | 8,3574 | 7,6227 |
| Resumen de los autores | 8,3 | 8,1 |

OpenCode reproduce **8,13 %** al promediar la fila impresa, coherente con los subrayados. El **7,62 %** de Codex surge al elegir el menor RMSE externo en cada columna. El recálculo desde los errores impresos con los subrayados da 8,1361 %, que se redondea a 8,14 % al segundo decimal. La diferencia principal entre los dos criterios está en el RMSE de Pekín a 72 h. La última columna de la tabla siguiente propaga el redondeo de ±0,005 de ambos errores impresos. La cifra impresa de mejora también tiene una resolución de 0,01 puntos porcentuales.

| Celda | AirPhyNet | Comparador subrayado | Menor externo | Mejora impresa (%) | Recálculo e intervalo compatible (%) |
| --- | ---: | --- | --- | ---: | --- |
| Pekín, 72 h, MAE | 40,45 | AirFormer, 44,50 | AirFormer, 44,50 | 9,09 | 9,1011 [9,0797–9,1226] |
| Pekín, 72 h, RMSE | 50,37 | AirFormer, 56,39 | LatentODE, 54,51 | 10,68 | Con AirFormer, 10,6757 [10,6589–10,6924]. Con LatentODE, 7,5949 [7,5773–7,6126]. |
| Shenzhen, 48 h, MAE | 7,75 | GTS, 8,70 | GTS, 8,70 | 10,92 | 10,9195 [10,8108–11,0281] |
| Shenzhen, 48 h, RMSE | 10,76 | GTS, 11,87 | GTS, 11,87 | 9,34 | 9,3513 [9,2710–9,4316] |

El 10,68 % de Pekín es compatible con AirFormer. La separación respecto del cálculo con LatentODE excede el efecto del redondeo. La diferencia de Shenzhen entre 9,34 % y 9,3513 % sí es compatible con el redondeo de los errores. La memoria atribuye expresamente a los autores los resúmenes 3,7/6,1 % y 8,3/8,1 %. La partición temporal 3:1:6 reduce el conjunto de ajuste de 70 % a 30 % y amplía la prueba de 20 % a 60 %. El contraste combina los efectos de ambos cambios. El comparador uniforme AirFormer se identifica en la Tabla 4, con 6,2/4,6 % para errores continuos de concentración en casos de cambios bruscos. A.5 compara los modelos con y sin viento auxiliar, con un deterioro al incorporarlo excepto en PM2.5-GNN. La publicación deja indeterminado el mecanismo exacto de incorporación en cada arquitectura.

## Aira y el Valle de Aburrá

**Aira.** La ablación de la p. 12 y la Fig. 3, p. 27, usa 25.245, 25.180 y 25.109 casos de evaluación en los orígenes horarios de 2025 a +24, +48 y +72 h, respectivamente. La métrica descriptiva de la ablación es el promedio de los RMSE por estación ponderado por observaciones. El contraste principal de la Tabla 1 usa orígenes diarios comunes a las 00 h, con 1025, 1020 y 1017 pares estación-origen en el Panel A y una intersección propia de 1043, 1036 y 1031 en el Panel B para SARIMAX. En el Panel A, XGBoost/SARIMA obtienen 7,03/7,39, 7,74/7,55 y 7,72/7,60 ppb. La ventaja de XGBoost se detecta a +24 h en el contraste principal. La ablación y dichos contrastes emplean poblaciones distintas. Se conserva en la memoria la ablación aprobada a +24 h, la dispersión entre semillas, la sensibilidad con la pasada del mismo día y el uso retrospectivo de ERA5.

**Hinestroza-Ramírez et al.** Las métricas de la Fig. 12 (p. 14) son distribuciones por estación. Con WRF, los RMSE tienden a ser menores y las correlaciones mayores en ambos períodos. La discusión indica mayor sesgo negativo en W1. La Fig. 12d muestra el desplazamiento de LE-WRF hacia valores positivos en W2. Se preservan las distribuciones sin derivar medias numéricas entre estaciones. Las Figs. 13–14 muestran máximos en el fondo del valle en campos simulados con WRF. La verificación empleada para las métricas fue superficial. La configuración meteorológica completa varía con el forzamiento.

OpenCode documentó la discrepancia entre 0,002° (≈220 m) de GMTED2010 en el texto (p. 5) y 2 km × 2 km en la Tabla 3 (p. 6), la abreviación a 1 km de WRF D4 en la figura frente al 1,1 km del texto y la Tabla 1, y la remisión a Tabla 3 para resoluciones WRF que figuran en la Tabla 1. Kain–Fritsch aparece en p. 5 y está omitido en Tabla 2. El texto describe EDGAR en D1–D3. El inventario antropogénico de D4 queda sin especificar en la Tabla 3.

## Bertrand y el posprocesamiento CAMS

**Diseño.** Entre 2017 y 2019, la mediana del ensamble CAMS reunía CHIMERE, EMEP, EURAD-IM, LOTOS-EUROS, MATCH, MOCAGE y SILAM, con meteorología de IFS (§2, pp. 5318–5319 / PDF 2–3). La evaluación corresponde a las primeras 24 h del pronóstico en 2019. Se distingue el ajuste local en 2018 (junio–septiembre para O₃) del global actualizado diariamente, con ventana final de tres días y sustracción del sesgo medio de la concentración del contaminante objetivo en cada estación. Se conserva Set1 en la comparación final. Set2 añade radiación de onda corta, presión superficial, nubosidad y precipitación. Lm es mínimos cuadrados ordinarios, con penalización nula en la ecuación (2). En la Fig. 1 (p. 5322 / PDF 6), con el ajuste local corto, Set2 eleva el RMSE de Lm y también se observa visualmente deterioro de Ridge para el máximo diario de O₃. La redacción conserva el resultado explícito de los autores para Lm.

**Reconstrucción interna.** Si \(B\) es el RMSE de referencia y \(r\) la reducción proporcional, el valor central reconstruido es \(B(1-r)\). Los intervalos propagan ±0,05 µg/m³ en \(B\) y ±0,005 en \(r\). Las cifras proceden de las Tablas 2 y 3 (p. 5325 / PDF 9) y se expresan en µg/m³ salvo la reducción.

| Objetivo del RF global en PM₂,₅ | CAMS crudo | Reducción publicada | RMSE reconstruido | Intervalo compatible |
| --- | ---: | ---: | ---: | --- |
| Media diaria, Tabla 2 | 6,6 | 37 % | 4,158 | [4,09375–4,22275] |
| Máximo diario directo, Tabla 2 | 14,9 | 31 % | 10,281 | [10,17225–10,39025] |
| Concentración horaria, Tabla 2 | 8,6 | 22 % | 6,708 | [6,62625–6,79025] |
| Máximo a partir de predicciones horarias, Tabla 3 | 15,2 | 31 % | 10,488 | [10,37775–10,59875] |

Los dos máximos son compatibles con un mismo error en el intervalo [10,37775–10,39025] µg/m³. Los valores centrales de 10,28 y 10,49 µg/m³ no establecen una superioridad inequívoca. La memoria presenta las reducciones y sus referencias publicadas. La detección de excedencias es un contraste distinto. En las Figs. 5–6 (pp. 5326–5327 / PDF 10–11), el GBM global diario obtiene un CSI de 0,34 en el máximo diario de O₃ (umbral de 180 µg/m³), frente a 0,22 de persistencia. El RF global horario alcanza 0,40 en la media diaria de PM₁₀ (umbral de 50 µg/m³). En O₃ diario local, los modelos lineales detectan mejor que los árboles locales. Las figuras sustentan estos resultados por esquema, contaminante y agregación. La atribución a la pérdida cuadrática queda descartada como conclusión de ese diseño.

## Conocimiento transferible y revisión estructural

- Las covariables pueden informar directamente al predictor o determinar conexiones en un grafo. Una arquitectura guiada por operadores de transporte es distinta de una formulación que impone conservación física explícita.
- La ablación de fuentes requiere precisar el comparador, las poblaciones y la métrica. El reanálisis retrospectivo y la meteorología operativa tienen diferente disponibilidad y diferente error. La resolución del campo meteorológico y la de la malla química describen componentes distintos. Cambiar una configuración atmosférica completa introduce varios cambios simultáneos.
- El posprocesamiento por estación y el ajuste compartido explotan información espacial distinta. Las ventanas móviles permiten actualizar el ajuste y estimar el sesgo reciente por sitio. Un agregado predicho directamente y un agregado calculado sobre predicciones tienen referencias propias. Los errores continuos y la detección de excedencias caracterizan desempeños diferentes.
- **Tabla 3.2 (U06-13 y U06-14 de OpenCode).** Revisar la atribución a AirFormer del 6,1 %, la expresión «comparadores tabulares», el MFB negativo genérico con WRF y el rótulo «bajo MSE» aplicado a la detección.
- **§3.5 (U06-15 de OpenCode).** Revisar «concatenar viento» y la atribución genérica al comparador AirFormer. La Tabla 3.1, la Tabla 3.2 y §3.5 conservan en esta incorporación su contenido de partida.
