# Dictamen independiente final de §4.5.3

20 de diciembre de 2026. Adjudicación de AUDITORIA_DSH_4_5_3.md frente a los documentos y archivos locales. Veredicto: **CONSOLIDACIÓN PROVISIONAL LISTA**. La incorporación definitiva requiere revisión del investigador y los cotejos pendientes indicados en la consolidación.

## 1. Integridad, alcance y fuentes

- `PROPUESTA_4_5_3.md`: SHA-256 `599a6a1696591bea25ed254156b1f6b541177169526e332940f5bfa2d1cb0261`, coincide con el esperado.
- `AUDITORIA_DSH_4_5_3.md`: SHA-256 `fdfaec945ada9d01f37d7d967220bdc5404b70d02a81c45c0a6ddfca3898d628`.
- Base de memoria: `9cd8028`, §§4.5.1–4.5.2, `ESTADO_TESIS.md`. Se consultaron `PROPUESTA_4_5_2.md`, `CONSOLIDACION_4_5_2.md` como continuidad editorial.
- Evidencia primaria de respaldo: `/tmp/wrf_audit/cfg/compute-0-0/paraguay_fire_2024_sep2024/` (P24a y P24b, dos scripts autogenerados de `08_chimere_runs`, manifiesto RSM, WPS y 81 listas); índice IDC `/tmp/wrf_audit/indice_directo_compute-0-0.txt` (782 entradas); índices cluster (147) y pruebas (1). Metadatos de archivos de simulación exclusivamente, sin lectura de NetCDF. PIPE = `/home/dbaez/chimere-analysys/PIPELINE_CIENTIFICO_WRF_CHIMERE.md`, especialmente §§4.1, 8–13, 15 y 19. ARGENCON = `/home/dbaez/Descargas/ARGENCON_2026/argencon_2026_final.pdf`, §III.A–B, cotejado directamente con extracción de texto del PDF. Es una fuente primaria de los autores de la campaña de 2024 sobre la metodología declarada, distinta del respaldo de la ejecución por ventana.

## 2. Adjudicación

