# Producto intermedio propio de FIUNA 2019–2021

Primera versión reproducible del producto estructural, construida desde los 32 CSV originales. El producto publicado por los autores queda como antecedente documental. Los Parquet propios se encuentran fuera de Git:

/home/dbaez/pm25_ml_experiment/02_data_intermediate/sensores_bajo_costo/fiuna_intermedio_propio_v1/

- [Especificación metodológica](ESPECIFICACION_METODOLOGICA.md) y [decisiones](REGISTRO_DECISIONES.tsv).
- [Esquema, claves y trazabilidad](ESQUEMA_DATOS.md).
- [Balance por CSV](BALANCE_REGISTROS.tsv) y [límites de retícula por estación](LIMITES_RETICULA.tsv).
- [Resultados de verificación](RESULTADOS_VERIFICACION.md).
- [Constructor](construir_producto.py) y [verificador](verificar_producto.py).

## Ejecución

Usar el intérprete de env_asu y directorios de salida nuevos. Los argumentos de ejemplo generan dos copias temporales y cotejan contenidos y huellas.

```bash
/home/dbaez/env/miniconda3/envs/env_asu/bin/python construir_producto.py --salida /tmp/fiuna_propio_prueba_1
/home/dbaez/env/miniconda3/envs/env_asu/bin/python construir_producto.py --salida /tmp/fiuna_propio_prueba_2
/home/dbaez/env/miniconda3/envs/env_asu/bin/python verificar_producto.py /tmp/fiuna_propio_prueba_1 --segunda-ejecucion /tmp/fiuna_propio_prueba_2
```

El constructor descubre los expedientes desde el directorio CODEX padre. Cuando se ejecuta una copia exterior, indicar ese directorio con la opción --codex. MANIFIESTO_PRODUCTO.json archiva las huellas de los archivos rectores y las versiones de Python, NumPy, pandas y Arrow. El manifiesto SHA256SUMS_DATOS.txt se verifica desde la raíz de los datos. SHA256SUMS.txt se verifica desde este expediente.
