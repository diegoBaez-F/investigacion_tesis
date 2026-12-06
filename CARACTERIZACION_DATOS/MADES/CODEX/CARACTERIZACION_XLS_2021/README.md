# MADES_PARAGUAY — Caracterización inicial del XLS de 2021

Se examinó exclusivamente [2021 completo.xls](</home/dbaez/tesis/data/mades/raw/2021 completo.xls>) como fuente de mediciones. El SHA-256 `592cf2636c9ec3a13fda96300d5886515ad2c2036543d27a7e18f81847e194f0` coincide con el [inventario histórico](../INVENTARIO_HISTORICO/README.md) y con el miembro archivado de `mades.zip`. Ese cotejo establece la procedencia de la copia local. El inventario no recuperó el comprobante de entrega original del libro ni su identificación instrumental.

## Libro, variables y marcas temporales

- Contenedor OLE, Excel BIFF8, 942.080 bytes. El contenedor registra a **Ulises Lovera** como autor y último editor. Sus campos de creación y guardado son del 31/03/2024. Son metadatos del documento, independientes de las fechas de las observaciones.
- Una hoja visible, `Sheet`, con 8.763 filas y ocho columnas. Las filas 1–3 son encabezados. Las columnas A–H son `Date`, `CO`, `NO2`, `OZONE`, `PM10`, `PM25`, `SO2` y `SO2`. El primer encabezado repite `MADES_PARAGUAY` sobre B–H. `SO2` en G está completamente vacío. `SO2` en H tiene 6.981 valores numéricos. Ambos canales conservan alias distintos en el inventario.
- `UG/M3` aparece únicamente en H3. El XLS carece de unidades explícitas por canal para las dos fracciones de PM y los otros gases. El informe institucional usa µg/m³ para ambas fracciones de Parque Guasu. Se usa esa unidad en las figuras como **inferencia documental**, sin reescalar los valores del libro.
- Las 8.760 marcas son fechas seriales del sistema Excel 1900, con formato de presentación `dd-mmm-yyyy hh:mm`. Son únicas y cubren cada hora desde el 01/01 a las 00:00 hasta el 31/12 a las 23:00. No hay filas duplicadas por marca ni horas ausentes de la retícula en ningún mes. El espaciado demuestra que el registro tabular es horario. Quedan indeterminados el huso, el intervalo de integración y si la hora indica inicio, fin o momento de registro.

## Cobertura y distribución de las fracciones

| Mes | PM₂,₅ n | PM₁₀ n | Mediana PM₂,₅ | Mediana PM₁₀ |
|---|---:|---:|---:|---:|
| Ene | 0 | 0 | — | — |
| Feb | 4 | 4 | 0 | 0 |
| Mar | 698 | 717 | 9,2 | 23 |
| Abr | 720 | 720 | 9,75 | 22 |
| May | 743 | 743 | 11,3 | 25 |
| Jun | 720 | 720 | 10,3 | 22 |
| Jul | 634 | 634 | 19,15 | 39 |
| Ago | 743 | 743 | 26 | 49 |
| Sep | 718 | 718 | 21,3 | 37 |
| Oct | 740 | 740 | 10,4 | 22 |
| Nov | 718 | 718 | 10,1 | 22 |
| Dic | 744 | 744 | 14,85 | 31 |
| **Anual** | **7.182** | **7.201** | **13,1** | **28** |

La cobertura numérica anual es **81,99 % para PM₂,₅** y **82,20 % para PM₁₀**. Hay 1.559 horas con ambas fracciones vacías y 19 horas con solo PM₁₀ (todas en marzo). Las ausencias son celdas en blanco formateadas. En el cuerpo de la hoja, ninguna variable contiene texto, errores u otro contenido no numérico aparte de esos blancos. La mayor interrupción después del comienzo de marzo es de 110 horas en ambas fracciones, del 23/07 03:00 al 27/07 16:00, inclusive. Las cuatro horas disponibles en febrero son ceros simultáneos del 05/02 entre 05:00 y 08:00. La baja cobertura de ese mes limita la interpretación de su mediana.

