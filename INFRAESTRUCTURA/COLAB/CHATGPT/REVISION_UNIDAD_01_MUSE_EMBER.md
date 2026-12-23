# Revisión documental de la Unidad 01 de Muse Ember

**Fecha:** 10 de diciembre de 2026. **Autor de la revisión:** ChatGPT. **Investigación revisada:** primera investigación técnica con OpenCode y Muse Ember 1.1 Free, razonamiento alto, en Google Colab.

La revisión fue documental, matemática y de coherencia interna. Contrastó las observaciones discutidas con el investigador con [UNIDAD_01.md](../OPENCODE/MUSE_EMBER/UNIDAD_01.md), [inventario_archivos.tsv](../OPENCODE/MUSE_EMBER/inventario_archivos.tsv), [resumen_inventario.txt](../OPENCODE/MUSE_EMBER/resumen_inventario.txt), [muestra_netcdf.txt](../OPENCODE/MUSE_EMBER/muestra_netcdf.txt) y ambos scripts originales. **No incluyó una nueva ejecución de los scripts sobre Google Drive.** Los originales se conservan íntegros; las correcciones de este documento no los reemplazan ni validan el conjunto científico.

## 1. Niveles verticales y dimensiones escalonadas WRF

Las secciones 6 del original (tabla y párrafo «Geografía») hablan de «45 niveles η» y «44 suficientes WRF + 1 superficie». La salida preservada muestra `bottom_top [44]` y `bottom_top_stag [45]`: son **44 niveles de masa y 45 interfaces verticales**, no 44 niveles más una superficie adicional.

En el archivo regular E01, las dimensiones registradas son:

| Campo | Dimensiones [tiempo, vertical, sur–norte, oeste–este] | Ubicación |
|---|---|---|
| T (también P en la muestra) | [24,44,199,219] | Niveles de masa |
| U | [24,44,199,220] | Escalonada en oeste–este |
| V | [24,44,200,219] | Escalonada en sur–norte |
| W | [24,45,199,219] | Interfaces verticales |

Por tanto, la notación abreviada `[24,44/45,199,219]` del informe no representa correctamente U y V. Las variables de superficie tienen otra dimensionalidad. Estas distinciones deben conservarse al interpretar o desescalonar campos en trabajos posteriores.

## 2. Fechas de nombres y tiempo efectivamente simulado

El TSV confirma **158 fechas únicas en nombres WRF episódicos de 2019–2020** y **144 fechas únicas de CHIMERE `_out`** de ese bloque. No prueba 158 o 144 días completos simulados. Deben distinguirse fechas nominales, número y separación de registros horarios, estados de cierre, archivos parciales y solapamientos entre episodios.

La muestra registra un WRF E01 con 24 instantes (00–23 h) y un cierre E11 con un solo instante (2020-08-03 00 h). El `_dep` representativo tiene cuatro registros temporales y el `_out` representativo 24; no son equivalentes por número de registros. La causa y generalización de las colas de cierre siguen siendo inferencias. La coincidencia de conjuntos de fechas por nombre no demuestra cobertura horaria ni continuidad en todos los archivos.

E03 y E04 comparten las fechas 2019-09-12 y 2019-09-13. Corresponden a rutas de episodios diferentes; no deben confundirse automáticamente con los espejos entre nodos ni sumarse como tiempo independiente sin una decisión científica. Los 33 archivos WRF del bloque 2024 corresponden a 32 fechas únicas por nombre; tampoco equivalen automáticamente a 32 días completos.

## 3. Memoria de las variables

La sección 8.2 estima aproximadamente 15 MB por variable float32 `[24,15,199,219]` y unos 2 GB para 144 variables. El cálculo correcto para ese caso es:

```text
24 × 15 × 199 × 219 × 4 = 62.756.640 bytes
62.756.640 / 2^20 = 59,8494 MiB ≈ 59,85 MiB
```

