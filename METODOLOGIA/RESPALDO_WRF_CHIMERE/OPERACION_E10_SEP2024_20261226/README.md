# Respaldo externo de E10 y septiembre de 2024

Inventario de solo lectura preparado el 26 de diciembre de 2026 en cluster. Las listas contienen rutas relativas a las raíces de origen de `continuar_rclone.sh`. `INVENTARIO.tsv` proporciona ruta local absoluta, destino completo y bytes por archivo. `YA_RESPALDADOS.tsv` conserva las 52 entradas del E10 histórico y las 430 del archivo de septiembre ya indexadas. El cotejo utiliza los índices directos preservados en el expediente WRF–CHIMERE y el último control por checksum del 2 de diciembre. El error `invalid_grant` impide verificar directamente el contenido y la capacidad libre actuales de Drive.

## Prioridad de copia

| Lote | Archivos | Bytes |
|---|---:|---:|
| E10, configuración, logs, scripts, pares y entrega original | 312 | 18.074.329 |
| Septiembre, configuración, logs, scripts y exportaciones | 201 | 18.356.038 |
| Septiembre, evaluación corregida y documentación | 30 | 997.413 |
| MADES, originales utilizados | 19 | 16.917.158 |
| **Prioritario** | **562** | **54.344.938** |
| E10, NetCDF auxiliares | 190 | 57.065.752.765 |
| Septiembre, insumos diarios de emisiones EMISf | 30 | 6.050.291.824 |

El lote prioritario de septiembre conserva los originales MADES por canal que documentan la reconstrucción, incluido el libro de Parque Guasú y los Parquet de PM₂,₅, rapidez y dirección del viento de las estaciones 2–7. Son archivos fuente de 2024, de alcance mayor que la ventana de septiembre. El ZIP original incluye inventarios resumidos y pares horarios con concentración sólo para E10. No se seleccionaron series observacionales reservadas por 2A ni salidas WRF `wrfout` o CHIMERE `_out`/`_dep`. Los ejecutables de simulación, meteorología de entrada voluminosa y estados de reinicio WRF quedan fuera de esta selección prioritaria. El lote auxiliar se limita a los NetCDF adicionales identificados para E10 (emisiones diagnósticas, IBC, cierres y EMISf) y a EMISf de septiembre, ausentes por ruta de los índices conservados.

Los registros de E10 incluyen el intento del 01/03 01 UTC que terminó al faltar el estado de reinicio solicitado. El registro puede respaldarse como evidencia de un intento y no acredita un spin-up químico completado. En septiembre se conserva la procedencia de la evaluación ARGENCON y la versión corregida en subárboles separados. La selección de parfiles, namelists y bitácoras preserva las variantes recuperadas; los nombres de archivo no certifican por sí solos su uso en cada tramo.

## Continuación desde cluster

Las siguientes órdenes se prepararon para uso posterior. No se ejecutó rclone copy, ni siquiera en modo de simulación en este cierre.

```bash
rclone config reconnect gdrive_archivo:
rclone about gdrive_archivo:
cd /tmp/respaldo_chimere_E10_sep2024_20261226
bash continuar_rclone.sh prioritario --dry-run
```

Después de comprobar cuota, destino y simulación, `bash continuar_rclone.sh prioritario --copiar` ejecuta el lote principal. Para los auxiliares, usar `bash continuar_rclone.sh auxiliar --dry-run` y, tras decidir su inclusión, `bash continuar_rclone.sh auxiliar --copiar`. El script utiliza los destinos existentes, lectura de listas exactas, checksum y modo inmutable. No elimina archivos en origen ni destino.
