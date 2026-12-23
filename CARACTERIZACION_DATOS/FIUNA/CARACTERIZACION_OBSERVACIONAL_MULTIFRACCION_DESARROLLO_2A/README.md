# Caracterización observacional multifracción FIUNA — desarrollo 2A

Expediente científico del 23 de diciembre de 2026, para revisión del investigador. Complementa la caracterización PM₂,₅ de §4.3.6 sin acceder analíticamente a la prueba principal ni a 2021. Se estudian las tres fracciones observadas en las once estaciones, dentro del intervalo UTC semiabierto `[2019-04-01 00:00, 2020-05-01 00:00)`. No se ejecutó aprendizaje automático ni se intervino en MADES.

El informe científico se encuentra en `INFORME.md`. Los resultados son descriptivos, sujetos a revisión científica independiente. Se preservan aparte los procedimientos y productos anteriores.

## Procedencia y método

- Producto `fiuna_intermedio_propio_v1/D/Estacion*.parquet`. Se usa la dimensión temporal UTC, `hay_observacion`, identificadores y concentraciones originales conservadas por D. Filtro Arrow antes de convertir a pandas; aserciones de fechas, unicidad, retícula y registro de huellas de filas **filtradas** (no de bytes de las observaciones reservadas). Los huecos permanecen explícitos.
- Se aplica el promedio aprobado por variable con al menos seis lecturas finitas de cinco minutos por hora, sin requisito añadido de extensión. Los criterios de nueve y doce lecturas sirven de sensibilidad. No se interpolan, corrigen ni eliminan máximos. El producto derivado `productos/horario_desarrollo_2A.parquet` contiene solamente desarrollo y agrega los recuentos y variables contextuales necesarios; el original conserva el detalle subhorario y trazabilidad reversible. El archivo se conserva como derivado local reproducible.
- Metadatos de las once estaciones: copia byte a byte de `METODOLOGIA/FIUNA_4_2_1/estaciones_fiuna.tsv`. Tráfico: estaciones 1–8 y 10; fondo urbano: 9; fondo rural: 11. Para comparación homogénea se separan la cohorte fija 2–11 y la ventana de las once estaciones desde el 01/01/2020 03 UTC. En contrastes de grupo se utiliza la mediana horaria de las estaciones de tráfico con todas las estaciones de la cohorte elegibles en esa hora. No se promedian automáticamente sitios de diferente naturaleza; la mediana de las diferencias horarias puede diferir de la resta de medianas de grupo. Las distribuciones individuales en una ventana común preservan su propia cobertura, y se ofrece además el soporte completo simultáneo de red.
- CDF empírica inversa para cuantiles de distribuciones y umbrales. Anomalías respecto a la mediana convencional de cada combinación hora UTC de inicio y semestre (abril–septiembre y octubre–marzo), como en §4.3.6. Se conserva sensibilidad del perfil diurno al abril repetido. Las horas UTC pueden relacionarse con hora civil histórica, que varió; el perfil no prueba un patrón específico de emisiones.
- ACF Pearson por pares en tiempo físico hasta 168 h. CCF de anomalías con la convención Corr(a(t+lag), b(t)), ±6 h en pares metropolitanos y ±12 h con Cerrito. Comparaciones simultáneas Pearson/Spearman con soportes y distancias geográficas, incluidos el tramo común de 2020 y sensibilidad previa al 19 de abril. Se conserva el análisis anterior PACF e incrementos de PM₂,₅ en su expediente aprobado; el presente trabajo amplía ACF, CCF y correlaciones a las tres fracciones.
- Diferencias y cocientes granulométricos sobre las mismas marcas subhorarias para cada par de fracciones; requieren seis marcas conjuntas para el resumen horario. El cociente de medias del par requiere denominador positivo y numerador no negativo. Las inversiones, ceros e igualdades positivas se contabilizan en la población de registros simultáneos de cinco minutos. Comparación E4 entre 12–18 y 22–28 de abril de 2020 UTC: ventanas de siete días antes y después de la transición previamente documentada del 19–21 de abril; se omiten los días de transición; no se extiende a mayo. Las fechas UTC no garantizan identidad exacta con las fechas escritas del expediente histórico.
- Rachas locales sobre P90/P95 específicos de estación y fracción, estricto `>`; sensibilidad a separación inferior a seis horas observadas bajo el umbral, como en §4.3.6. Se conservan horas netas superiores y extensión; ausencias y fronteras producen censura. El nuevo catálogo multisitio usa el mínimo físico de coincidencia entre dos emplazamientos (dos o más estaciones sobre sus respectivos umbrales), con rachas contiguas, sin unir intervalos ausentes. Se computan horas, máximos, extensión simultánea máxima, número de sitios observados y la mayor distancia entre estaciones que superan simultáneamente. La extensión describe la red y no una superficie de pluma. Una hora es indeterminada cuando observaciones ausentes podrían alterar el criterio de coincidencia. Se cuentan también los tramos de inicio escalonado del núcleo 2–11 como indeterminados si procede. Para la red 11 se conserva la referencia de cada estación en su desarrollo y se presenta sensibilidad con cuantiles reestimados en la ventana común. P90 y P95 son umbrales relativos descriptivos, no límites sanitarios.
- Los resultados de PM₂,₅ de `CARACTERIZACION_HORARIA_DESARROLLO_2A` se cotejaron en soporte horario, valores de ACF, umbrales y rachas. Se reutiliza su fundamento y su población; la extensión multifracción permite comparar propiedades en un soporte acreditado. Las verificaciones computacionales de este expediente fueron realizadas por el mismo agente, por lo que la validación científica independiente permanece pendiente.

## Archivos y reproducción

- `caracterizar.py` genera, desde las lecturas filtradas, las tablas primarias, el producto horario de desarrollo y las ocho figuras candidatas PDF/PNG.
- `resumir.py` utiliza solo el producto y tablas generados; produce resúmenes de soporte común, sensibilidades, contexto de máximos, episodios y autocorrelaciones. Su salida textual se preserva como `resultados_resumen.txt`.
- `verificar.py` contrasta invariantes, una agregación independiente en tres ventanas de cada estación y el expediente anterior PM₂,₅. Escribe `VERIFICACION.json`.
- `graficar.py` reproduce las figuras a partir de las tablas guardadas (revisión gráfica final realizada con este mismo mecanismo). La serialización de figuras PDF puede variar por metadatos de creación.

Desde este expediente en cluster, emplear un destino nuevo y la biblioteca ya instalada:

```bash
export MPLCONFIGDIR=/tmp/fiuna-observ-mpl
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python
D=/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/D
PREV=../CARACTERIZACION_HORARIA_DESARROLLO_2A
OUT=/tmp/fiuna_observacional_reproduccion
$PY caracterizar.py --input "$D" --metadata estaciones_fiuna.tsv --previous "$PREV" --output "$OUT"
$PY resumir.py --productos "$OUT" > /tmp/fiuna_observacional_resumen.txt
$PY verificar.py --productos "$OUT" --input "$D" --previous "$PREV"
$PY graficar.py --productos "$OUT" --metadata estaciones_fiuna.tsv
sha256sum -c SHA256SUMS.txt
```

El manifiesto conserva los límites, los conteos, las huellas del contenido filtrado y las versiones de bibliotecas. Los dos manifestes de integridad de los expedientes previos permanecen intactos. `SHA256SUMS.txt` verifica el expediente entregado. Las cifras del informe tienen naturaleza observacional retrospectiva y no se adoptan parámetros para experimentos predictivos futuros.
