# Incorporación editorial de §4.3.4 — Contraste observacional entre las redes FIUNA y MADES

23 de diciembre de 2026. El investigador autoriza la incorporación de la redacción abreviada, con el título indicado y la precisión de que los percentiles 90 de cada fuente se calculan sobre los días comunes elegibles de cada comparación. La validación independiente permanece pendiente.

## Expedientes y alcance

- Se preserva íntegramente [PROPUESTA_4_3_4_MADES.md](PROPUESTA_4_3_4_MADES.md), SHA-256 `993ef38c7bb635a6734ccba1a523a4e8bf4829bd86b63263d6f02a139531d91d`. Contiene los fundamentos científicos, localizadores, resultados ya disponibles y procedimientos de sensibilidad, incluida la reserva sobre la recuperación del paso de generación de la tabla adicional `sensibilidad_soporte_comun.tsv`.
- El expediente original `CARACTERIZACION_DATOS/CONTRASTE_FIUNA_MADES/CODEX/EXPLORACION_2021/` ya está íntegramente versionado (21 archivos, incluidos tres PDF de figuras, tablas, scripts y manifiesto). Se comprobó su manifiesto SHA-256: las 20 entradas coinciden. Los expedientes de MADES/2021 y de la red automática se conservan en sus ubicaciones originales. El cotejo fue documental y de integridad, sin ejecutar los generadores de los análisis.
- La síntesis editorial conserva los procedimientos de cobertura, marcas repetidas, valores negativos, diferencia granulométrica, comparaciones de días y niveles, ventanas y sensibilidad al reloj. Las cifras empíricas y figuras permanecen reservadas para Resultados. Se mantienen las claves `crilley2018eaopc`, `crilley2020eaopc` y `gramsch2020eaconcon`, ya incluidas en el manuscrito; la bibliografía no requiere cambios.
- Se elimina el ajuste provisional del contador de subsección, sin modificar el contenido de §§4.3.3, 4.3.5 o 4.3.6. No se inicia otra subsección ni se interviene en la adquisición MADES.

## Redacción incorporada

```latex
\subsection{Contraste observacional entre las redes FIUNA y MADES}
\label{sec:contraste_fiuna_mades}

La caracterización del registro horario de MADES de 2021 comprendió el examen de la cobertura temporal, las distribuciones de \(\mathrm{PM}_{2{,}5}\) y \(\mathrm{PM}_{10}\), la presencia de ceros y valores negativos y la consistencia entre ambas fracciones. Se contabilizaron las posiciones con valores numéricos y las secuencias sin medición, conservando los valores originales. En las series de la red automática se examinó la disponibilidad por estación y variable, los extremos temporales y la repetición de marcas.

La comparación entre instrumentos requiere considerar su respuesta y las condiciones de muestreo. La respuesta de los contadores ópticos puede variar con la humedad y la composición del aerosol, y una calibración obtenida en un emplazamiento puede presentar limitaciones al aplicarse en otro \cite{crilley2018eaopc,crilley2020eaopc,gramsch2020eaconcon}. Dadas las características de las dos fuentes descritas en la Sección~4.2, se realizó un contraste descriptivo diario entre los once registros originales de FIUNA y el registro horario de MADES de 2021, tomando las fechas escritas en cada fuente.

En FIUNA se promediaron los valores numéricos de cada variable asociados a una misma marca de cinco minutos y se asignó el mismo peso a cada marca distinta del día. En MADES se utilizaron las marcas horarias del libro. Las medias diarias se calcularon con las observaciones disponibles, exigiendo una cobertura mínima del 75\,\% de las posiciones del día calendario en ambas fuentes (216 de 288 marcas en FIUNA y 18 de 24 en MADES). Se evaluaron también requisitos del 50 y el 90\,\%. Para examinar la incidencia de los valores negativos de MADES se compararon dos tratamientos, uno con todos los valores numéricos y otro con los no negativos, comprobando nuevamente la cobertura y considerando también la intersección de días elegibles de ambos tratamientos.

Se calcularon medias mensuales sobre los días comunes elegibles de cada par estación--variable y se examinaron los cocientes entre las medias diarias de FIUNA y MADES cuando el denominador era positivo. La diferencia \(\mathrm{PM}_{10}-\mathrm{PM}_{2{,}5}\) se obtuvo a partir de las fracciones numéricas de una misma fila antes de la agregación temporal. En el tratamiento no negativo de MADES se exigió esta condición a ambas fracciones y se conservaron las inversiones.

Para analizar la correspondencia de los aumentos de concentración se identificaron los días cuya media superaba el percentil 90 de su propia fuente. Los percentiles se calcularon por separado para FIUNA y MADES sobre los mismos días comunes elegibles de cada comparación. Se contabilizaron las coincidencias y su proporción respecto de la unión de los días elevados. Los cambios observados en las estaciones 3, 6 y 11 se examinaron mediante ventanas de siete y catorce días anteriores y posteriores a las fechas de transición identificadas en la Sección~4.3.3, excluyendo la fecha de transición.

Se examinó la sensibilidad de las correlaciones diarias de Pearson y Spearman a desplazamientos de las marcas de MADES de \(-6\), \(-3\), \(-1\), \(0\), \(+1\), \(+3\) y \(+6\) horas, repitiendo la agregación y los criterios de cobertura para las fechas elegibles de cada desplazamiento y su intersección común. Así se evaluó la influencia de la delimitación del día sin establecer una referencia horaria para el libro.

El contraste aporta evidencia adicional para interpretar la evolución de las observaciones de FIUNA. Las diferencias de magnitud deben considerarse atendiendo a la incertidumbre sobre las unidades, las características instrumentales y la representatividad espacial del registro MADES de 2021. Se conservaron las concentraciones de ambas fuentes sin calibración entre redes ni imputación.
```

## Verificación de composición

Compilación XeLaTeX + Biber satisfactoria mediante `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`: 232 páginas PDF (antes 231), 143 entradas bibliográficas, sin errores ni referencias cruzadas o citas indefinidas. Se inspeccionaron visualmente las páginas impresas 201–204 (PDF 202–205); §4.3.4 ocupa las impresas 202–203, con continuidad correcta hacia §4.3.5 y §4.3.6. Se preservan las ecuaciones 4.1–4.18 y la numeración de tablas y figuras; permanecen cinco Overfull hbox, 69 Underfull y los avisos preexistentes de Biber/xdvipdfmx. No se introdujeron figuras, tablas, ecuaciones ni referencias nuevas.

Huellas finales SHA-256:
- `capitulos/03_metodologia.tex`: `a1f458e7aaa1cff769718066e3cd91266a59d3748b870c0fb361587d4d2b276c`.
- `bibliografia/referencias.bib`: `959cd34207b603d87f1214d6d88e069a80acbb33ef90290d06ce1ddab0f01dc7`.
- `main.pdf`: `f019ea9244af6c3766c2c2989e419ad3727caa1bfb49f5e56186a6bb7cb31359`.

Validación independiente específica y revisión visual personal del investigador pendientes.