La muestra registra esa forma y tipo para NO2 y PM25, entre otras variables. Si las 144 variables tuvieran esa misma forma y tipo, el total hipotético sería 9.036.956.160 bytes (8,4163 GiB), antes de sobrecargas, coordenadas, máscaras, conversiones y copias temporales. **No es una estimación del dataset real:** sus variables tienen formas y tipos diferentes. El tamaño comprimido del archivo tampoco equivale al consumo de RAM. Una estimación real requiere sumar `producto(shape) × itemsize` de cada variable efectivamente cargada.

## 4. Transferencia Drive–Colab y posible caché

La sección 7 del original extrapola una copia pequeña a archivos de varios GiB. La sección 3 de `muestra_netcdf.txt` conserva **una** copia de 22.321.615 bytes en 0,1532 s, con rendimiento registrado de 145,71 MB/s. El informe menciona dos mediciones de aproximadamente 136–146 MB/s, pero la segunda no está conservada en esa salida y no puede corroborarse documentalmente.

Esta medición no establece rendimiento sostenido para archivos de varios GiB ni ancho de banda de red independiente de FUSE. La selección y descripción de la muestra preceden al benchmark en el script; la caché podría influir en la copia y las lecturas. **No se demostró su influencia ni se aisló una condición fría controlada.** Los MB/s lógicos de una variable y las relecturas locales no son equivalentes al caudal Drive–Colab. Los tiempos extrapolados del informe quedan como escenarios condicionales sin validación para archivos grandes.

## 5. Cronología de 20260923

La sección 4 llama «aparentemente futura/anómala» a `removed_start_manifest_20260923.txt`. El 23 de septiembre de 2026 precede al 10 de diciembre de 2026, fecha de la investigación. **La fecha por sí misma no es una anomalía cronológica.** Tampoco debe confundirse la fecha nominal de un producto científico de septiembre de 2024 con la fecha de procesamiento o modificación de un auxiliar. El significado y contenido del manifiesto no se verificaron nuevamente.

## 6. Duplicados candidatos y volumen agrupado

El recálculo confirma 50 grupos de igual nombre y tamaño, con 100 archivos afectados, y 50 grupos al ignorar el primer componente de ruta (nodo). Corresponden a E09 (8 pares), E11 (8) y E13 (34). Todas esas rutas agrupadas tienen tamaños coincidentes. El original ya advierte que no se calcularon hashes científicos: **nombre y tamaño no prueban identidad binaria**.

Las 880 rutas al omitir nodo suman 2.347.898.105.794 bytes tomando un representante por ruta (2,135401 TiB). Es una agregación nominal, no una deduplicación científica validada ni una medida demostrada de «volumen científico útil». Incluso archivos con nombres distintos y tamaños iguales requieren interpretación; el tamaño compartido no prueba ni descarta igualdad de contenido.

## 7. `_dep` sin registros y `.partial`

La muestra del `_dep` de 2024-09-01 registra `Times [0]` y ejes temporales de longitud cero, pese a tener estructura y 713.678 bytes. «Vacío» significa aquí sin registros temporales observados, no archivo de cero bytes. El TSV conserva además un `.partial` E12 de 1.394.155.717 bytes junto al archivo nominal del 2020-08-28 de 2.269.430.256 bytes.

Ambos se mantienen como **observaciones pendientes de verificación científica adicional**. El sufijo y el tamaño sugieren una transferencia incompleta, pero no prueban su causa ni la validez del archivo vecino. No se borró, reparó ni reclasificó ningún dato. Un uso científico posterior deberá decidir su tratamiento antes de incorporarlos a análisis.

## 8. Quince episodios: presencia frente a completitud

Las rutas inventariadas contienen E01–E15. Eso acredita la **presencia nominal de los quince episodios WRF**, sin demostrar integridad binaria, apertura correcta de todos los NetCDF, continuidad horaria o completitud temporal. El inventario incluye espejos, cierres y un parcial; las fechas compartidas de E03/E04 también impiden convertir la suma de fechas por episodio directamente en duración científica efectiva.

