# Propuesta para la revisión de §5.3.1

## Comparación de septiembre

La [comparación espacial de GFAS](emisiones_gfas_septiembre.pdf) muestra la emisión acumulada de PM₂,₅ del 1 al 30 de septiembre de 2019, 2020 y 2024. Los tres mapas usan la misma extensión continental de Sudamérica, una malla de 0,1° y una escala cromática logarítmica común. Los límites nacionales, Asunción y la huella de WRF–CHIMERE se mantienen en la misma posición en los tres paneles.

| Septiembre | GFAS en el área continental (kt de PM₂,₅) | Dentro de WRF–CHIMERE (kt) | Fuera de WRF–CHIMERE (kt) | Fracción interior | VIIRS, días con registros | VIIRS, detecciones | VIIRS, media de la suma diaria de FRP (GW) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 773,9 | 381,9 | 392,1 | 49,3 % | 30 | 455.581 | 207,2 |
| 2020 | 640,2 | 322,1 | 318,1 | 50,3 % | 30 | 475.076 | 236,8 |
| 2024 | 1.403,4 | 606,3 | 797,1 | 43,2 % | 29 | 722.486 | 312,7 |

Las masas de GFAS representan los 30 días de cada mes. En VIIRS falta el 26 de septiembre de 2024. La media usa las fechas con registros y el recuento corresponde al catálogo disponible.

- **2019 y 2020.** Dentro de la extensión comparada, Brasil concentró el 52,5 % de la masa de septiembre de 2019 y el 69,3 % de la de 2020. En Bolivia, la masa pasó de 209,9 a 63,1 kt. En Paraguay pasó de 72,7 a 41,1 kt. Entre ambos septiembres, la masa continental de GFAS disminuyó un 17,3 % y la media de FRP de VIIRS aumentó un 14,3 %, con 30 días disponibles en ambos años. En el conjunto anual de GFAS, en cambio, 2020 superó a 2019 en masa de PM₂,₅. La comparación mensual y la anual describen períodos distintos.
- **Septiembre de 2024.** La emisión continental estimada fue 1,81 veces la de septiembre de 2019 y 2,19 veces la de 2020. Las celdas asignadas a Bolivia y Brasil reunieron el 50,1 % y el 40,1 %, respectivamente. El mapa muestra los máximos más intensos en el oriente boliviano, cerca del borde norte del dominio de simulación. La masa en el interior de WRF–CHIMERE también aumentó, hasta 606,3 kt, aunque la fracción interior bajó al 43,2 %. Tanto la masa interior como la exterior se refieren al área comparada.
- Los totales por país se refieren a las celdas incluidas en la extensión de los mapas, asignadas por su centro. Se usan para describir el desplazamiento de la distribución espacial. La contribución de las emisiones a la concentración en Asunción depende del transporte, la altura de inyección, la mezcla y la remoción.

## Variabilidad de VIIRS entre 2019 y 2025

La [figura temporal](variabilidad_viirs_2019_2025.pdf) presenta las medias mensuales de la suma diaria de potencia radiativa en el área continental y las medias anuales en esa misma área y dentro de WRF–CHIMERE. Septiembre registró la mayor media mensual en **seis de los siete años**. La excepción fue 2023, cuando noviembre alcanzó 87,7 GW frente a 74,7 GW en septiembre. La mayor media mensual de toda la serie fue septiembre de 2024, con 312,7 GW. Las medias anuales más altas fueron las de 2024 y 2020, con 68,1 y 62,5 GW, respectivamente, frente a 20,6 GW en 2025.

La comparación conjunta permite examinar dónde se concentran las emisiones estimadas durante los meses de mayor actividad radiativa, así como los cambios de orden entre años. VIIRS aporta detecciones y potencia radiativa en los pasos del satélite. GFAS estima un flujo diario de emisión mediante su propio producto de potencia radiativa y factores de emisión. La suma diaria de FRP se expresa en unidades de potencia. La masa acumulada de PM₂,₅ se expresa en unidades de masa o por superficie en el mapa.

## Figuras candidatas y pies

**Emisiones de PM₂,₅ durante septiembre de 2019, 2020 y 2024.** Emisión acumulada de GFAS v1.2 del 1 al 30 de septiembre de cada año sobre una malla común de 0,1°. Los paneles comparten extensión y escala logarítmica. El extremo inferior de la escala representa emisiones positivas menores de 0,01 t km⁻². El contorno discontinuo delimita el dominio WRF–CHIMERE y la estrella indica Asunción.

**Variabilidad mensual e interanual de la potencia radiativa observada por VIIRS S-NPP entre 2019 y 2025.** (a) Media mensual de las sumas diarias de potencia radiativa de las detecciones de incendios de vegetación en el área continental representada. El recuadro identifica septiembre y los círculos marcan meses con al menos un día sin registros. (b) Media anual de las mismas sumas diarias para el área continental y el interior de WRF–CHIMERE. Las medias se calcularon con los días con registros.

Para la revisión de §5.3.1, la figura temporal puede presentar la recurrencia estacional y su excepción en 2023. La comparación cartográfica puede seguir con el contraste de los tres septiembres, distinguiendo masa absoluta y participación dentro del dominio. Las cifras de alturas de inyección y las comparaciones entre episodios de duración desigual corresponden a sus apartados específicos.

La ponderación por masa eleva la altura media respecto de la mediana por celda en el subconjunto con estimación de altura. Para sostener una afirmación sobre qué fracción de masa se inyecta a mayor altura haría falta la distribución acumulada de masa por altura. La partición de emisiones dentro y fuera de WRF–CHIMERE describe la ubicación de la fuente.

[Evidencia y trazabilidad técnica](TRAZABILIDAD.md)
