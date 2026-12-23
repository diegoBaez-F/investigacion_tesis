# Guía de exposición oral — 10 minutos

**Tema:** avance de las quince simulaciones WRF–CHIMERE de 2019–2020.  
**Idea central:** la cobertura computacional está terminada; la evaluación científica comparativa continúa.

| Tiempo | Bloque | Mensaje para exponer |
|---|---|---|
| 0:00–1:00 | Motivación | Los incendios y la meteorología regional afectan la distribución de partículas y gases en Paraguay. La pregunta es cómo se relacionan fuentes, circulación y concentraciones durante episodios distintos. |
| 1:00–2:30 | Metodología | FNL alimenta WPS y WRF; WRF proporciona meteorología horaria a CHIMERE. CAMS-GLOB-ANT y GFAS se procesan por separado; LMDz/GOCART aporta condiciones de frontera. CHIMERE calcula química, aerosoles, transporte y deposición en una malla regional de 9 km. Mostrar el mapa del dominio. |
| 2:30–3:45 | Los 15 episodios | E01–E08 se inician en 2019 y E09–E15 en 2020. Hay ventanas de 7–33 días; E03 y E04 comparten el 12/09/2019. Aclarar que 145 días-episodio equivalen a 144 días distintos. |
| 3:45–5:15 | Avance de ejecución | WRF y CHIMERE cubren los quince intervalos. Hay 160 archivos WRF al sumar los episodios, incluidos los cierres, y 144 archivos físicos de concentraciones CHIMERE. Cada archivo químico contiene 24 horas verificadas. La finalización computacional no implica concordancia con observaciones. |
| 5:15–7:15 | Resultados disponibles | Hay campos horarios de PM₂,₅, NO₂, CO, O₃ y aerosoles; PM₂,₅ 3D para cada episodio; mapas y series meteorológicas para casos seleccionados. Mostrar un mapa E03 como *ejemplo de producto simulado*, sin atribuir causalidad ni validez observacional. Mencionar que algunos valores extremos, especialmente en diagnósticos E12, requieren control de calidad. |
| 7:15–8:45 | Próximos pasos | Normalizar mapas, series y métricas entre episodios. Inventariar observaciones 2019–2020; emparejar espacial y temporalmente; revisar extremos y representar la cobertura satelital/vertical correctamente. Formalizar el criterio de selección de cada episodio. |
| 8:45–10:00 | Cierre y preguntas | Conclusión: contamos con una base horaria completa para el análisis, pero todavía no con una validación sistemática de los quince casos. La siguiente decisión del orientador es priorizar variables, episodios y fuentes observacionales para una primera comparación homogénea. |

## Tres cifras que conviene recordar

- **15/15** episodios con cobertura WRF y CHIMERE.
- **145 días-episodio** de simulación, **144 días cronológicos** por el solapamiento E03/E04.
- **3.480 horas-episodio** y **3.456 horas distintas** de productos químicos horarios.

## Respuesta preparada ante preguntas frecuentes

**¿Los modelos ya están validados?** No para este conjunto completo de 2019–2020. Verificamos continuidad y legibilidad de los productos; faltan observaciones emparejadas y métricas homogéneas.

**¿GFAS representa todas las emisiones?** No. GFAS alimenta la componente de incendios; CAMS-GLOB-ANT aporta emisiones antropogénicas y el modelo considera otras fuentes/procesos según la configuración.

**¿Por qué 145 bloques pero 144 archivos distintos?** E03 y E04 comparten el bloque del 12 de septiembre de 2019. La cobertura cuenta para ambos experimentos, mientras el archivo físico y el tiempo cronológico se contabilizan una sola vez.
