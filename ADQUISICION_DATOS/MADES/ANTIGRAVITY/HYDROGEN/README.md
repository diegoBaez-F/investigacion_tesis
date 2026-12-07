# Herramienta de Adquisición Controlada de Datos del MADES

Herramienta CLI autónoma en Python (`mades_download.py`) para consultar metadatos, planificar, descargar de forma reanudable, inspeccionar y verificar series observacionales crudas de la API v1 del MADES (`https://calidadaire.mades.gov.py/api/v1`) directamente desde la terminal, sin dependencia de agentes de IA.

## 1. Entregables en este directorio

- `mades_download.py`: script CLI principal ejecutable.
- `test_mades_download.py`: suite de pruebas unitarias y de integración local (`unittest` + servidor HTTP simulado).
- `README.md`: documentación operativa, análisis de infraestructura y resultados de verificación.
- `SHA256SUMS.txt`: sumas de verificación SHA-256 de los entregables.

Entorno Python verificado: `/home/dbaez/env/miniconda3/envs/env_asu/bin/python` (`pandas 2.3.3`, `pyarrow 18.1.0`, `requests 2.32.5`).

---

## 2. Análisis de IP vs. DNS y seguridad TLS

En el descargador histórico `download_mades_pm10.py` se utilizaba la URL `https://181.1.153.109/api/v1` con cabecera `Host: calidadaire.mades.gov.py` y `verify=False`, desactivando la validación del certificado TLS.

La verificación actual muestra que el dominio oficial `calidadaire.mades.gov.py` resuelve por DNS directamente a la misma IP (`181.1.153.109`). Por ello:

1. `mades_download.py` apunta por defecto a `https://calidadaire.mades.gov.py/api/v1` y mantiene **`verify=True` siempre activo**.
2. Si ocurriera una caída temporal de DNS, nunca debe desactivarse TLS. Se documentan e implementan dos alternativas seguras:
   - **Resolución local del sistema (`/etc/hosts`)**: asociar `181.1.153.109 calidadaire.mades.gov.py` manteniendo la URL oficial.
   - **Bandera `--resolve-ip 181.1.153.109`**: usa `PinnedSNIAdapter` para conectar a esa IP enviando SNI `calidadaire.mades.gov.py` y validando el certificado contra dicho nombre de dominio.

### Manejo de credenciales (`MADES_API_KEY`)

- La clave **nunca** se pasa como argumento visible en la línea de comandos ni se almacena en código, archivos de estado (`state.json`) o planes (`plan.json`).
- Se lee desde la variable de entorno `MADES_API_KEY` (o la indicada con `--key-env`) o, en su defecto, mediante entrada oculta (`getpass`) en terminal interactiva.
- Cualquier aparición accidental de la clave en mensajes de error o cabeceras HTTP se sustituye por `[REDACTED]` mediante `SecretRedactor`.

---

## 3. Control de frecuencia, paginación y preservación cruda

- **Control de frecuencia**: `per_page=100`, pausa base `--delay 1.1` s entre páginas, pausa adicional `--pause-seconds 10.0` cada `--pause-every 50` páginas, `--station-pause 3.0` s entre estaciones, limitador de ventana móvil `--max-requests-per-min 55` (por debajo del límite oficial de `60 req/min`), espera automática ante HTTP `429`/`Retry-After` y reintentos acotados (`--max-retries 8`) distinguiendo errores transitorios de permanentes.
- **Paginación por cursor**: `links.next` en la API del MADES omite los filtros originales; `mades_download.py` extrae `cursor` y reenvía explícitamente `parameter_name`, `date_from`, `date_to`, `per_page` y `cursor` en cada página.
- **Reanudación sin archivos truncados**: cada página se guarda comprimida atómicamente (`pages/page_XXXXX.json.gz`) actualizando `state.json` con `next_cursor`. El archivo `.parquet` final solo se genera atómicamente al completarse toda la ventana.
- **Preservación íntegra**: no se interpola, no se convierten unidades, no se eliminan valores nulos ni filas duplicadas (`dropna`/`drop_duplicates` deshabilitados), y se conserva el texto original `date_time_raw` junto con `date_time` y todos los campos devueltos por la API.

---

## 4. Reconocimiento de los 200 Parquet históricos y almacenamiento propuesto

