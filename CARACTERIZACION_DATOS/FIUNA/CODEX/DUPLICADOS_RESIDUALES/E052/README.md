# E052 · Estacion11 · 8 de octubre de 2019

La alternativa queda respaldada por la secuencia de marcas e ID. El primer salto de +65 min al entrar en la fila 51206 y el de −55 min al salir del bloque en la 51212 son compatibles con un adelanto transitorio de una hora durante **seis filas**. Restar una hora de manera hipotética a las filas 51206–51211, ID 51546–51551, restablece pasos de cinco minutos. La fila 51212 recupera el desfase previo y la segunda transición de +65 min, en la fila 51213 (ID 51553), conserva el cambio estacional de la reconstrucción vigente. Esta identificación es operativa y se funda en la persistencia del cambio registrado y en el anclaje archivado.

| Transición de filas | ΔID | Reloj original | Δ original | Δ UTC vigente | Δ UTC alternativa |
|---|---:|---|---:|---:|---:|
| 51205 → 51206 | +1 | 10:10 → 11:15 | +65 min | +65 min | +5 min |
| 51211 → 51212 | +1 | 11:40 → 10:45 | −55 min | −55 min | +5 min |
| 51212 → 51213 | +1 | 10:45 → 11:50 | +65 min | +5 min | +5 min |

Antes del ancla 51213, la reconstrucción vigente suma cuatro horas a las marcas originales. Desde esa fila suma tres. La alternativa conserva ese criterio y resta una hora adicional solo al bloque transitorio. Las seis filas pasan de **15:15–15:40 a 14:15–14:40 UTC candidata**. Las filas 51218–51223, con las que compartían marca, conservan 15:15–15:40.

El control contra la columna temporal de todo el CSV de Estacion11 de 2019 verifica que las seis marcas recuperadas estaban vacías y que las seis marcas antes duplicadas pasan a tener una fila cada una. No aparecen huecos ni duplicados nuevos y el retroceso de E052 desaparece. Solo cambian las seis asignaciones y las dos diferencias temporales en los límites del bloque. El total de excedentes del CSV pasa de 86 a 80 bajo la alternativa.

- [FILAS_E052.tsv](FILAS_E052.tsv) presenta las 25 líneas 51201–51225 en orden original, con sus textos CSV, ID, mediciones, marcas y diferencias consecutivas.
- [COLISIONES_Y_HUECOS_E052.tsv](COLISIONES_Y_HUECOS_E052.tsv) vincula cada marca recuperada con la colisión de origen.
- [CONTROL.txt](CONTROL.txt) registra la huella del CSV y el resultado de las comprobaciones.

Para reproducir el cotejo desde este directorio, ejecutar `python verificar_e052.py --salida /tmp/e052_cotejo` en el entorno de los análisis anteriores. La alternativa se evaluó en memoria.
