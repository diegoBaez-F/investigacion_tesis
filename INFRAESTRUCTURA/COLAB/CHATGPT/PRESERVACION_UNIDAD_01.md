# Registro de preservación de la Unidad 01

Fecha: 10 de diciembre de 2026. Operación realizada en `~/investigacion_tesis`, Debian.

Fuente local: `~/Descargas/MUSE_EMBER_UNIDAD_01.zip` (58.696 bytes). Se inspeccionaron sus seis miembros antes de extraerlos: nombres simples, archivos regulares, sin rutas absolutas, subdirectorios, enlaces ni colisiones. `ZipFile.testzip()` no encontró errores CRC.

SHA-256 del ZIP: `87be44adbdb2c6ce2dd0d4555a815950d963c2d66e89dd424d4eb20ea82d2908`. El ZIP permanece en Descargas; Git conserva sus seis productos, no una segunda copia comprimida.

## Integridad de los productos originales

Se comparó cada archivo extraído byte a byte con su miembro del ZIP y con el blob del primer commit de preservación `6e5e2c1`. Los SHA-256 siguientes corresponden a esos mismos bytes, incluidos los finales de línea originales del TSV. Estos hashes documentales no son hashes de los archivos científicos inventariados.

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| [01_inventario.py](../OPENCODE/MUSE_EMBER/01_inventario.py) | 8511 | `4a9398622070183b9193d0dbfea38ac256a81b175bbb97543b46dcc2a0c13143` |
| [02_muestra_netcdf_y_benchmark.py](../OPENCODE/MUSE_EMBER/02_muestra_netcdf_y_benchmark.py) | 12865 | `2c023c873a807bae56d0c25f8e6922b44b1a5585b4317742660a3f744bf9ec35` |
| [UNIDAD_01.md](../OPENCODE/MUSE_EMBER/UNIDAD_01.md) | 23566 | `fbacc85e89f1b0824aed807ab325bf3c0d0a3aa688ad7e0f4d092d949a45c6aa` |
| [inventario_archivos.tsv](../OPENCODE/MUSE_EMBER/inventario_archivos.tsv) | 276873 | `fd621771d19078d1a5eae5040061510f055d5a343eaf3863065ea5c1d4095b98` |
| [muestra_netcdf.txt](../OPENCODE/MUSE_EMBER/muestra_netcdf.txt) | 177009 | `4297fddcffffd6f19a89e67c9a1f54e81302e835c8f122244aff684bc7e93de3` |
| [resumen_inventario.txt](../OPENCODE/MUSE_EMBER/resumen_inventario.txt) | 33738 | `b7333a0df4a6c9f22fa3045c81096b9a50e87ef4b9b167ec3435a896e52a0218` |

## Comprobaciones y límites

- Sintaxis de los dos scripts comprobada con `ast.parse` y `compile` en memoria, sin ejecutar sus `main`, recorrer Drive ni producir `__pycache__`. Revisión estática de lecturas, escrituras, copia temporal y limpieza.
- TSV: 930 filas más cabecera, 12 campos, rutas completas únicas, tamaños enteros no negativos, correspondencia entre ruta/nombre/nodo y GiB redondeados. Las funciones puras de clasificación y extracción de fecha del primer script se contrastaron únicamente con las filas locales. Los totales por tipo y nodo se cotejaron con el resumen original.
- Agregación de bytes y conteos del TSV para las tablas de la revisión; agrupación nominal de rutas omitiendo nodo y candidatos por nombre/tamaño. Ninguna lectura de los archivos científicos.
- Inspección textual y búsqueda de patrones de claves privadas, tokens GitHub/Google y campos sensibles de autorización: sin coincidencias en los seis productos. No se copiaron archivos de configuración ni autenticación del entorno. Esta comprobación no es una auditoría universal de secretos.
- Estado inicial: `main` local y remoto `github/main` en `bce973ebdcfb5aac53c5572580eb0ab3c0b73ee0`; remoto sin rama `infraestructura-colab`. Único elemento local previo sin seguimiento: `REVISION_TRANSVERSAL/OPENCODE/DEEPSEEK/scripts/__pycache__/`, excluido de esta tarea.
- Rama de trabajo: `infraestructura-colab`. Primer commit con los seis originales; segundo commit con contexto, revisión y este registro. Publicación mediante push normal y comprobación de SHA remoto; sin merge en `main`. El resultado de sincronización se comunica con los identificadores finales al investigador.

Las observaciones del agente son evidencias documentadas de su sesión, no comprobaciones científicas nuevas de ChatGPT. No se modificaron caracterizaciones ni datos originales; no se inició la Unidad 02 sugerida en el informe.