Al planificar o consultar el estado, la herramienta inspecciona en modo solo lectura los dos árboles históricos conocidos:

- `/home/dbaez/tesis/data/mades/raw/{station_id}/{param}_{year}.parquet` (194 archivos anuales).
- `/home/dbaez/pm25_ml_experiment/01_data_raw/mades/pm10/station_{id:02d}/pm10_{year}_{month:02d}.parquet` (6 archivos mensuales de PM10).

Cada ventana se clasifica de forma conservadora:

- `cubierto_local_completo`: año cerrado con extremos dentro de los 7 días de inicio/fin de año y $\ge 300$ días distintos, o mes cerrado con extremos dentro de los 3 días de inicio/fin y $\ge 20$ días distintos. Se omite por defecto en `download` (requiere `--include-covered` para re-descargar).
- `cubierto_local_parcial_o_incierto`: archivos truncados, meses/años en curso o series parciales (por ejemplo, los archivos de diciembre de 2025). Se señalan explícitamente y requieren `--include-partial` para descargarse.
- `pendiente` / `en_progreso` / `completado_v2`: según el estado en `--data-dir`.

### Propuesta de almacenamiento compatible

Para no alterar los archivos históricos existentes ni incorporar grandes volúmenes de datos al repositorio Git `investigacion_tesis`, se propone usar `/home/dbaez/tesis/data/mades/adquisicion_controlada/` (en `/dev/sda3`, con `1.5 TB` disponibles), valor por defecto de `--data-dir`:

```text
/home/dbaez/tesis/data/mades/adquisicion_controlada/
├── metadata/
│   ├── stations.json
│   └── parameters.json
└── series/
    └── station_01/
        └── pm25/
            └── 2025/
                ├── state.json
                ├── pages/
                │   ├── page_00001.json.gz
                │   └── ...
                └── pm25_2025.parquet
```

---

## 5. Comandos de operación desde terminal

Exportar la clave en la sesión de terminal (sin guardarla en archivos versionados):

```bash
export MADES_API_KEY="tu_clave_aqui"
```

Alias práctico para invocar la herramienta:

```bash
PY=/home/dbaez/env/miniconda3/envs/env_asu/bin/python
CLI=/home/dbaez/investigacion_tesis/ADQUISICION_DATOS/MADES/ANTIGRAVITY/HYDROGEN/mades_download.py
```

1. **Consultar estaciones y parámetros** (opcionalmente guardando caché con `--save`):

```bash
$PY $CLI stations --save
$PY $CLI parameters --save
```

2. **Planificar adquisiciones explícitas** (nunca descarga todo el catálogo por defecto):

```bash
$PY $CLI plan \
  --stations 1 8 \
  --parameters pm25 pm10 \
  --start 2024-01-01 \
  --end 2026-06-30 \
  --granularity year \
  --out /tmp/plan_mades.json
```

3. **Simular (`--dry-run`) o descargar series seleccionadas**:

```bash
$PY $CLI download --plan-file /tmp/plan_mades.json --dry-run
$PY $CLI download --stations 1 --parameters pm25 --year 2025 --include-partial
```

4. **Consultar estado y reanudar tareas interrumpidas**:

```bash
$PY $CLI status --include-historical
$PY $CLI resume
```

5. **Verificar archivos Parquet descargados (e históricos opcionalmente)**:

```bash
$PY $CLI verify
$PY $CLI verify --include-historical
```

---

## 6. Resultados de verificación ejecutados

- **Suite de pruebas (`test_mades_download.py`)**: `7/7` pruebas superadas (`OK`) con servidor HTTP local simulado, cubriendo selección explícita obligatoria, rechazo de fechas futuras, limitador de frecuencia y `429 Retry-After`, retención de filtros en paginación por cursor, reanudación tras `--max-calls 2`, preservación cruda de nulos y duplicados, reconocimiento de cobertura histórica completa vs. parcial y enmascaramiento de credenciales.
- **Lectura real sobre los 200 archivos Parquet históricos**: `status --include-historical` detectó `200` archivos (`76` completos probables, `124` parciales/inciertos, `0` errores de lectura); `plan` sobre estaciones `1` y `8` para `pm25`/`pm10` (`2024-01-01` a `2026-06-30`) clasificó correctamente `pm25` de `2025` como `cubierto_local_parcial_o_incierto`.
