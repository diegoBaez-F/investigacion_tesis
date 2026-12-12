# U06 · Encargo de validación independiente para OpenCode

Trabajar desde Debian en modo de revisión. Verificar las versiones de partida, leer `/home/dbaez/tesis_maestria/AGENTS.md` y abrir el manuscrito y el registro de observaciones en la memoria `b339f0c5eb2519bf79e795325b604ecad1ca56d6`. La investigación previa disponible antes de U06 está en `74c0de08ac060630f6732259cd31e61ea31556df`, dentro de `ESTADO_DEL_ARTE/REDACCION/SECCION_04/`. Seguir primero las preguntas y las fuentes primarias. Abrir los demás entregables de Codex solo después de fijar el dictamen propio.

## Documentos de partida

- [Pasaje del manuscrito, líneas 112–121](/home/dbaez/tesis_maestria/capitulos/03_estado_del_arte.tex:112), pp. impresas 177–179 / PDF 178–180 en el borrador de 202 páginas.
- [Segunda revisión personal](/home/dbaez/tesis_maestria/notas/segunda_revision_personal_estado_del_arte.md:154), pp. históricas 178–180, decisiones 178-01 a 178-03, 179-01 a 179-03, RP2-180-01 y RP2-180-02. Revisar también qué quedó aplicado en etapa 2.
- [Hettige et al. (2024), arXiv:2402.03784v2](/home/dbaez/biblioteca_tesis/inteligencia_artificial/07_fisica_ia/Hettige2024_AirPhyNet_ICLR.pdf), §§3–4, Tablas 1–2 y apéndices A.2, A.5 y A.6, incluida Tabla 4.
- [Aira (2026), Research Square v1, DOI 10.21203/rs.3.rs-10657454/v1](/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Aira2026_NO2_BuenosAires.pdf), métodos pp. 4–7, resultados pp. 10 y 12, alcance p. 15 y Figs. 1 y 3.
- [Hinestroza-Ramírez et al. (2023), DOI 10.3390/atmos14040738](/home/dbaez/biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Hinestroza2023_WRF_LOTOSEUROS_Medellin.pdf), §§2.2–2.5 y 3.2–3.3, Tablas 1–3 y Figs. 11–14.
- [Bertrand et al. (2023), DOI 10.5194/acp-23-5317-2023](/home/dbaez/biblioteca_tesis/inteligencia_artificial/08_evaluacion_y_calidad_aire/Bertrand2023_CAMS_ML_ACP.pdf), §§2–6, Tablas 1–3 y Figs. 1–2 y 4–6. La p. impresa 5317 es la primera del PDF.

## Preguntas

1. ¿Qué organización mínima conserva las cinco vías en la apertura de §3.4 y refleja los casos que aparecen en el capítulo? ¿Cuáles de las observaciones literales ya quedaron atendidas y cuáles requieren aún una intervención puntual?
2. ¿Qué ventanas, variables y grafos usa AirPhyNet? Seguir la formulación desde las entradas hasta la ecuación neuronal. ¿Qué compara A.5? En cada una de las tres tablas pertinentes, identificar los comparadores y reproducir, cuando sea posible, la base de los porcentajes publicados con los errores visibles. Dejar constancia de los porcentajes que admitan interpretaciones diferentes y de si el ensayo de cambios bruscos mide detección o error de concentración.
3. ¿Qué estaciones y qué rango espacial cubre Aira? Reconstruir la ablación a +24 h indicando el localizador correcto, la regla de ponderación, los orígenes y la referencia de cada comparación. ¿Qué alcance permite el uso de ERA5?
4. Trazar los dos forzamientos hasta la malla interna de LOTOS–EUROS. ¿Qué se mantuvo y qué cambió entre WRF y ECMWF? ¿Qué se evaluó con estaciones de superficie y qué se obtuvo de las simulaciones del valle? Indicar las conclusiones que el diseño sustenta y las que requerirían otro contraste.
5. Reconstruir el ensamble CAMS correspondiente a las fechas de Bertrand, el origen de la meteorología, el calendario, los predictores, el desesgado y el significado de Lm. Identificar el diseño empleado para examinar cambios al pasar de Set1 a Set2. Leer en las Tablas 2 y 3 la fila de máximos diarios de PM₂,₅, calcular lo que pueda inferirse de los valores impresos y explicar cómo se construye cada máximo en el modelo y la referencia. Para O₃ y PM₁₀, indicar umbral, agregación, métrica y método que obtiene los mejores resultados de detección según las Figs. 4–6. ¿Qué conclusiones corresponden a errores continuos y cuáles a excedencias?
6. Tras fijar el dictamen propio, cotejarlo con la matriz de U06. Proponer qué conservar y qué ajustar, indicando si la acción se debe a contenido, alcance, localizador o redacción.

Entregar un informe focalizado, con una fila por observación personal y una por hallazgo material, páginas impresas y PDF, figura, tabla o ecuación y evidencia verificable. Marcar las inferencias y los aspectos que queden abiertos. No aplicar ninguna propuesta al manuscrito ni tocar originales, tablas de la memoria, §3.5 u otras unidades. No publicar ni sincronizar cambios en el marco de esta validación.
