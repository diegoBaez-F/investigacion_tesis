# §4.3.6. Caracterización estadística y espaciotemporal de las series horarias — revisión editorial

21 de diciembre de 2026. Versión abreviada aprobada preliminarmente por el investigador. Se preserva intacta la [propuesta original](PROPUESTA_REDACCION_4_3_6.md). La validación independiente de resultados y la incorporación al manuscrito permanecen pendientes.

## Texto

Las series horarias de PM₂,₅ se caracterizaron con el propósito de identificar sus escalas de dependencia temporal, sus ciclos recurrentes, la magnitud de sus variaciones y la coherencia entre estaciones. Los análisis se realizaron sobre el período de desarrollo comprendido entre abril de 2019 y abril de 2020, preservando los períodos reservados para la evaluación predictiva. Los estadísticos se calcularon sobre observaciones disponibles, sin imputar los valores ausentes.

**Estructura temporal y dependencia.** Para examinar el comportamiento periódico de las concentraciones se calcularon perfiles horarios por estación, diferenciando los semestres cálido y frío. A partir de las medianas correspondientes a cada fase se definieron las anomalías horarias:

\[
\widetilde c_{s,t}=c_{s,t}-\operatorname{med}_s(u(t),g(t)),
\]

donde \(u(t)\) representa la hora UTC de inicio del intervalo y \(g(t)\) el semestre correspondiente. Etiqueta LaTeX prevista: \(\texttt{eq:anomalia\_fase\_fiuna}\).

La dependencia temporal se examinó mediante la autocorrelación muestral de las concentraciones y sus anomalías, considerando desfases de hasta 168 horas:

\[
\widehat r_s(\ell)=\operatorname{Corr}\left(z_{s,t},z_{s,t+\ell\Delta t}\right)_{t\in\mathcal T_{s,\ell}},
\]

donde \(z\) representa la serie original o sus anomalías y \(\mathcal T_{s,\ell}\) el conjunto de pares observados separados por el desfase considerado. Etiqueta LaTeX prevista: \(\texttt{eq:acf\_pares\_observados\_fiuna}\).

La autocorrelación parcial se estimó mediante regresiones lineales sobre secuencias contiguas completas, considerando órdenes de hasta 48 horas. Estos procedimientos permiten examinar la estructura de dependencia lineal y fundamentar la elección de retardos y ventanas temporales, cuya utilidad predictiva se contrastará posteriormente.

**Variabilidad multihorizonte.** La magnitud y distribución de los cambios de concentración se estudiaron mediante los incrementos

\[
D_{s,t}^{(h)}=c_{s,t+h\Delta t}-c_{s,t},
\]

para horizontes de 1, 3, 6, 12 y 24 horas. Etiqueta LaTeX prevista: \(\texttt{eq:incremento\_horizonte\_fiuna}\).

Se calcularon medidas de tendencia central, dispersión y cuantiles empíricos sobre orígenes comunes a los cinco horizontes. Los incrementos permiten caracterizar el error de la persistencia simple y contrastarlo con el obtenido mediante una referencia homóloga del ciclo diario, \(c_{s,t+h\Delta t}-c_{s,t+(h-24)\Delta t}\).

Esta comparación permite examinar la influencia de la periodicidad diurna sobre la dificultad predictiva de cada horizonte.

**Persistencia de concentraciones elevadas.** La persistencia de las concentraciones elevadas se caracterizó mediante rachas de excedencia horaria. Se utilizaron los percentiles 90 y 95 de cada estación y, como referencias numéricas complementarias sin interpretación sanitaria, concentraciones de 15, 25 y 35 µg/m³.

Las rachas se definieron como secuencias consecutivas de observaciones superiores al umbral considerado. Se distinguieron aquellas delimitadas por observaciones inferiores o iguales al umbral de las interrumpidas por ausencias o por los límites del período estudiado.

También se evaluó la sensibilidad de las duraciones al agrupamiento de rachas separadas por menos de seis horas consecutivas observadas bajo el umbral, sin atravesar huecos. Estos agrupamientos no implican una excedencia ininterrumpida.

**Dependencia espacial.** La coherencia entre estaciones se examinó mediante las correlaciones de Pearson y Spearman de las concentraciones simultáneas y de sus anomalías, considerando las distancias entre los emplazamientos y sus características observacionales.

La relación temporal entre estaciones se estudió mediante la correlación cruzada de las anomalías,

\[
\widehat\rho_{s,r}(\ell)=\operatorname{Corr}\left(\widetilde c_{s,t+\ell\Delta t},\widetilde c_{r,t}\right)_{t\in\mathcal T_{s,r,\ell}},
\]

donde un desfase positivo indica que las observaciones de la estación \(r\) anteceden a las de la estación \(s\). Etiqueta LaTeX prevista: \(\texttt{eq:ccf\_anomalias\_fiuna}\).

Se consideraron desfases de hasta seis horas entre estaciones metropolitanas y de hasta doce horas en las comparaciones que incluyen a Cerrito. Estas correlaciones describen la asociación temporal entre los registros, sin establecer por sí mismas relaciones causales de transporte ni garantizar una mejora predictiva.

Los diagnósticos obtenidos constituyen una base empírica para el diseño de los experimentos de aprendizaje automático. Los parámetros derivados de las observaciones que intervengan en la validación temporal se estimarán exclusivamente sobre los respectivos conjuntos de entrenamiento.

## Decisiones editoriales y precisiones

- Conservar las cuatro ecuaciones y los cuatro diagnósticos; suprimir la tabla de resumen redundante. Reservar cifras y figuras para Resultados.
- No presuponer la no negatividad de las lecturas del sensor, ni la eliminación íntegra de la periodicidad mediante centrado, ni atribuir causalmente los desfases al transporte.
- La condición exacta de agrupamiento se cotejó con el programa \(\texttt{caracterizar\_horaria\_2a.py}\), función \(\texttt{extract\_runs}\): \(1\leq\text{brecha}<6\) horas de estado observado bajo o igual al umbral (líneas 421–422 y 447 de la versión publicada en el expediente). El texto precisa «menos de seis horas», no «hasta seis».
- Verificar las referencias internas del capítulo 2 y las citas ya disponibles al incorporar el texto. Mantener el contraste de estaciones en ventana común, la documentación de soporte y demás detalles técnicos en el expediente original.
- Mantener la reserva 2A. No modifica el manuscrito ni autoriza acceder a concentraciones de prueba o 2021.