## 9. Respaldo 2019–2020 y material de septiembre de 2024

El proyecto llamado `paraguay_fire_2024` contiene aquí el respaldo episódico de **2019–2020**: 499 entradas, con 211 clasificadas como WRF y 144 por cada familia CHIMERE `_out`/`_dep`. La clasificación WRF incluye espejos y el `.partial`.

El proyecto `paraguay_fire_2024_sep2024` contiene material correspondiente a **septiembre de 2024**, además de WRF desde agosto: 430 entradas, con 33 WRF, 39 `_out`, 39 `_dep`, 38 `_aem`, 38 `_fem`, 76 `.nc-gas`, 76 `.nc-aer`, un `end.*.nc` y otros auxiliares. Esos auxiliares de 2024 **no demuestran disponibilidad equivalente en el respaldo 2019–2020**.

Además, las secciones 3.3 y 8.5 del informe niegan en términos generales la presencia de `namelist`/configuración WPS, pero el TSV incluye `compute-0-0/paraguay_fire_2024_sep2024/08_chimere_runs/WPS/namelist.wps` (1.109 bytes) y dos scripts `.sh`. Su presencia nominal no significa disponer de todos los insumos para reproducir una simulación. Su contenido científico no fue inspeccionado en esta revisión.

## 10. Recálculo del inventario

Se leyó exclusivamente el TSV local con `csv.DictReader(..., delimiter='\t')`, se convirtió `tamano_bytes` a enteros y se agregaron conteos y bytes por categoría. Las conversiones se hicieron **después** de sumar los bytes: GiB = bytes / 2^30, TiB = bytes / 2^40; MB decimal = bytes / 10^6. No se sumaron las columnas GiB previamente redondeadas ni se reclasificaron los originales.

Se comprobaron 930 filas de datos más cabecera, 12 campos por fila, 930 rutas completas distintas, tamaños no negativos y coherencia de las clasificaciones y fechas nominales con las funciones del script de inventario. Los totales exactos por tipo y nodo coinciden con `resumen_inventario.txt`; las cifras GiB del resumen corresponden a su redondeo a tres decimales.

El total es **2.459.817.056.784 bytes = 2.290,883154 GiB = 2,237191 TiB**. Las discrepancias de presentación del informe son:

- La fila conjunta `texto`, `.sh`, `configuracion`, `puntero_rclone_no_dato` suma 10 archivos y **10.778 bytes** (10,778 kB decimales; 10,525 KiB), frente a «~8,7 KB» en la sección 3.3.
- WRF suma **499,614524 GiB**, que redondea a **499,61 GiB** a dos decimales, frente a 499,62 en la tabla.
- La sección 8.1 escribe «2 135 TiB únicos»; la agrupación nominal da **2,135401 TiB**, no 2.135 TiB en notación de millares.
- `CHIMERE_out` representa aproximadamente **68,58 %** del volumen bruto (el «≈70 %» es una aproximación). Su volumen bruto de 1.571,180592 GiB equivale a **1,534356 TiB**; llamarlo volumen «útil» requiere la salvedad del punto 6.
- `WRF_wrfout=244` incluye el `.partial`: son **243 entradas sin ese sufijo y una parcial**, no 244 archivos WRF completos acreditados.

Las tablas siguientes conservan la clasificación del TSV y sus bytes exactos; los GiB se muestran a seis decimales. Ningún total implica validación de contenido científico.

## Evaluación del agente y límite de las conclusiones

Muse Ember 1.1 Free mostró resultados preliminares favorables en autonomía operativa, inventario automatizado, generación de scripts, documentación de evidencias y respeto aparente de las restricciones. Las salidas preservadas permiten reconstruir buena parte de su trabajo. Su precisión matemática y sus interpretaciones físicas requieren supervisión; esta investigación no está exhaustivamente validada y el desempeño observado no se extrapola a todas las tareas científicas.

