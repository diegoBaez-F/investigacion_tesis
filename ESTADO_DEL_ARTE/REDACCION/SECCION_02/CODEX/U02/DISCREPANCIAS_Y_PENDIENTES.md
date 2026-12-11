# U02 · Discrepancias y cuestiones pendientes

Base del manuscrito `6117edd08fab83b167950a050b02af9bdbd6dcbf`. La matriz registra 20 afirmaciones en §3.2, pp. impresas 169–170 / PDF 170–171, y §3.5, p. impresa 183 / PDF 184. Cuatro quedan confirmadas, nueve confirmadas con precisión de alcance, cuatro como interpretaciones propias sustentadas, una como interpretación insuficientemente sustentada, una como error de atribución o contenido y una pendiente por falta de evidencia.

## Discrepancias que afectan la exposición

| Afirmación | Evidencia y dictamen | Tratamiento propuesto |
|---|---|---|
| U02-05. La simulación cubrió cuatro días. | §6.1, pp. 85–86 / PDF 100–101, describe cuatro días y presenta un corte para cada fecha, del 1 al 4 de julio. No hay archivos o bitácora que acrediten cuatro días completos. | Especificar las fechas de los cortes. Mantener pendiente la cobertura horaria efectiva y la duración de la ejecución. |
| U02-08. Omisión biogénica por «incompatibilidad». | §5.3.2, p. 72 / PDF 87, y §6.1, p. 87 / PDF 102, explican que convertir las rejillas requería tratamientos adicionales. El manuscrito convierte una restricción de preprocesamiento en una incompatibilidad no establecida por la fuente. | Explicar la decisión por la necesidad de armonizar las resoluciones y su coste de trabajo. No atribuir al inventario biogénico una variación de concentración que la tesis no estima. |
| U02-09–10. Salidas químicas y figura de PM₂,₅. | Figs. 16–23, pp. 81–85 / PDF 96–100, contienen resultados de especies de aerosol. La Fig. 24, p. 86 / PDF 101, muestra cuatro paneles grises sin gradientes legibles y su pie llama emisiones a concentraciones. | Describir las especies representadas y circunscribir el dictamen espacial a la figura. Una inspección de los NetCDF y del gráfico original permitiría distinguir valores, máscara y redondeo. |
| U02-11–13, U02-16 y U02-20. Validación con FIUNA. | Resumen, §6.4, pp. 102–105 / PDF 117–120, y §7, p. 108 / PDF 123. El resumen declara una comparación. Los resultados muestran análisis de las observaciones y relaciones cualitativas con meteorología o emisiones. No se recuperaron pares ni métricas de concentración química por receptor. | Describir el contraste cualitativo y su alcance documental. Reservar el procedimiento para cuantificar sesgo y error para nuestra metodología. |
| U02-14. Ventana de disponibilidad GDAS/FNL. | §5.2, pp. 66–69 / PDF 81–84. La colección incluye análisis finales y pronósticos. La tesis no proporciona un inventario de GRIB ni una bitácora de recepción. | Presentar el forzamiento declarado para el estudio retrospectivo. Reservar disponibilidad al emitir para nuestro diseño prospectivo. |
| U02-19. Factibilidad técnica «parcial» en §3.5. | §§5.4–5.5, pp. 76–77 / PDF 91–92, y §§6–7 aportan evidencia de instalación, preparación y enlace, junto con productos de los tres eslabones. | Discutir en la revisión de la síntesis una mención a la implementación local y al alcance de sus resultados químicos. |

## Diferencias de rótulo y alcance en la publicación

- Fig. 13, p. 67 / PDF 82. El pie escribe km² donde los métodos indican espaciamiento en km. Las dos dimensiones en planta se expresan en prosa como «horizontales» y «verticales», mientras la tabla 4 declara 33 niveles verticales. Para la exposición bastan los espaciamientos de 5 km y 1 km y el centrado del interior.
- Tabla 5, p. 73 / PDF 88. La fila final rotula `ncks` y el ejemplo usa `ncap2`. La adaptación de longitudes está documentada. Los scripts y el origen exacto de las unidades del inventario usado siguen pendientes.
- Tabla 6 y discusión de modos, pp. 77–81 / PDF 92–96. La prosa asimila acumulación a grueso al compararla con Aitken. La tabla distingue acumulación, Aitken y grueso. Para estudiar la química conviene mantener esa clasificación y hacer explícito que las fracciones presentadas para PM₂,₅ son una parametrización, no una medición local.
- Fig. 49, p. 103 / PDF 118. El título del mapa dice MP2.5 y el pie dice MP10. Fig. 50, p. 104 / PDF 119. Incluye PM₁₀, PM₂,₅, temperatura y humedad de la estación 9. Su pie usa «emisiones» para datos observacionales de material particulado.
- Ventanas temporales. Julio de 2019 se discute como foco del caso químico, seis meses de 2019 corresponden a capítulos de resultados meteorológicos y preparación de emisiones, y §6.3 declara un año para WRF. Los archivos no están disponibles para establecer series completas y comparables de los tres productos.
- Procedencia. RI-CONACYT informa 130 páginas y un archivo de 6.282 Mb bajo embargo. El ejemplar local tiene 133 páginas PDF y 7 030 189 bytes. La coincidencia de identidad bibliográfica se establece por título, autoría y fecha. La correspondencia de versiones PDF queda abierta.

## Cuestiones para el investigador y la segunda lectura

1. Decidir si la descripción gráfica de PM₂,₅ debe quedar en el párrafo del antecedente o si basta presentar el carácter preliminar de los resultados químicos. Discutir la precisión adecuada sobre el contraste con FIUNA.
2. Confirmar qué combinación de resoluciones, preparación del inventario y resultados sectoriales conviene conservar en §3.2. En §3.5 queda pendiente la relación de este antecedente con la caracterización de la influencia del transporte regional.
3. Si se considera científicamente necesario reconstruir la ejecución, localizar los `namelist`, registros de SMOKE, MCIP y CCTM, cabeceras NetCDF, versiones de inventario y perfiles de frontera. Estos materiales permitirían comprobar la malla química, la duración y continuidad, el reinicio, las salidas efectivas y los recursos. La evidencia actual no establece qué dificultad determinó el aspecto de la Fig. 24.
4. Atribución por fuente, sensibilidad a resolución y evaluación predictiva ex ante constituyen preguntas de nuestra investigación. El informe registra las observaciones metodológicas para valorar su futura pertinencia.

La exposición es una propuesta para discusión. U02 queda pendiente de validación independiente y aprobación del investigador.