| ID | Severidad dsh | Resolución Codex | Severidad final | Evidencia literal verificada | Cambio aplicado en consolidación |
|---|---|---|---|---|---|
| H-01 | CRÍTICO | DESESTIMADO | Ninguna en propuesta | IDC l. 370: `725640;paraguay_fire_2024_sep2024/08_chimere_runs/chim_paraguay_fnl_cams_gfas_2024090400_24_dep.nc;2026-06-06 19:40:13`. Es 04/09. No hay `2024090300_24_dep.nc`. Las únicas siete rutas con `2024090300_24` son IBC y rclonelink (detalle §3). | Se conserva ausencia de out/dep/aem/fem/start para 03/09 en los índices y manifiesto, con precisión de alcance. |
| H-02 | MAYOR | PROCEDE | MAYOR | 39 `_out.nc`: 27 `_24`, 2 de 1 y 336 h, 10 segmentos restantes. | Corregir descomposición. |
| H-03 | MAYOR | PROCEDE | MAYOR | `2500_24` y `2518_6`: intervalo nominal común 18–24 UTC. Tamaños 2681744855 y 732105239 B. | Distinguir duración nominal de cobertura efectiva; retirar 18–22. |
| H-04 | MAYOR | PARCIAL | MAYOR | §4.5.1 Tabla 4.4 fin exclusivo 01/10 00:00, nota mes completo descrito en ARGENCON. `3000_23` y `3021_2` nominalmente terminan 30/09 23:00. | Registrar diferencia de 1 h en cobertura nominal disponible y verificar cierre real. No declarar un hueco efectivo ni corregir ahora tabla. |
| H-05 | MAYOR | PROCEDE | MAYOR | PIPE §§12.1 y 13: `resusp=1`, resuspensión PPM; búsqueda literal sin distinción de mayúsculas en el texto completo: cero coincidencias de `Loosmore`. | Retirar epónimo de matriz y prosa; conservar activación. |
| H-06 | MAYOR | PARCIAL | MAYOR | P24a/b rutas `EMI_2024`, `emifires/PARAGUAY-CAMS`; ARGENCON §III.A dice expresamente `Monthly CAMS-GLOB-ANT v6.2` y `Daily CAMS GFAS v1.2`, ambos 0,1°, procesados con emiSURF y emiFIRES-CAMS v2023r2. PIPE §§8–9 confirma histórico. | Conservar versiones como metodología declarada en 2024, distinguir cotejo de insumos reales y año base pendiente. Se desestima que solo se conozcan versiones históricas. |
| H-07 | MAYOR | PARCIAL | MAYOR | ARGENCON §III.A: `applied an hourly diurnal profile`; §III.B describe EMISf y flujos horarios CO. PIPE §9.2 acredita perfil gaussiano histórico; P24a/b sin parámetros de emiFIRES. | Conservar modulación horaria declarada en 2024; forma y parámetros exactos pendientes. |
| H-08 | MAYOR | PARCIAL | MAYOR | ARGENCON §III.A: `chemical initialization at 00:00 UTC on September 1`; listas INI del 01/09 vacías y sin pares iniciales identificados. El artículo no identifica método de interpolación inicial utilizado en esa hora. | Separar fecha publicada del método de arranque. Limitar procedimiento de interpolación inicial acreditado al histórico. |
| H-09 | MAYOR | PROCEDE | MAYOR | 43 INI: cuatro vacías; 39 rutas de end, diez autorreferencias. `3000_24` apunta a `end.2024092900_24_...nc`, no presente en IDC. Solo un end real y cinco registros rclonelink. | No afirmar continuidad efectiva de todo 2024. Distinguir técnica de restart histórica, referencias de listas y cadena no recuperada. |
| H-10 | MENOR | PROCEDE | MENOR | `0100_1` y `_336` con out 868950 y 2051131128 B; start 871266 y 871268 B. Sin logs de terminación. | Denominar intentos iniciales con tamaños heterogéneos, sin afirmar aborto ni duración efectiva. |
| H-11 | MENOR | PROCEDE | MENOR | 38 INI gas: 84462254–84462255 B cada uno; total 3209565686. 38 aerosol: 471805429–471805430 B cada uno; total 17928606336. | Hacer explícitos tamaños por archivo y totales. |
| H-12 | MENOR | PROCEDE | MENOR | Ambos parfiles `soatyp='med'`; PIPE §12.1 acredita SOA med, sin especificar oxidación de un paso. | Retirar «de un paso». |
| H-13 | MENOR | PARCIAL | MENOR | IDC P24b 2026-06-15 20:01:16; último out anterior 17:36:27, siguiente `3021_2` 20:41:39. P24a 2026-06-11 14:04:35. Son mtime, naturaleza de creación/edición/copia no acreditada. | Registrar orden temporal observado y compatibilidad de tramo final; no atribuir uso exclusivo, ni siquiera por mera precedencia documental. |
| H-14 | MENOR | PARCIAL | MENOR | `0400_24` 488400287 vs `0404_20` 2438039903; `0500_24` 244695335 vs `0502_22` 2681744855; `0600_24` y `0612_12` ambos 1463220095; `1900_24` 732105239 vs `1906_18` 2194334951; `2500_24` 2681744855 vs `2518_6` 732105239. Solo 06/09 igual tamaño en el mismo par. | Registrar tamaños y segmentación nominal, sin identificar duración, truncamiento o igualdad binaria mediante tamaño. |
| WPS (colateral) | Sin asignación | PROCEDE | MAYOR | `truelat1=-23.5`, `truelat2=-23.5` en ventana final 2024 frente a −15/−30 de PIPE §4.1 y §4.5.1. | Reapertura formal diferida y acotada de §4.5.1 para resolver proyección al recuperar nodos; sin editar hoy. |

**Conteo H-01–H-14:** 7 PROCEDE, 6 PARCIAL, 1 DESESTIMADO. **Incluido WPS:** 8 PROCEDE, 6 PARCIAL, 1 DESESTIMADO. La categoría PARCIAL acepta la corrección necesaria y delimita la parte de la interpretación del auditor que no queda acreditada.

