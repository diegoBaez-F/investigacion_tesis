# Auditoría acotada de adquisición FNL para WRF

## Alcance y conclusión

Esta auditoría cubre únicamente la adquisición de los GDAS/FNL usados por la rama WPS/WRF de producción. No se ejecutaron descargas, WPS ni WRF. La evidencia principal son los GRIB2 preservados, los manifests, los logs de `wget`, los dos scripts de adquisición y los logs WPS/WRF ya auditados.

La adquisición real fue una descarga directa, sin autenticación registrada, desde el archivo NCAR Research Data Archive (RDA; actualmente presentado como GDEX), dataset **ds083.3**, usando su identificador de almacenamiento **`d083003`**. Se descargaron análisis globales GDAS/FNL de 0.25 grados, `f00`, a 00, 06, 12 y 18 UTC.

ERA5 aparece en una rama separada de prueba y no forma parte de esta cadena canónica.

## 1. Archivos FNL RAW preservados

Directorio raíz:

`03_data_raw/fnl_ds083_3/`

Organización y nombre:

```text
03_data_raw/fnl_ds083_3/YYYY/YYYYMMDD/
└── gdas1.fnl0p25.YYYYMMDDHH.f00.grib2
```

Inventario verificado:

| Propiedad | Resultado |
|---|---|
| Intervalo | `2024-08-30 00 UTC` a `2024-10-01 18 UTC`, inclusivo |
| Fechas civiles | 33 |
| Horas por fecha | `00`, `06`, `12`, `18` UTC |
| Archivos | 132, sin huecos ni nombres duplicados |
| Formato | GRIB edición 2 |
| Tamaño mínimo | 447,910,925 bytes |
| Tamaño máximo | 484,837,931 bytes |
| Tamaño total | 62,413,219,897 bytes (58.127 GiB) |
| Primer archivo | `2024/20240830/gdas1.fnl0p25.2024083000.f00.grib2`, 479,177,786 bytes |
| Último archivo | `2024/20241001/gdas1.fnl0p25.2024100118.f00.grib2`, 461,791,925 bytes |

Una inspección GRIB con ecCodes del archivo `2024092900` confirma:

- `gridType=regular_ll`;
- `Ni=1440`, `Nj=721`;
- latitud de 90 N a 90 S;
- longitud de 0 a 359.75 E;
- incrementos de 0.25 grados en ambas direcciones;
- `dataDate=20240929`, `dataTime=0000`, `stepType=instant`, `stepRange=0`.

Por tanto, son archivos **globales completos**, no recortes regionales para Paraguay o Sudamérica. `f00` representa el análisis a la hora indicada, no un pronóstico con plazo positivo.

## 2. Mecanismo histórico de adquisición

Se encontraron dos scripts que explican los dos lotes exitosos:

1. `01_scripts/acquisition_fnl_ds083_3/download_fnl_ds083_3_paraguay_20240830_20240916.sh`
2. `01_scripts/acquisition_fnl_ds083_3/download_fnl_ds083_3_paraguay_20240917_20241001.sh`

No se encontró, dentro de `01_scripts` y la documentación/logs examinados, un downloader Python, `curl`, `rda-download`, una lista externa de URLs ni otro mecanismo exitoso para estos archivos.

El algoritmo real de ambos scripts es:

```text
para cada día inclusivo entre di y de
  para HH en 00 06 12 18
    construir nombre y URL
    si el archivo final existe y no está vacío: omitir
    borrar un .part previo
    wget -c --tries=10 --timeout=60 --waitretry=20 URL -O archivo.part
    si .part no está vacío: mv archivo.part archivo_final
    registrar archivo final en MANIFEST; registrar URL fallida en FAILED
```

La iteración de fechas usa GNU `date -u -d`. Los scripts crean directorios por fecha y usan un `.part`, pero su validación final sólo comprueba archivo no vacío y cantidad de archivos; no valida internamente GRIB, timestamp, grid ni variables.

### Evidencia de los intentos

| Log | Resultado |
|---|---|
| `02_logs/fnl/download_fnl_ds083_3_20240830_20240916.log` | Intento inicial fallido contra `https://data.rda.ucar.edu/ds083.3`; respuesta HTTP 404. No produjo el conjunto final. |
| `02_logs/fnl/download_fnl_ds083_3_20240830_20240916_d083003.log` | Lote exitoso de 72 archivos, `2024-08-30 00` a `2024-09-16 18`. |
| `02_logs/fnl/download_fnl_ds083_3_20240917_20241001.log` | Lote exitoso de 60 archivos, `2024-09-17 00` a `2024-10-01 18`. |

Manifests asociados:

- `03_data_raw/fnl_ds083_3/MANIFEST_fnl_ds083_3_20240830_20240916.txt`: 72 rutas;
- `03_data_raw/fnl_ds083_3/MANIFEST_fnl_ds083_3_20240917_20241001.txt`: 60 rutas.

