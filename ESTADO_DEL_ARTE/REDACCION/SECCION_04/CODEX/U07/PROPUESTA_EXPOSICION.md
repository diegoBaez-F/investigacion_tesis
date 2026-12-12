# U07 · Propuesta de exposición

Ajustes propuestos para el tramo de Aurora en §3.4. Los números entre corchetes corresponden a la memoria `c90c218`. La decisión sobre la redacción y sus citas queda pendiente de discusión y validación independiente.

## Bodnar et al. [123]

> Bodnar et al. [123] adaptaron Aurora a la predicción global de la composición atmosférica en una malla de 0,4°. La configuración de calidad del aire representa gases en distintos niveles y en columna total, así como PM₁, PM₂,₅ y PM₁₀ superficiales. El ajuste empleó el reanálisis EAC4 y los análisis CAMS. Frente a los análisis CAMS, Aurora igualó o mejoró el RMSE de los pronósticos de CAMS en el 74 % de las combinaciones de variable de composición, nivel y plazo de la Fig. 2b y en el 89 % de las variables a tres días.

Se propone retirar de este tramo el cociente de costes entre Aurora y CAMS. Si el investigador decide conservar también el cronometraje de Bodnar, la cifra de la publicación citada en Nature es aproximadamente 0,6 segundos de ejecución por hora de plazo en una A100. Los 1,1 segundos corresponden al arXiv v3. Las dos versiones, sus localizadores y los cocientes que comunican quedan registrados en el expediente.

## Li et al. [124]

> Li et al. [124] evaluaron la versión de calidad del aire de Aurora mediante pronósticos retrospectivos de 2025, iniciados con análisis CAMS en una malla global de 0,4°. Una corrida de cinco días produjo salidas cada 12 horas y requirió aproximadamente 120 segundos de inferencia en una GPU NVIDIA A6000. Los autores contrastaron los pronósticos con análisis CAMS y, por separado, con mediciones de PM₂,₅ superficial de 3540 estaciones. En China, el sesgo anual frente a las estaciones fue de +3,7 µg/m³ para Aurora y +4,2 µg/m³ para el análisis CAMS. El sesgo relativo de Aurora fue de +54,4 % en Asia Oriental de julio a septiembre y de −29,8 % en Europa de enero a marzo. El modelo tendió a suavizar los picos de concentración en los episodios evaluados.

La equivalencia de 0,03 GPU-h por corrida queda documentada como conversión de unidades. Los ejemplos regionales conservan el error porcentual de Aurora definido como sesgo medio relativo frente a estaciones. Mantener las referencias de Berlinghieri, FastCTM y d’Hondt en sus tramos respectivos. La comparación de Berlinghieri corresponde a detección y decisiones en episodios de humo, y d’Hondt estudia un aumento de resolución espacial a partir de simulaciones.

[Localizadores y evidencia](INFORME_INVESTIGACION.md)
