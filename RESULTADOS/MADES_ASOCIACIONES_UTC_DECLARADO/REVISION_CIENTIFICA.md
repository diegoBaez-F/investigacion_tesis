# Asociaciones horarias de PM₂,₅ con gases y meteorología local

**Revisión científica · MADES · 26 de diciembre de 2026**

La [figura independiente](fig_mades_asociaciones_pm25.pdf) recupera el panel de asociaciones de la figura 03. Cada celda muestra la mediana de las correlaciones de Spearman calculadas por estación sobre pares de observaciones horarias. Las estaciones que contribuyen a una celda tienen el mismo peso. Se mantienen las nueve variables y los siete grupos del panel original.

## Resultados vigentes

| Familia y régimen | CO | NO | NO₂ | O₃ | SO₂ | Temp. | HR | Presión | Viento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oizom · septiembre 2024 | 0,733 | −0,177 | 0,219 | 0,132 | 0,648 | 0,466 | −0,270 | −0,556 | −0,254 |
| Oizom · julio–octubre | 0,680 | −0,019 | 0,366 | 0,187 | 0,175 | 0,314 | −0,033 | −0,307 | −0,033 |
| Oizom · noviembre–junio | 0,498 | −0,041 | 0,168 | 0,057 | 0,163 | 0,045 | 0,001 | −0,116 | −0,254 |
| Kunak · julio–octubre | 0,462 | — | 0,176 | −0,075 | 0,359 | 0,158 | −0,173 | −0,191 | −0,233 |
| Kunak · noviembre–junio | 0,478 | — | 0,359 | −0,305 | 0,479 | −0,067 | −0,021 | 0,028 | −0,366 |
| Referencia · julio–octubre | 0,202 | 0,199 | 0,324 | −0,079 | 0,021 | 0,077 | −0,094 | −0,137 | −0,183 |
| Referencia · noviembre–junio | 0,153 | 0,436 | 0,311 | −0,043 | 0,054 | −0,029 | 0,080 | 0,059 | −0,076 |

La [tabla por régimen](asociaciones_por_regimen.tsv) conserva la precisión de las medianas, los valores publicados y sus diferencias, los intervalos entre estaciones, la mediana de Pearson y el soporte de cada celda. La [comparación por estación](comparacion_por_estacion.tsv) contiene las dos versiones de cada fila, las fechas UTC inicial y final y los años con pares efectivos.

- **Oizom.** Seis estaciones contribuyen para CO, NO₂, O₃ y meteorología, y cinco para NO y SO₂. En septiembre de 2024 se utilizaron de 224 a 510 pares horarios por estación, según el sitio. CO tiene la mayor asociación positiva en las tres filas Oizom y SO₂ aumenta en septiembre respecto de los dos regímenes más amplios. La presión muestra la asociación meteorológica de mayor magnitud en septiembre.
- **Kunak.** Los coeficientes de CO, NO₂, O₃ y SO₂ proceden del sensor de Parque Guasú. Por ejemplo, CO usa 1.954 pares en julio–octubre y 3.734 en noviembre–junio. NO carece de coeficiente elegible. La meteorología abarca las tres estaciones, con 1.954–2.735 pares por estación y variable en julio–octubre y 2.581–4.135 en noviembre–junio.
- **Referencia.** Corresponde a la estación Thermo Fisher de Parque Guasú. Los pares por covariable oscilan entre 1.754 y 2.536 en julio–octubre, y entre 2.106 y 3.066 en noviembre–junio. En Kunak y en la referencia, julio–octubre corresponde a 2026, y noviembre–junio incluye pares desde diciembre de 2025 hasta diciembre de 2026, por lo que se retiró el rótulo general «2026» de esas filas del panel.
- Septiembre de 2024 forma parte de julio–octubre. Las comparaciones son descriptivas, con cobertura desigual y autocorrelación temporal. La concordancia de rangos por sí sola no identifica fuentes de aerosol, efectos meteorológicos ni causalidad. La unidad de CO y el origen de su salto de escala siguen abiertos. La interpretación química de SO₂ y su posible sensibilidad cruzada también quedan abiertas.

## Conciliación con el expediente publicado