Los dos archivos `FAILED_*` correspondientes están vacíos. Las 132 rutas de los manifests existen, tienen tamaño mayor que cero y coinciden exactamente con los 132 FNL presentes: no hay FNL adicionales fuera de los manifests.

Nota forense: el script del primer lote tiene `mtime` posterior al log fallido y anterior al log exitoso. Esto es coherente con la corrección histórica de `/ds083.3` a `/d083003`; el log exitoso demuestra cuál fue el endpoint efectivo.

### Debilidad de la validación histórica

`n_ok` cuenta todos los FNL bajo el directorio raíz, no sólo la ventana del script. En el segundo lote el log muestra `Expected files: 60` y `Existing files: 132`; por ello, su comparación `n_ok < n_expected` podía ocultar un hueco del segundo lote. Esta auditoría no depende de esa comprobación: comparó individualmente manifest y archivos y confirmó las 60 entradas del lote.

## 3. Fuente, endpoint y autenticación

| Elemento | Evidencia recuperada |
|---|---|
| Producto | NCEP GDAS/FNL 0.25 Degree Global Tropospheric Analyses and Forecast Grids |
| Productor | NCEP/NOAA |
| Archivo/proveedor usado | NCAR Research Data Archive (RDA; hoy GDEX) |
| Dataset | `ds083.3` |
| Identificador de ruta | `d083003` |
| Endpoint histórico exitoso | `https://data.rda.ucar.edu/d083003` |
| Patrón completo | `https://data.rda.ucar.edu/d083003/YYYY/YYYYMM/gdas1.fnl0p25.YYYYMMDDHH.f00.grib2` |
| Cliente | `wget` |
| Autenticación histórica | Ninguna en scripts o comandos; los logs registran HTTP 200 sin cookie, token, usuario ni cabecera de autorización explícita |

No se muestran ni se encontraron credenciales asociadas a esta descarga. Esto describe la ejecución preservada; no garantiza que todas las interfaces actuales del proveedor mantengan idéntica política de acceso.

