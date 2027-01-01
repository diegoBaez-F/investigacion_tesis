# Reglas fijadas antes de cruzar con PM2,5, AOD, humo o visibilidad
Escritas el 2026-12-31 tras ver solo la distribución del paso por fuegos en una muestra de 1 de cada 40 horas. Ya se conocían las historias E01-E04 y el Spearman diario de 0,605 de septiembre de 2019; esos días están incluidos.

**Paso por fuegos.** Para cada llegada horaria (HYSPLIT guardado, 1.200 partículas, 120 h, sin recalcular): horas equivalentes que el aire estuvo bajo 2.000 m, a más de 100 km de Asunción, sobre celdas de 0,5° con al menos 5 detecciones a ±12 h de la hora en que el aire estaba allí. Detecciones: VIIRS S-NPP (confianza nominal o alta) y MODIS (confianza >= 30), solo fuego de vegetación (tipo 0). Dominio de VIIRS: 10-36,5 S, 43-74 O.
- Con paso: >= 6 h. Sin paso: < 2 h. Entre 2 y 6 h no se usa.
- Emparejamiento: llegada t con la hora de observación que empieza en t-1 h.

**Tramos, siempre separados.** T1: 2019-04-01 a 2020-04-30. T2: 2020-05-01 a 2020-12-31. Toda decisión sobre predictores sale solo de T1. Fechas en UTC.

**Viento (METAR SGAS de esa hora; el más próximo a la mitad de la hora, a <= 45 min).** Cinco clases: calma o variable (<= 1,5 m/s o VRB); norte débil (< 4 m/s) y norte fuerte (>= 4), rumbo 270-90; sur débil y sur fuerte, rumbo 90-270.

**A1. PM2,5.** Núcleo = mediana de estaciones 2 a 10, media horaria con >= 6 lecturas, al menos 5 estaciones. Estratos: año-mes x bloque de 3 h x viento; un estrato cuenta con >= 2 horas en cada grupo. Estadístico: diferencia de la media de ln(max(PM2,5; 0,5)) con y sin paso, promediada con peso n1 n0/(n1+n0); se expresa como cociente.
**A2. AOD.** Mediana MODIS QA 3 a < 50 km, >= 10 píxeles, cada pasada. Estratos: año-mes x (calma, norte, sur); >= 1 pasada en cada grupo. Diferencia de AOD con los mismos pesos.
**Control.** Lo mismo con los fuegos del otro año en la misma fecha (2019 <-> 2020). Si el control da un efecto parecido, el resultado se explica por la ruta o la época y no por los fuegos de esos días. Se informa la diferencia real - control.

**B. Índice de humo (serie GFAS x HYSPLIT, solo su orden) frente a humo observado, sin PM2,5.**
- B1: partes con humo (FU) frente a partes sin FU. AUC general y AUC dentro de estratos mes x bloque de 3 h x viento (pares del mismo estrato).
- B2: visibilidad < 8 km frente a >= 10 km, en horas sin precipitación, tormenta, niebla o polvo y con humedad < 70 %. Mismas AUC.
- B3: AOD, Spearman general y Spearman con rangos dentro de cada mes.
- AUC 0,5 = sin relación.

**Incertidumbre.** Remuestreo de bloques de 5 días consecutivos, 2.000 repeticiones, intervalo percentil del 95 %. Se dice que hay diferencia solo si el intervalo excluye 1 (cociente), 0 (diferencia, Spearman) o 0,5 (AUC).

**Sensibilidades (se informan todas, no cambian la principal).** (i) >= 1 detección, umbrales 15 h y 8 h; (ii) umbrales 8 h y 1 h; (iii) sin separar viento; (iv) PM2,5 solo de 12 a 17 h locales; (v) bloques de 10 días.

Es asociación, no causa, y no estima ninguna fracción de humo.
