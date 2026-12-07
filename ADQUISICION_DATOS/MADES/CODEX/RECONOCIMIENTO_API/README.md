# Reconocimiento de la API de calidad del aire del MADES

**Corte de consulta:** 6 de diciembre de 2026, 21:06–21:09 en Asunción para la API. Las fichas públicas se recuperaron después, en el mismo turno. El diario conserva los instantes de inicio en UTC. Los extremos del catálogo son instantáneas y no certifican cobertura continua.

El catálogo autenticado anuncia **9 estaciones, 53 parámetros y 263 pares estación–parámetro**. Las cuentas por ID son 23, 43, 34, 29, 29, 29, 24, 24 y 28 para 1, 2, 3 y 5–10, respectivamente. Incluye material particulado, gases, meteorología, índices y promedios, ruido, luz y telemetría. Se conservaron los nombres exactos, incluso cuando su ortografía o significado físico requieren confirmación. Los extremos y la procedencia de las cadencias observadas se consultan en el [inventario de pares](tablas/parametros_actuales_por_estacion.tsv).

## Notebook anterior y archivos

Se examinaron las 16 celdas y se recuperaron metadatos de las salidas archivadas. El notebook no fue ejecutado.

| Celdas | Flujo y alcance |
|---|---|
| 1 | Define el descargador por variable, estación y año. Acumula todas las páginas en memoria, ordena la marca y escribe una sola serie Parquet. El ejemplo recorre 2022–2026 para PM₂,₅ con ID 2. Conserva valores e índice temporal. |
| 2–4 | Lista estaciones, filtra por actividad y recolección. La función de cobertura cuenta bins horarios no vacíos a través del descargador que también guarda un archivo. |
| 5–9 | Solicita el catálogo de parámetros con reintentos. Inspecciona la cantidad de parámetros y los extremos de PM₂,₅. Calcula duración entre extremos, que difiere de cobertura observada. |
| 10 y 16 | Celdas vacías. |
| 11 | Repite la descarga por estaciones y años (2019–2025), excluye ID 2 y guarda por ID. Si ocurre un error después de una página, puede guardar un archivo parcial. Una ejecución posterior lo omite por su sola existencia. |
| 12–13 | Diagnóstico DNS y variante por IP, encabezado de host y verificación TLS desactivada. El código visible recorre 2023–2025 para lluvia y gases. Los reintentos de red y HTTP carecen de un máximo de intentos. |
| 14 | Pide la clave mediante entrada enmascarada, lista parámetros y rangos. De su salida se recuperaron 52 códigos y 170 pares históricos. |
| 15 | Consulta nombres y PM₁₀ para los ID 2–7 entre el 17 y el 21/12/2024. Calcula conteos, extremos y medianas en memoria. La salida ya muestra que algunos ID con datos estaban ausentes del listado de estaciones. |

El directorio histórico contiene **194 Parquet, 10.007.229 filas y 103.071.886 bytes**. El script inspecciona solo metadatos y columnas temporales, y diferencia los libros y exportaciones tabulares, incluido el XLS de 2021. El [inventario histórico anterior](../../../../CARACTERIZACION_DATOS/MADES/CODEX/INVENTARIO_HISTORICO/README.md) documenta otros Parquet y la procedencia del XLS. El [inventario de Parquet en la ruta solicitada](tablas/parquet_archivados.tsv) registra filas, extremos, duplicación por fecha y moda temporal.

## Acceso, límites y contrato comprobado

