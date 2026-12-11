# Guía de estudio personal · U01

## Cómo leer la ponencia de 2021

Empiece por objetivos y metodología, PDF 2–3. La comparación se basa en una red de sitios con diferentes condiciones locales de emisión y exposición. Localice en la figura 1 el sitio de fondo urbano, MADES, y el sitio de fondo rural, Cerrito. «Fondo» describe el tipo de emplazamiento que los autores buscaron representar. Una concentración alta allí puede reflejar múltiples procesos, entre ellos aportes cercanos o transportados.

Lea el párrafo del 18 de junio en PDF 4 y separe cuatro preguntas. ¿Qué día se señala? ¿Cuántos sitios superan el criterio? ¿Cuánto tiempo dura el episodio? ¿Qué lo produjo? El texto responde las dos primeras para PM₂,₅. Para las restantes serían necesarias series por estación y evidencia meteorológica o de fuentes adicional. La neblina puede coincidir con condiciones de dispersión que favorecen acumulación, y la humedad también puede influir en el tamaño y la señal óptica de las partículas. La coincidencia no cuantifica ninguno de esos efectos.

Inspeccione las leyendas de la figura 2, PDF 5. Cada color representa un intervalo de una superficie interpolada sobre el período anual. Trace mentalmente una línea de Cerrito a Asunción y compare las clases atravesadas. El ejercicio muestra qué aporta una representación espacial y por qué su uso para fechar un evento, inferir dónde se originó o recuperar un valor observado sería incorrecto. Vuelva a PDF 4 y contraste los dos pasajes de PM₁₀. La discrepancia enseña a conservar el informe del autor sin convertirlo en un recuento reproducido.

## Cómo leer el artículo de datos

Siga una observación desde el contador hasta el archivo. En pp. 7–8, el instrumento estima masa por volumen a partir de la dispersión óptica y de supuestos instrumentales. Un valor crudo conserva esa estimación original. En el mismo diseño, los cinco minutos separan marcas de observación y la media hora ordena los intentos de transmisión. Un corte celular puede retrasar un dato sin mover su marca de observación. La calibración de fábrica y la validación previa son datos sobre el equipo, con alcance distinto al de una comparación de referencia durante el período.

Compare las tablas 1 y 2 (pp. 5–6). Distinga PM crudo, registro regularizado a cinco minutos, PM imputado, PM corregido por humedad y AQI. Una retícula uniforme admite celdas vacías. Una interpolación introduce una estimación entre anclas. Una corrección por HR transforma la concentración estimada. Un AQI traduce concentraciones bajo reglas de agregación y puntos de corte. El mismo sello temporal puede acompañar productos con soportes diferentes.

Tome una marca de las 12:00 como ejemplo conceptual. Una ventana de 24 horas centrada abarca datos de ambos lados y una media del día civil empieza a las 00:00. El valor de una ventana centrada puede servir para estudiar retrospectivamente un episodio. Para predictibilidad a las 12:00, pregunte por separado qué valores entran en la ventana y cuándo pudo conocerse cada uno. Revise el paso 4 y después las líneas 310–339 de `CorrectionCalculation.ipynb`: el mínimo de valores válidos modifica la condición de cobertura, sin eliminar la dependencia potencial de tiempos posteriores.

## Cómo comparar resultados sin confundir estadísticas

En la tabla 3 (p. 15), compare para Cerrito en 2019 PM₁₀ medio (23,3), mediano (10,2) y desviación estándar (102,2 µg/m³). Una distribución muy dispersa puede tener una media levantada por pocos valores altos mientras el centro permanece bajo. Después compare la figura 3b y las series de AQI. Un percentil de concentraciones intradiarias, una media y una categoría AQI expresan propiedades diferentes. El pie de 3b y su eje merecen cotejo antes de dar nombre al estadístico.

Compare finalmente 2019 y 2021 teniendo en cuenta que 2019 comienza en abril. Pregúntese qué se necesitaría para atribuir una disminución a menores emisiones: meses comparables, cobertura, continuidad instrumental, meteorología y una definición estable de las series. Lo directamente descrito es el descenso en los resúmenes publicados. El año adicional y las transformaciones hacen que las dos publicaciones se complementen en cobertura y documentación sin constituir dos muestras independientes del episodio.

## Preguntas de autoevaluación

1. ¿Qué premisas permiten investigar aportes distintos del tránsito a partir de Cerrito? ¿Cuál faltaría para afirmar que Cerrito superó el criterio el 18 de junio?
2. ¿Cómo puede haber máximos anuales interpolados al norte y aun así ignorarse dónde estuvo el pico de un día?
3. ¿Por qué un archivo con filas cada cinco minutos no garantiza mediciones válidas en todas las filas ni acceso inmediato?
4. ¿Qué debe comprobarse para interpretar la media móvil o el AQI de un CSV cuando el artículo y el notebook describen operaciones diferentes?
5. ¿Qué datos adicionales permitirían comparar una emisión horaria basada solo en observaciones con otra que incorpora variables atmosféricas?

Para contrastar respuestas use el [informe](INFORME_INVESTIGACION.md) y el [registro de discrepancias](DISCREPANCIAS_Y_PENDIENTES.md).
