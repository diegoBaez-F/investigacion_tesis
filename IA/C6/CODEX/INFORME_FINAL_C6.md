# Informe final de C6

C6 queda preparado para revisión científica y editorial como §2.5.3. Parte del manuscrito oficial edff96613f5bcc4e854e66324a6d36a25d889443 y de la investigación 93b5b40e483a02b96d3a6cbb6e99a39ccf242f61. El manuscrito oficial permanece limpio y la investigación contiene el expediente nuevo de C6 en el árbol de trabajo.

## Decisiones y hallazgos

- El recorrido pasa del objetivo de preentrenamiento y la diferencia entre riesgos a la adaptación, la semántica de la salida y la procedencia del artefacto. Las seis ecuaciones numeradas se reservaron para relaciones que se usan a lo largo de ese recorrido. Se ilustró sólo la cuantización, porque separa en un mismo ejemplo la granularidad interior y la saturación fuera de rango.
- La transferencia incluye regímenes con y sin actualización y criterios distintos de few-shot. Se separan inicialización, anclaje regularizador y libertad paramétrica. La derivación de LoRA incluye su gradiente por factor y el alcance exacto de una actualización de rango bajo.
- El expediente distingue la ley autoregresiva univariada de Chronos-T5, los cuantiles de Bolt y Chronos-2 y la entrada multivariada de este último. Se documentan los cabezales experimentales de TimesFM 1.0, los mecanismos de cuantiles y XReg de 2.5 y la diferencia entre mezclar representaciones y producir dependencia en la distribución. El cotejo de la ruta fija en Moirai 1.0 R permite describir el muestreo como producto de marginales condicionales para esa configuración. TTM documenta preentrenamiento sin atención y adaptación del cabezal con mezcla exógena.
- Los contraejemplos propios cubren cambio de condicional, pérdida de suficiencia al cambiar de tarea, comparación con una regla base, ausencia de soporte, acoplamientos indistinguibles mediante marginales y exposición a etiquetas codificada en un artefacto. La validez bajo cambio marginal se limita a soporte y condicionales compatibles e integrabilidad.
- La composición no elige modelos ni da por establecida su eficacia sobre PM₂,₅. Las licencias de cada fuente de datos, la exposición a registros propios, la correspondencia de checkpoints con las futuras instalaciones y el alcance de las variantes no cotejadas quedan abiertos cuando la documentación no alcanza. Los cómputos son sintéticos y de aritmética exacta. La validación externa integral se mantiene diferida.

## Entregables

- PLANIFICACION_CIENTIFICA_C6.md y CONTINUIDAD_C6.md.
- INVESTIGACION_CONSOLIDADA_C6.md, REGISTRO_AFIRMACIONES_C6.tsv (23 afirmaciones) y AUDITORIA_MATEMATICA_BIBLIOGRAFICA_C6.md.
- MATRIZ_MODELOS_CAPACIDADES_C6.tsv (10 filas, siete revisiones de artefacto identificadas) y verificacion/ (12 ejemplares primarios o de orientación, localizadores por página, fuentes de código, controles y cotejo).
- COMPOSICION_C6.tex, REFERENCIAS_PROPUESTAS_C6.bib, figuras/, scripts/ y PRUEBA_COMPOSICION_C6.pdf.
- RESULTADOS_COMPILACION_C6.md y SHA256SUMS_C6.txt.

## Estado científico y continuación

La prueba de 157 páginas incluye §2.5.3 en pp. impresas 141–147 / PDF 142–148, con ecuaciones (2.197)–(2.202), Figura 2.26 y [50]–[58]. SHA-256 del PDF provisional: b70a90aca63138b6ef170335671191e15ce2ec9af1bf2ffdf5e9af41b4d630e7. El cotejo verificó 234 etiquetas, fuentes anteriores e identidad de presentación hasta el final de C5. Persisten los avisos técnicos preexistentes.

El siguiente paso es la confrontación de esta composición y revisión científica del investigador. Prioridades de esa confrontación: delimitación de zero-shot y contexto, hipótesis de la ponderación de riesgos, soporte de las mezclas y lectura del muestreador en la revisión citada de Moirai. Cuando se abra el diseño experimental deberán auditarse la procedencia y la disponibilidad de los artefactos que se seleccionen. El acoplamiento física–IA, el protocolo de evaluación temporal y la capacidad predictiva incremental siguen reservados para C7.