| Oizom | Régimen | Spearman publicado → vigente | Cambio |
|---|---|---:|---:|
| NO | Septiembre de 2024 | −0,10260 → −0,17690 | −0,07430 |
| SO₂ | Noviembre–junio | 0,22430 → 0,16310 | −0,06120 |
| SO₂ | Julio–octubre | 0,21700 → 0,17540 | −0,04160 |
| SO₂ | Septiembre de 2024 | 0,68510 → 0,64810 | −0,03700 |
| NO | Julio–octubre | −0,05560 → −0,01900 | +0,03660 |
| CO | Septiembre de 2024 | 0,74055 → 0,73325 | −0,00730 |

Las **289 claves** de estación, covariable y régimen coinciden entre versiones. Cambiaron los recuentos horarios en 146 filas y el Spearman en 206. De las 61 celdas numéricas del panel, 41 cambian y 56 presentan diferencias absolutas de hasta 0,01. La composición por estación y el signo de las medianas se mantienen. Para la estación de referencia, las celdas reproducen la versión publicada.

La revisión conserva el desplazamiento horario declarado por cada archivo y armoniza la consolidación según la auditoría local. En septiembre, los tres Oizom de Alto Paraná pasan de 506 a 510 pares por estación para CO, NO y SO₂. Para el CO de Alto Paraná, la primera hora disponible en la escala nueva pasa de las 00:00 UTC registradas en el expediente publicado a las 06:00 UTC del 1 de septiembre de 2025. La última hora previa es 02:00 UTC. Esa brecha impide fechar el cambio físico con más precisión. Los tramos posteriores al cambio conservan sus recuentos y coeficientes de Spearman de CO en las seis estaciones Oizom y quedan disponibles en la tabla por estación. El panel representa CO Oizom por estación del año en el tramo previo al cambio y conserva septiembre de 2024 como ventana propia.

## Trazabilidad interna

- La versión para el manuscrito se genera con `python reproducir.py --figura-tesis RUTA.pdf` a partir de la tabla por régimen verificada. La edición se limita a los rótulos y a la composición gráfica. Las 63 celdas, incluidas las dos ausencias de coeficiente, coinciden con las de la figura de revisión.
- **Tabla 13 vigente** — [tabla de trabajo](../../CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026/tablas/13_api_asociaciones_gases_meteo.tsv), regenerada el 26 de diciembre bajo UTC declarado. SHA-256 `69fd17c77bba3a5a02908dab92cefedc9ab24e251d8773880331c3f810b51244`.
- **Tabla 13 publicada** — commit `e02a1cb9a0afbc68700d169f15ca84881fd8a8e2`, verificado en `refs/heads/main` de GitHub. SHA-256 `5f0218d75f31d9618f018a0f4baa7390c84c34f1cef62213460293753b341b5f`. Ambas tablas coinciden con sus respectivos manifiestos.
- **Producto horario** — `/home/dbaez/tesis/data/mades/productos_temporales/utc_declarado_20261226/api_hourly.parquet`, SHA-256 `48748e3477ec6f7b92f036f1c8a5bfc68b9ea66a1d96a0526df43c837eee31af`. La reproducción aislada verifica las 289 filas, incluidos ambos coeficientes, los recuentos y los percentiles de cada covariable. El código está en [reproducir.py](reproducir.py).
- **Emparejamiento y filtros** — coincidencia de estación y hora UTC desde el 1 de enero de 2024, con al menos 100 pares válidos por combinación de estación, variable y régimen y sin imputación. Se descartan PM₂,₅ negativo y tramos de al menos 12 ceros consecutivos en la referencia, así como los tramos de ceros persistentes de PM₂,₅ y de cada gas en Costanera. Los coeficientes se calculan sobre niveles horarios. Los límites del salto de CO son específicos de cada sitio Oizom.
- **Fuente gráfica y criterio temporal** — [figura 03 vigente](../../CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026/figuras/fig03_mades_espacial_gases_meteo_y_sep2024.pdf), panel (b), y [auditoría temporal](../../CARACTERIZACION_DATOS/MADES/CARACTERIZACION_2022_2026/AUDITORIA_TEMPORAL_API.md). La regla UTC reproduce las marcas declaradas por las fuentes. La validación independiente de los relojes instrumentales sigue pendiente.