La ficha oficial de [NCAR RDA para ds083.3](https://rda.ucar.edu/news/ds0833-gdasfnl-025-degree-global-grids/) confirma el producto global de 0.25 grados, GRIB2 y el patrón de los análisis `gdas1.fnl0p25.YYYYMMDDHH.f00.grib2`. Es importante no confundir el identificador legible `ds083.3` con la ruta efectiva `d083003`: el primero dio 404 cuando se usó literalmente como directorio HTTP.

## 4. Ventana meteorológica requerida

En esta cadena, `interval_seconds=21600` en WRF coincide exactamente con un FNL cada seis horas. Para una corrida WRF con inicio `A` y fin `B`, ambos alineados a una hora sinóptica 00/06/12/18 UTC, el conjunto observado es:

```text
FNL(A), FNL(A+6 h), ..., FNL(B)
N = (B-A)/6 h + 1
```

- No se observó necesidad técnica de un FNL anterior a `A` cuando `A` dispone de un análisis `f00`.
- No se observó necesidad de `FNL(B+6 h)`: el análisis de `B` está incluido y basta para cerrar la frontera en `B`.
- Una ventana anterior a la fecha de interés puede ser necesaria por decisión de spin-up, no por una exigencia adicional del patrón WPS.
- Para reproducir exactamente un estado obtenido tras un spin-up, `A` debe ser el comienzo real de ese spin-up, no sólo el comienzo del episodio CHIMERE.

La campaña se dividió en:

1. WPS/WRF inicial: `2024-08-30 00` a `2024-09-16 18`, 72 FNL.
2. WPS/WRF de extensión: `2024-09-16 18` a `2024-10-01 18`, 61 tiempos. Reutiliza el FNL de `2024-09-16 18` del primer lote y añade los 60 del segundo.

Por ello hay 132 archivos físicos únicos, aunque las dos ejecuciones WPS procesaron 72 + 61 = 133 referencias temporales debido al punto de solapamiento/restart.

Para una corrida no alineada a las horas sinópticas, la evidencia preservada no define una receta efectiva; no debe inventarse una regla de redondeo sin probarla después con WPS/`real.exe`.

## 5. Interpretación de los 132 FNL de 2024

Los 132 archivos surgen de 33 días inclusivos por cuatro ciclos diarios:

```text
2024-08-30 00 ... 2024-10-01 18
33 días × 4 = 132 archivos
```

Todos fueron utilizados en alguna de las dos fases WPS/WRF reales. No hay archivos extra en el directorio RAW.

Para la corrida CHIMERE canónica `2024092900 → 2024093000`, los `wrfout` proceden de la trayectoria WRF que comenzó el 30 de agosto, llegó al restart del 16 de septiembre y se extendió hasta el 1 de octubre. En consecuencia:

- para reproducir el mismo estado meteorológico, los FNL anteriores al 29 de septiembre no son prescindibles: alimentaron el spin-up y el restart;
- los siete FNL posteriores a `2024-09-30 00` (`09-30 06` a `10-01 18`) sí fueron usados por la extensión WRF real, aunque no serían necesarios si una ejecución nueva se detuviera exactamente en `2024-09-30 00` y no se pretendiera reproducir el resto de la extensión.

El comentario del primer script sobre “one extra end boundary day” documenta una elección de campaña; los logs no demuestran que WPS exija siempre un día completo posterior al final solicitado.

## 6. Disponibilidad para 2019–2020

**Sí, el mismo dataset contiene 2019 y 2020.** El [catálogo oficial actual de `d083003`](https://thredds.rda.ucar.edu/thredds/catalog/files/g/d083003/catalog.html) expone directorios anuales para ambos años, y el catálogo de [enero de 2020](https://thredds.rda.ucar.edu/thredds/catalog/files/g/d083003/2020/202001/catalog.html) muestra los mismos archivos `gdas1.fnl0p25.YYYYMMDDHH.f00.grib2`.

No se hizo ninguna solicitud de datos. La compatibilidad comprobada es de producto, archivo, frecuencia, resolución y años disponibles. Antes de automatizar una descarga futura conviene validar de forma controlada si el endpoint HTTP histórico sigue aceptando acceso directo anónimo o si el proveedor exige ahora autenticación mediante otra interfaz; esa comprobación operacional queda fuera de esta auditoría.

## 7. ERA5: rama de prueba, no pipeline canónico

ERA5 aparece en:

- `01_scripts/acquisition_era5_official/` y `01_scripts/30_probe_era5_pressure.py`;
- `03_data_raw/era5/`;
- `02_logs/era5/`, otros logs de scripts oficiales y el log del probe;
- `05_domain/WPS_ERA5_TEST/`, con pruebas `ungrib`/`metgrid`.

No aparece como fuente de los `wrfout` canónicos. La producción preservada usa `WRF_FNL_FULL`/`WRF_FNL_FULL_CHIMERE_SAFE_2024092419`, y sus fases WPS enlazan los FNL descritos aquí. ERA5 debe conservarse clasificado como rama de prueba y no mezclarse con la adquisición canónica FNL.

## 8. Hardcodes y parametrización futura

### Hardcodes reales

| Hardcode | Situación |
|---|---|
| `di` / `de` | Dos ventanas 2024 escritas dentro de scripts separados |
| `list_hour="00 06 12 18"` | Frecuencia fija del producto |
| `url_base` | `https://data.rda.ucar.edu/d083003` fijo |
| Nombre del producto | `gdas1.fnl0p25.*.f00.grib2` fijo |
| `project_dir` | Ruta absoluta al proyecto Paraguay 2024 |
| Directorio/log/manifest | Derivados de esa ruta y de las fechas hardcodeadas |
| Reintentos | 10 intentos, timeout 60 s, espera 20 s, fijos |
| Autenticación | No implementada |
| Validación | Archivo no vacío y conteo global del directorio; no acotado a la ventana |
| Dependencia shell | Bash, GNU `date`, `wget`, `find`, `wc`, `mv` |

### Qué habría que parametrizar después

Sin implementar todavía un downloader, una automatización por episodio necesitaría como mínimo:

1. inicio y fin reales de WRF, incluidos spin-up y cualquier extensión;
2. directorio raíz de salida y ubicación de logs/manifests;
3. dataset/endpoint y patrón de nombre como configuración explícita;
4. estrategia de autenticación sólo si el servicio vigente la requiere;
5. generación única de la serie inclusiva de horas 00/06/12/18 y reutilización del punto de restart;
6. validación por ventana exacta, no por conteo global;
7. controles de GRIB2, timestamp, ciclo `f00`, grid global 0.25 grados e integridad antes de exponer los archivos a WPS;
8. separación explícita entre la ventana técnica WRF y los márgenes científicos de spin-up/post-episodio.

No es necesario cambiar el dominio científico WRF para adquirir 2019–2020: los FNL son globales y el recorte/interpolación al dominio ocurre posteriormente en WPS. Lo que debe variar son las fechas, las rutas operativas y, si cambió el acceso del proveedor, su mecanismo de autenticación.

## Clasificación final de los componentes

| Componente | Clasificación |
|---|---|
| Dataset ds083.3, análisis `f00` globales 0.25 grados cada 6 h | REUTILIZABLE tal cual para 2019–2020 |
| Patrón de URL/nombre `d083003/YYYY/YYYYMM/...` | REUTILIZABLE con verificación del acceso vigente |
| Bucle diario y lista 00/06/12/18 | REUTILIZABLE con parametrización |
| Fechas, ruta absoluta y scripts separados por lote | HARDCODEADO 2024 |
| Conteo final sobre todo el árbol RAW | REUTILIZABLE sólo tras corregir/parametrizar su alcance |
| Endpoint fallido `/ds083.3` | OBSOLETO/INCORRECTO |
| Requisito actual de autenticación para descarga directa | INCIERTO; no se probó por restricción de esta auditoría |
| Rama ERA5 | PRUEBA, fuera del pipeline canónico |