## 3. Comprobación especial de ventanas y archivos

### 2024090300_24

Búsqueda exacta del identificador en las 782 líneas de IDC: siete coincidencias. En `paraguay_fire_2024_sep2024/08_chimere_runs/` no figuran `chim_paraguay_fnl_cams_gfas_2024090300_24_out.nc`, `_dep.nc`, `_aem.nc`, `_fem.nc` ni `_start.nc` (tamaño no disponible); tampoco start en RSM. La fila l. 370 corresponde inequívocamente al 04/09. Rótulos de IBC, todos con sufijo `_paraguay_fnl_cams_gfas_PARAGUAY`:

| Archivo (identificador 2024090300_24) | Bytes | Línea IDC |
|---|---:|---:|
| `BOUN_CONCS....nc-aer` | 1011260317 | 733 |
| `INI_CONCS....nc-aer` | 471805430 | 734 |
| `BOUN_CONCS....list` | 262 | 735 |
| `BOUN_CONCS....nc-gas` | 180358770 | 736 |
| `INI_CONCS....nc-gas` | 84462255 | 737 |
| `INI_CONCS....list` | 106 | 738 |
| `end.2024090300_24_paraguay_fnl_cams_gfas.nc.rclonelink` | 42 | 371 |

INI lista el `end.2024090200_24_paraguay_fnl_cams_gfas.nc`; BOUN declara dos rutas propias .nc-gas y .nc-aer. El rclonelink es un registro de enlace, no el estado químico. `0320_4` tiene out 488400287 B y dep 84751164 B. La ausencia en respaldo no acredita inexistencia en nodo ni hueco real en la serie evaluada.

### Descomposición exacta

IDC contiene 430 rutas bajo `paraguay_fire_2024_sep2024` (33 WRF, 396 corrida, 1 RSM). 39 out y 39 dep con el mismo conjunto de identificadores; 38 aem y 38 fem (falta en `0100_1`); cero bem/dem. 27 etiquetas _24, de las cuales 22 tienen tamaño out 2925449823 B y cinco tamaños menores (04, 05, 06, 19 y 25). Diez ventanas no _24 que no son intentos iniciales: `0320_4`, `0404_20`, `0502_22`, `0612_12`, `1906_18`, `2518_6`, `2700_18`, `2718_6`, `3000_23`, `3021_2`. Dos intentos iniciales `0100_1`, `0100_336`. No hay out _24 de 03, 27 o 30/09. Las 39 dep: 27 × 84759136 B, 6 × 725640 B, 4 × 84751164 B, 1 × 713678 B y 1 × 713680 B. La tabla de auditoría incluyó indebidamente una fila 0300_24 además de las 39 ventanas.

Cálculo por etiquetas exclusivamente, con intervalos semiabiertos de inicio a inicio+h, sin suponer que los archivos contengan todos los tiempos: 27×24 + (4+20+22+12+18+6+18+6+23+2) = 779 horas nominales de 37 ventanas. Unión 699 h, 619 con una ventana y 80 con dos. Solapamientos: 04/09 04–24 (20 h), 05/09 02–24 (22), 06/09 12–24 (12), 19/09 06–24 (18), 25/09 18–24 (6), 30/09 21–23 (2). El 27/09 los segmentos 00–18 y 18–24 son contiguos; la lista `2700_24` carece de out. Quedan sin etiqueta ordinaria 03/09 00–20 y 30/09 23–24. Incluyendo ambas pruebas se suman 337 h nominales (1116 h agregadas); unión 719 h, 377 con una ventana, 287 con dos y 55 con tres. La etiqueta _336 cubre nominalmente incluso 03/09, pero su tamaño no acredita cobertura real. Por eso no se puede declarar un hueco real de 20 h. No se abrieron NetCDF. Medianas out en IDC: histórico n=113, 11102944474 B; 2024 n=39, 2925449823 B. La diferencia no identifica causa ni eficacia de almacenamiento.

### Inicialización y reinicios