La inspección estática de ambos scripts y su compilación en memoria verificaron sintaxis, sin ejecutar sus operaciones. El inventario usa metadatos; la muestra abre HDF5 con `r`, hace cortes y copia únicamente el `.nc-gas` mínimo a `/tmp`. No se observaron operaciones de escritura en la raíz científica. El tamaño de ese mínimo no está acotado por código: depende del conjunto disponible. La eliminación temporal ocurre en el flujo normal, sin un `finally` que garantice limpieza si falla el benchmark antes de retornar.

La descripción «corte máximo 5×5×1» debe matizarse: para una variable 4D el código toma `[1, hasta 5, hasta 5, hasta 5]`. El contraste xarray preservado corresponde solo al `.nc-gas` (84 variables de datos); la muestra HDF5 tiene siete archivos. No hay evidencia de un contraste xarray para los siete. Contar datasets HDF5 tampoco equivale siempre a contar variables de datos científicas.

La preservación documental y la publicación provisional son independientes de la consolidación y validación científica. Los datos originales permanecen intactos y el investigador conserva la responsabilidad sobre las interpretaciones y decisiones científicas. No se ejecutaron las propuestas de investigación posterior del informe.


## Tablas recalculadas del TSV

### Por nodo

| Categoría | Entradas | Bytes | GiB |
|---|---:|---:|---:|
| `cluster` | 147 | 539,090,734,517 | 502.067371 |
| `compute-0-0` | 782 | 1,920,726,322,230 | 1788.815784 |
| `pruebas` | 1 | 37 | 0.000000 |

### Por proyecto

| Categoría | Entradas | Bytes | GiB |
|---|---:|---:|---:|
| `(sin proyecto; pruebas)` | 1 | 37 | 0.000000 |
| `paraguay_fire_2024` | 499 | 2,088,562,364,943 | 1945.125279 |
| `paraguay_fire_2024_sep2024` | 430 | 371,254,691,804 | 345.757875 |

### Por tipo

| Categoría | Entradas | Bytes | GiB |
|---|---:|---:|---:|
| `CHIMERE_aem` | 38 | 48,019,897,448 | 44.722015 |
| `CHIMERE_dep` | 183 | 31,493,222,547 | 29.330349 |
| `CHIMERE_end_nc` | 1 | 18,010,770,452 | 16.773837 |
| `CHIMERE_fem` | 38 | 77,561,499,614 | 72.234776 |
| `CHIMERE_nc-aer` | 76 | 51,952,120,227 | 48.384182 |
| `CHIMERE_nc-gas` | 76 | 9,280,196,679 | 8.642857 |
| `CHIMERE_out` | 183 | 1,687,042,314,335 | 1571.180592 |
| `WRF_wrfout` | 244 | 536,457,010,626 | 499.614524 |
| `configuracion` | 1 | 1,109 | 0.000001 |
| `lista_texto` | 81 | 14,078 | 0.000013 |
| `otro/.sh` | 2 | 5,840 | 0.000005 |
| `puntero_rclone_no_dato` | 5 | 214 | 0.000000 |
| `texto` | 2 | 3,615 | 0.000003 |

### Presencia de episodios WRF 2019–2020

Rutas al omitir nodo; el parcial permanece incluido. Las fechas son nominales.

| Episodio | Rutas sin nodo | Fechas únicas por nombre |
|---|---:|---:|
| E01 | 8 | 8 |
| E02 | 11 | 11 |
| E03 | 8 | 8 |
| E04 | 9 | 9 |
| E05 | 8 | 8 |
| E06 | 8 | 8 |
| E07 | 8 | 8 |
| E08 | 8 | 8 |
| E09 | 8 | 8 |
| E10 | 18 | 18 |
| E11 | 8 | 8 |
| E12 | 9 | 8 |
| E13 | 34 | 34 |
| E14 | 8 | 8 |
| E15 | 8 | 8 |