Hay asignaciones literales de la clave en las celdas 1, 11 y 13, y entrada enmascarada en 14 y 15. La prueba utilizó la credencial archivada de la celda 1 solo en la cabecera HTTPS X-Api-Key, contra el dominio oficial, con TLS verificado y redirecciones desactivadas. El método Bearer también está documentado. La variante por IP con TLS desactivado quedó fuera de la prueba. [Documentación oficial](https://calidadaire.mades.gov.py/acceso-api/documentacion)

| Ruta | Resultado |
|---|---|
| GET stations | 401 sin clave y 200 con clave. Nueve estaciones. |
| GET stations/{id} | 200 para ID 1, 2 y 10. 404 para ID 4. El detalle repite los campos básicos del catálogo en los casos comprobados. |
| GET parameters | La primera solicitud agotó el tiempo de espera. Un reintento con espera más amplia devolvió 200 y los 53 parámetros. |
| GET stations/{id}/data | 200 en 14 páginas pequeñas, incluida una segunda página de control y el histórico de ID 4. Se recuperaron 160 filas. |

La paginación real se entrega en **data, links y meta**. El cursor está en **links.next**, como en el notebook. La documentación describe campos de continuación en la raíz. En la muestra de Costanera, el enlace solo incluía cursor y omitía parámetros originales. Reenviar los filtros con el cursor produjo otra página de 12 marcas del mismo día y variable, sin repetir marcas. El orden fue descendente. La consulta de un día incluyó registros hasta 23:55 con offset −03:00. Este control no fija la convención de fechas para toda la historia.

La documentación fija **60 solicitudes/minuto por clave**, confirmado por el encabezado de límite, un año máximo por consulta, fechas no futuras y 1–100 filas por página. Menciona tres registros por minuto por IP, límite que no se probó y que no se usa como tasa de datos. Hubo 24 peticiones en total, dos de ellas controles sin clave, sin buscar agotar cuotas. [Contrato publicado](https://calidadaire.mades.gov.py/acceso-api/documentacion) · [Términos de uso](https://calidadaire.mades.gov.py/terminos-y-condiciones)

## Identificación, unidades y relojes

- Hay una estación Thermo Fisher etiquetada como de referencia (1), cinco Oizom (2, 3 y 5–7) y tres Kunak (8–10). Las fichas públicas identifican Kunak AirPro 2, 3 y 4. Las descripciones recuperadas de Oizom y Thermo Fisher no especifican el modelo de cada analizador. La etiqueta actual de Parque Guasú tampoco identifica por sí sola el instrumento del XLS de 2021. [Instrumentación documentada](tablas/instrumentos_documentados.tsv)
- El catálogo y las filas de muestra no incluyen unidad ni período de muestreo. El visor etiqueta la temperatura en °C y la velocidad del viento en km/h. Son unidades de presentación y no certifican las escalas crudas de la API. Se dejaron en blanco las unidades y cadencias nominales sin documentación. No se infirieron unidades de la magnitud numérica ni de los umbrales normativos. [Visor oficial](https://calidadaire.mades.gov.py/)
- Entre las muestras Oizom de IDs 2–4 la moda fue de 5 minutos. Para PM₂,₅ de ID 1 y el índice de Costanera fue de 60 minutos. Para PM₂,₅ del Kunak ID 8 fue de 10 minutos, con un salto de 601 s en la misma muestra. Por par se identifica si la evidencia proviene de una muestra actual o de un Parquet del mismo par. [Diagnóstico temporal de muestras](tablas/muestras_conteos.tsv)
- Los extremos de parameters carecen de offset explícito. Las muestras de lecturas sí contienen offset. Algunos extremos de Kunak figuran con horas posteriores a la medianoche siguiente al día civil local de consulta. Los extremos de catálogo y visor se conservaron como fueron publicados. No se les asignó un huso.

## Comparación histórica

La primera lista del notebook tenía 10 ID y el JSON archivado conserva un subconjunto de seis. La lista vigente agrega Itaipú 5–7 respecto de ese JSON. Campus UNA, **ID 4**, está ausente de los catálogos actuales y su detalle devuelve 404, pero una consulta de PM₂,₅ del 10/05/2025 devolvió 12 filas. El ID 8, hoy ubicado en la Facultad de Ingeniería, es otro registro de estación. Los ID 8 y 9 mantienen código de dispositivo pero cambiaron nombre y coordenadas entre el archivo y la consulta. La coordenada vigente no debe asignarse a toda la historia. ID 1 figura ahora sin mantenimiento. Los tres Itaipú tienen series desactualizadas según el visor, aunque la lista API conserva las banderas de actividad y recolección.

Los **170 pares** de la salida histórica de la celda 14 siguen en el catálogo y hay **93 pares adicionales**. Se agrega el código aqi_pm. Los extremos iniciales coinciden como texto para los pares comunes y 161 extremos finales difieren. En Costanera, cuatro filas de PM₂,₅ del 31/12/2004 confirman que hay datos puntuales en la fecha inicial, sin establecer cobertura hasta las series recientes. El Parquet archivado de ese día contiene una fila. En el catálogo actual, las fracciones de Parque Guasú de referencia comienzan en diciembre de 2025. [Comparación de estaciones](tablas/comparacion_estaciones.tsv) · [Comparación de parámetros](tablas/comparacion_parametros.tsv)

## Volumen preliminar

El visor publica **18.576.089 registros para 185 pares** identificados en la API. Quedan 78 pares sin conteo público. En 113 pares cambia al menos un minuto algún extremo al cotejar las etiquetas de ambas fuentes sin conversión. Las cifras públicas son un anclaje de volumen y no se presupone igualdad fila a fila con la API. La población estimada excluye los posibles históricos de estaciones que el catálogo actual omite, como ID 4. [Conteos del visor cotejados](tablas/disponibilidad_visor.tsv)

| Supuesto para los 78 pares sin conteo, sumados a los conteos públicos | Filas totales | Páginas mínimas aproximadas de hasta 100 |
|---|---:|---:|
| Una fila por hora | 22,66 millones | 226.715 |
| Densidad pública mediana de los pares de cada estación | 28,83 millones | 288.388 |
| Una fila por cinco minutos | 67,58 millones | 675.914 |

El supuesto mediano equivale a **0,30 GB de Parquet** con 10,30 bytes por fila del histórico y **3,6 GB de JSON** como proxy con 126 bytes por fila de páginas cortas, que incluyen sobrecarga. Son GB decimales. Las 288.388 páginas requieren unas **80 horas ideales** a 60/min, o **107 horas** a 45/min, sin latencias, reintentos ni validación. Los tres escenarios son sensibilidades, no límites garantizados. Las extensiones con extremos de 2004 pueden inflar las hipótesis densas. [Estimación por par](tablas/volumen_con_conteos_publicos.tsv)

## Arquitectura propuesta para una adquisición posterior

1. **Catálogo fechado y versionado.** Conservar catálogo y fichas con huellas, hora de consulta y procedencia. Mantener un inventario explícito de ID históricos consultables fuera del catálogo y coordenadas con períodos de validez cuando estén documentados.
2. **Tareas por estación, parámetro y ventana.** Fijar filtros y fecha de corte. Usar ventanas de hasta un año, preservar la marca original con offset y derivar UTC únicamente cuando corresponda. Mantener la unidad pendiente hasta verificarla.
3. **Transferencia acotada.** Un trabajador inicial y límite compartido bajo el máximo. Admitir las dos estructuras de continuación, validar dominio y ruta y reenviar filtros. Aplazar ante 429, atendiendo Retry-After si existe. Reintentar solo errores transitorios, con intentos acotados y estados explícitos para errores permanentes.
4. **Persistencia por página y cursor.** Conservar cuerpos originales y huellas, sin encabezados de autenticación. Registrar cada página y su siguiente cursor de forma atómica antes de avanzar. Si caduca un cursor, reiniciar solo su ventana, cotejando las páginas guardadas. Distinguir los estados vacío, parcial, completo y fallido.
5. **Cierre y actualización.** Verificar última página, filtros, orden, duplicados, nulos y divergencias en una misma marca. Preservar repeticiones discrepantes porque la muestra carece de ID de fila. Generar Parquet después del cierre. Versionar eventuales revisiones mediante solapamiento controlado en futuras actualizaciones, conservando los originales.

## Reproducción

El expediente contiene scripts, tablas e instantáneas acotadas, no una copia del notebook ni de los HTML. Para recalcular con el entorno env_asu:

~~~sh
python -B inventariar.py \
  /home/dbaez/tesis/projects/anteproyecto/22_mades_download.ipynb \
  /home/dbaez/pm25_ml_experiment/01_data_raw/stations_metadata/mades_api/mades_stations.json \
  /home/dbaez/tesis/data/mades en_linea /tmp/mades-tablas
python -B consolidar_metadatos.py en_linea visor_publico /tmp/mades-tablas
~~~

Para sondear nuevamente, sondear.py acepta entrada enmascarada o la variable de entorno MADES_API_KEY ya aprovisionada. También puede leer la ruta del notebook histórico en memoria. Se exige una salida nueva. visor.py lee solo el índice y las fichas públicas. En el expediente, consultas.json conserva las tres tandas del sondeo en orden temporal y los otros JSON conservan la última tanda exitosa de cada ruta.