Se conservaron todos los valores numéricos en los resúmenes. PM₂,₅ contiene **11 ceros (0,15 %)** y **134 negativos**. PM₁₀ contiene **13 ceros (0,18 %)** y **28 negativos**. Las medianas mensuales más altas se observan en agosto para ambas fracciones. Los máximos de PM₂,₅ y PM₁₀ son 234,6 y 290, el 20/08 a las 08:00 y 20:00, respectivamente. Los mínimos son −329,5 de PM₂,₅ el 06/06 a la 01:00 y −213 de PM₁₀ el 01/03 a las 06:00. Los 7.201 valores numéricos de PM₁₀ son enteros como se exportaron. En PM₂,₅, 6.455 de 7.182 tienen parte no entera. Esa diferencia de representación no identifica la resolución de los analizadores. Los percentiles P1, P5, P25, P50, P75, P95 y P99 se calcularon con interpolación lineal de cuantiles, sin interpolar la serie.

## Coherencia interna

De los **7.182 pares numéricos**, **145 (2,02 %)** tienen PM₁₀ < PM₂,₅. La desigualdad persiste en **128 de 7.042 pares no negativos (1,82 %)** y en **124 de 7.027 pares estrictamente positivos (1,76 %)**. Hay nueve igualdades, cinco positivas y cuatro en cero. La mediana de PM₁₀−PM₂,₅ en todos los pares es 14,15. La menor diferencia es −46,8, con ambos valores negativos. La inversión mayor entre valores positivos es −33,2: PM₂,₅ = 158,2 y PM₁₀ = 125 el 23/08 a las 05:00 (fila 5625). El orden esperado de las fracciones acumuladas proporciona un control interno cuando ambas describen el mismo aire y soporte. Las inversiones son incidencias observadas y no identifican cuál canal o etapa produjo la diferencia. No se corrigieron ni se excluyeron.

## Asociación con Parque Guasu

El [informe MADES–PNUMA](/home/dbaez/biblioteca_tesis/medicion_atmosferica/MADES_PNUMA2023_InformeFinalSNAP.docx), final del §3.1 y §§3.2–3.4, documenta la instalación de la estación de referencia de Parque Guasu en marzo de 2021 y la medición de PM₁₀ y PM₂,₅. La [ficha local del catálogo](/home/dbaez/pm25_ml_experiment/01_data_raw/stations_metadata/mades_web/station_pages/station_1_estacion-de-referencia-parque-guasu.html) identifica el sitio como Thermo Fisher. El inventario anterior registra que un libro de 2024 nombrado Parque Guasu comparte el rótulo `MADES_PARAGUAY` y la estructura de ocho columnas. La presencia de datos positivos de ambas fracciones desde el 01/03/2021 es compatible con el período del informe. Los cuatro ceros de febrero son anteriores al mes de instalación declarado y su significado sigue abierto.

**Dictamen:** Parque Guasu es una identificación plausible del sitio. El XLS aporta el rótulo genérico y un formato de exportación, pero carece de código de estación, marca o número de serie de los analizadores y metadatos de método. La ficha de catálogo caracteriza el sitio que describe, sin vincular el instrumento en operación en 2021 con este libro. La asociación sigue provisional y el instrumento exacto queda indeterminado.

## Productos reproducibles

- [Series horarias](figuras/01_series_horarias.pdf) y [distribuciones mensuales](figuras/02_distribuciones_mensuales.pdf). La escala simétrica permite representar ceros y negativos, y los huecos no se rellenaron.
- `tablas/` contiene los metadatos y encabezados, tipos de celda, retícula mensual, cuantiles, rachas sin medición, extremos e inversiones identificadas por fila.
- `VERIFICACION.txt` registra los controles de la huella original, la retícula, los conteos y los ceros.

Ejecutado con Python 3.11, xlrd, NumPy, pandas y Matplotlib del entorno local `env_asu`, con `file` para los metadatos OLE.

```bash
python -B caracterizar.py '/home/dbaez/tesis/data/mades/raw/2021 completo.xls' /ruta/a/salida
```
