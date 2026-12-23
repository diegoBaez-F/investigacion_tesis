# Caracterización exploratoria de DINAC y Meteostat

Expediente local del clúster generado con env_asu. Expone disponibilidad y procedencia de las observaciones, metadatos del catálogo y relaciones espaciales. Los resultados de la revisión temporal de FIUNA sirven de antecedente para el origen de las series Point y la lectura de las banderas.

- [Informe de caracterización](INFORME_CARACTERIZACION_DINAC.md).
- [Inventario de archivos](INVENTARIO_ARCHIVOS.tsv), [estaciones](ESTACIONES_REGIONALES.tsv) y [metadatos de WRF, Asunción y Excel](METADATOS.json).
- [Cobertura por producto](COBERTURA_PRODUCTOS.tsv), [por año](COBERTURA_ANUAL.tsv), [por variable](DISPONIBILIDAD_VARIABLES.tsv) y [por mes](DISPONIBILIDAD_MENSUAL.tsv).
- [Cotejo Point, estación y curado](CRUCE_POINT_Y_ESTACION.tsv), [cotejo de banderas](CACHE_COTEJO_BANDERAS.tsv), [banderas por variable](BANDERAS_PROCEDENCIA.tsv) e [inventario de caché](CACHE_COBERTURA_ARCHIVOS.tsv).
- [Mapa regional y detalle de Asunción](MAPA_ESTACIONES.pdf), [disponibilidad mensual](COBERTURA_MENSUAL.pdf) y [relaciones con FIUNA](VECINDAD_FIUNA.tsv).
- [Precipitación por año](PRECIPITACION_PUNTUAL.tsv), [cotejo circular del viento](DIRECCION_CIRCULAR_POINT.tsv) y [control del Parquet](CONTROL_PARQUET_CURADO.tsv).
- [Registro de limitaciones](LIMITACIONES_Y_PENDIENTES.tsv).

## Reproducción

Ejecutar en el clúster sobre un destino nuevo, con la biblioteca gráfica local y los archivos de caché existentes. Los scripts leen directamente archivos locales. No invocan la API de Meteostat, sus métodos de descarga ni los procedimientos históricos de adquisición.

```bash
/home/dbaez/env/miniconda3/envs/env_asu/bin/python caracterizar_dinac.py --salida /tmp/dinac_verificacion
/home/dbaez/env/miniconda3/envs/env_asu/bin/python graficar_cobertura.py /tmp/dinac_verificacion
/home/dbaez/env/miniconda3/envs/env_asu/bin/python comprobar_puntuales.py /tmp/dinac_verificacion
```

El manifiesto SHA256SUMS.txt verifica este expediente. INVENTARIO_ARCHIVOS.tsv incluye la huella de cada insumo leído. Para el archivo WRF se registra tamaño y huella del perímetro extraído de XLAT y XLONG, que es la única representación utilizada en el análisis cartográfico.