43 INI: 4 vacías (0100_1, _24, _336, _360), 35 de 106 B y 4 de 105 B. Ninguna BOUN lista del 01/09. Las 39 no vacías contienen una ruta end. Diez mencionan su propio identificador (0320_4, 0404_20, 0502_22, 0612_12, 1906_18, 2518_6, 2700_18, 2718_6, 3000_23, 3021_2). 38 BOUN listas, 34 de 262 B, 4 de 260 B; cada una declara dos archivos propios. IDC: 38 BOUN gas (6070630993 B total) y 38 aer (34023513891 B); 38 INI gas y 38 aer con tamaños detallados en H-11. Un end real (`3000_23`, 18010770452 B) y cinco rclonelink (0300_24, 0400_24, 0500_24, 0502_22, 0612_12). No se conocen destinos de los enlaces. La lista `3000_24` alude a `end.2024092900_24` ausente del índice, como varias otras referencias. Los 29 restantes nombres no autorreferenciales no bastan para certificar consumo del estado anterior.

RSM: 39 entradas, 36 de 122789202 B, `3021_2` de 239770925 B, `0100_1` de 871266 y `0100_336` de 871268 B. Su conjunto de identificadores coincide con los out disponibles. Registra nombres, tamaños y fechas de start retirados; no acredita contenido, procedencia de IC ni continuidad de estado. La ausencia de referencias en listas vacías informa sobre el respaldo conservado, no demuestra que se omitiera la inicialización física. ARGENCON acredita la fecha declarada de inicialización, no el argumento de arranque ni archivo consumido. Los dos parfiles de 108 líneas coinciden en 101; difieren línea 1 origen, 11 nproc_chimere 18/24, 13 nproc_xios 2/4, 20 nsconcs 6/2, 21 nsdepos 24/2, 22 accurmet low/full, 40 meteo_DIR normal/safe. No hay diferencia en claves químicas entre ellos; no es una prueba de atribución a todos los bloques.

## 4. Colateral WPS

| Clave | Literal WPS (2024) | §4.5.1 y PIPE §4.1 histórico |
|---|---|---|
| map_proj | 'lambert' | Lambert |
| ref_lat | -23.5 | −23,5 |
| ref_lon | -58.5 | −58,5 |
| stand_lon | -58.5 | PIPE −58,5; §4.5.1 no lo explicita |
| truelat1 | -23.5 | −15 |
| truelat2 | -23.5 | −30 |
| dx, dy | 9000, 9000 | 9000 m |
| e_we | 220, 220, 220 | 220 (dominio activo) |
| e_sn | 200, 200, 200 | 200 (dominio activo) |
| max_dom | 1 | dominio único |
| start_date / end_date | 2024-09-30_21:00:00 / 2024-09-30_23:00:00 | mes declarado |

La configuración de los paralelos estándar puede modificar geometría y coordenadas de celdas aun con igual centro, resolución y dimensiones. El archivo local tiene mtime 2026-06-15 20:01:02, próximo a P24b, pero no acredita ejecución efectiva de geogrid ni campos de toda la campaña. **Se dispone la reapertura formal diferida de §4.5.1**, limitada a la verificación de proyección, correspondencia de mallas y cierre temporal cuando ambos nodos sean accesibles. Si los artefactos ejecutados prueban la configuración publicada, se cerrará sin cambio textual; si acreditan otra, se corregirá el alcance de la configuración común. §4.5.2 no declara paralelos estándar y permanece aprobada, con sus cotejos de interfaz pendientes. No se atribuye una geometría diferente a toda la campaña.

## 5. Veredicto

**CONSOLIDACIÓN PROVISIONAL LISTA**. Se corrigen atribuciones, cuantificaciones y alcance de la evidencia. Las diferencias químicas acreditadas entre configuraciones históricas representativas y ambos parfiles de 2024 merecen exposición científica. Las versiones de inventarios y modulación horaria declaradas por ARGENCON se conservan con atribución precisa. Antes de una incorporación definitiva deberán revisarse los límites de evidencia con el investigador. La consolidación contiene la lista cerrada de cotejos pendientes; ninguna inferencia sustituye los archivos de ejecución ausentes.
