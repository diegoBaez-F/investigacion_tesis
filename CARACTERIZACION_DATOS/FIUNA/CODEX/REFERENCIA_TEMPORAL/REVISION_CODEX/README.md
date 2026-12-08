# Revisión independiente de la referencia temporal FIUNA

## Estado recibido y trazabilidad

Pasaron las 27 comprobaciones del manifiesto original de Carbon y el cotejo independiente de los 67 insumos, incluidos 32 CSV y 24 NetCDF. Se leyeron los informes y las implementaciones. La extracción de insumos, las líneas de eventos, el contraste global de desfases enteros y las figuras estaban materializados. El borrador de Carbon sobre desfases subhorarios solo conservaba los óptimos por régimen. Faltaban los perfiles, sus soportes comparables, las sensibilidades a la variable y la agregación y una evaluación de estabilidad temporal. Esta revisión produce sus propias salidas y conserva todas las huellas originales.

## Procedencia de los hallazgos estructurales

| Hallazgo | Procedencia | Comprobación y alcance |
|---|---|---|
| PM₁₀ con codificación ambigua | Investigador y ChatGPT, antes de Carbon | Los 94 textos tienen patrón X.XXX.XXX. Retener las últimas tres cifras como decimales y suprimir el primer punto da valores candidatos entre 1006,659 y 3795,760. Las dos lecturas extremas son de Estacion11 y carecen de HR cruda. En los 78 casos con HR presente hay 31,1–100 %. Por tanto, la coincidencia con humedad de saturación no caracteriza todo el conjunto. Se conserva texto, candidato, línea y contexto. La regla de decodificación y la validez física del número requieren evidencia separada. |
| Bloques de marzo 2020 y 2021 | Investigador y ChatGPT, antes de Carbon | 22 bloques, 528 filas consecutivas por ID y marca interna. Cada bloque tiene 24 marcas, entrada de +65 min y salida de −55 min, ambas con ΔID=1. Aplicar −60 min a esas filas solamente deja 12 colisiones menos y 12 posiciones vacías menos por bloque. Son 264 observaciones potencialmente recuperables frente a deduplicación por fecha, y 264 vacíos inducidos por la codificación de hora. El control preserva cada fila y se limita a la ventana local. |
| Adelantos de octubre y retrocesos de 2021 | Investigador y ChatGPT, antes de Carbon | Se confirman 33 transiciones de +65 min/ΔID=1 en las ventanas de octubre y once de −55 min/ΔID=1 el 29/03/2021. De los 33 adelantos, 32 se usan como cortes estacionales. Estacion1 carece de archivo de 2019. Estacion11 registra dos adelantos el 08/10/2019, separados por un retroceso intermedio; Carbon selecciona el segundo. No se debe suavizar el episodio ni atribuirlo a un procedimiento de sincronización identificado. |
| Evento del 23/03/2020 | Carbon, posterior a búsqueda previa sin identificación; Codex lo cotejó en el crudo | Los once pares exactos se encuentran por línea/ID: +5 min escritos con ΔID=13. Si la sucesión de ID mantiene el paso de 5 min, hay discrepancia de −60 min. Con el corte candidato el intervalo pasa a 65 min y quedan 12 posiciones vacías. La meteorología coincide con un cambio de régimen horario como interpretación de conjunto. Ni el ID ni ese contraste determinan la duración física por sí solos, y siguen abiertas omisión de lecturas, almacenamiento, transmisión o reasignación. |
| Ciclos de noviembre 2020 | Investigador y ChatGPT, antes de Carbon | Se localizaron 886 enlaces consecutivos de ciclo de 45 min entre las once estaciones con bloques de seis marcas presentes y tres ausentes, según el criterio estricto del script. Se cuentan enlaces y no episodios independientes. El patrón de exportación no identifica su causa. |

Localizadores: tablas de bloques y cortes verificadas, marzo2020_id, tokens_pm10 y noviembre2020_ciclos. Los recuentos comparan marcas y no califican concentraciones.

## Ajustes enteros y sensibilidad a soporte

Localizar el reloj escrito directamente como America/Asuncion descarta exactamente 627 filas con fecha interpretable. Antes de descartar duplicados, la reconstrucción por tramos conserva todas las filas fechadas e incorpora una marca candidata sin sobrescribir el campo original. Todavía hay **3.866 duplicados excedentes y 39 retrocesos** al evaluar por archivo tras la corrección candidata. La biyección comprobada se limita a los 22 bloques y a los contrastes locales, mientras el producto completo requerirá política de duplicados y registro de exclusiones. Se consignaron 4.256 duplicados excedentes bajo hora civil después de localizar. Las 12 posiciones del evento enmascarado son ausencia de registros en la hipótesis candidata, sin atribución del origen del hueco.

El contraste global de Carbon controla el mismo conjunto de identificadores FIUNA contemporáneos y disponibilidad de la referencia para las seis hipótesis. En diferencias de una hora, el identificador anterior puede cambiar entre hipótesis alrededor de un corte, aunque el contemporáneo coincida. El control adicional de tres estaciones exige también identidad del anterior para diferencias puntuales. Para medias se exige una ventana completa sin interpolación, pero sus filas integrantes pueden diferir en los cortes. Los tres esquemas son hora exacta, media con centro −2,5 min y media etiquetada a la izquierda con centro +27,5 min. El sesgo de fase es un efecto de la asignación representativa del intervalo, no una característica del reloj.

En la ventana de divergencia de marzo 2020, el candidato de Carbon vence a la hora civil en 20 de 24 comparaciones puntuales del control de E4/E8/E9 (tres estaciones, dos referencias, cuatro variables) y pierde cuatro. En la media centrada vence 21, y con la media a la izquierda vence siete. En 3 de octubre gana ocho, empata ocho y pierde ocho bajo comparación puntual. En el control de los bloques de dos horas, los niveles disponen de muy pocas observaciones; con diferencias, la exigencia de un mismo antecedente puede vaciar el soporte. En dos puntos centrados una inversión exacta de Pearson o ±1 aporta poca evidencia adicional. La fuerza central en esos bloques es la consistencia simultánea de ID, marcas, extremos y cobertura, no el signo de una correlación.

El TSV global de Carbon no contiene resultados para el DINAC sin modelo, pese a la afirmación de que conserva el orden. Su CSV tiene UTC explícito y el script cruza con UTC sin etiqueta. Se comprobó esa incompatibilidad y se normalizaron explícitamente ambas representaciones en el nuevo contraste. El TSV global tampoco incluye la sensibilidad marcada como «solo SYNOP». Con una referencia limitada a múltiplos de tres horas y desplazamientos de una hora distintos, la intersección estricta de las seis hipótesis es vacía. Una comprobación válida puede anclar las horas de referencia o usar diferencias desde el mismo conjunto de filas con otro diseño, pero no anunciar resultados de ese cruce vacío.

Los valores publicados sí respaldan las comparaciones globales con ERA5 de celda cercana y bilineal y con el DINAC completo. Por ejemplo, en ERA5 de celda cercana 2019–2020 el error de presión en anomalías es 0,5643 hPa para el candidato y 0,5659 para Asunción. En DINAC de 2019–2021 la presión y temperatura en nivel favorecen el desplazamiento constante +4 h frente al candidato, y el contraste de octubre del 2020 en Estacion8–9 frente a ERA5 favorece al candidato en ΔT pero favorece Asunción en T de nivel. Estas diferencias se conservan explícitamente. El bootstrap diario independiente de Carbon trata días como intercambiables y no conserva dependencia entre días; tampoco reestima el centrado en cada réplica. Las cifras de error son descriptivas. No se usan sus intervalos como prueba concluyente de un reloj.

## Contraste subhorario

El desplazamiento es residual al candidato horario y el signo positivo se suma a la hora UTC candidata de FIUNA. Se evalúa la función completa de RMSE en −60 a +80 min cada 5 min. Las variables son presión y temperatura centradas dentro del período, y sus diferencias a una hora sin centrar. Se comparan mes y régimen, DINAC completo y sin modelo, ERA5 de celda y bilineal y FIUNA Estacion10. Estacion10 es comparador relativo y no reloj patrón. Estacion11 carece de presión y temperatura crudas. Las variables ERA5 disponibles para 2021 en los directorios inspeccionados correspondían a altura de capa límite, sin serie 2021 de presión y temperatura utilizable en este contraste.

- La comparación principal usa **las mismas horas de referencia** para todos los desplazamientos dentro de un perfil y requiere soporte finito completo. Las filas FIUNA varían porque representan horas candidatas distintas del reloj.
- El control de **identidad FIUNA fija** compara exactamente las mismas filas crudas frente a una referencia horaria interpolada solo entre horas consecutivas válidas. Cambia el objeto de referencia, y por eso su resultado se interpreta como sensibilidad a la interpolación, nunca como observación de cinco minutos.
- Las medias centrada e izquierda se calculan sobre doce marcas de FIUNA consecutivas con cobertura completa. Se conservan sus perfiles como control de fase.
- La variabilidad meteorológica se estudia separando jornadas con desviación intradiaria de la referencia por encima o debajo de la mediana del régimen. No se interpreta como clasificación causal de un fenómeno meteorológico concreto.
- Se registra el soporte propio y común. No se comparan errores de distintas unidades ni de esquemas con distinto soporte como si estimaran la misma magnitud. La anchura práctica es la amplitud de puntos con RMSE a no más de 1 % del mínimo. Es una tolerancia exploratoria, no un nivel de confianza.
- Los remuestreos apareados de bloques consecutivos de 3 y 7 días en meses y de 7 y 14 días en regímenes refijan el centrado en cada réplica. Se registran percentiles del argmínimo, mejora de RMSE respecto a cero en el candidato observado y conjunto compatible aproximado usando la máxima desviación de diferencias en la rejilla. Estos resultados son análisis de estabilidad por condición y serie, no intervalos calibrados para el desfase físico ni multiplicidad transversal resuelta. Conservan dependencia dentro de bloque y no requieren independencia de filas, pero los supuestos para inferencia nominal no se verifican.

## Figuras y precisión de las leyendas

Se inspeccionaron de nuevo las cinco figuras originales. Se conservan sus archivos por trazabilidad.

1. **Figura 01.** La frecuencia de valores decimales en DINAC se alterna con la hora, y las banderas B y D se distribuyen de forma desigual en 2019–2020. El panel b es el ciclo medio de niveles de presión por hora, no una medición separada del efecto QFF/QNH ni una serie de diferencias horarias. Sin recuperar reportes sinópticos originales y su transformación, el mecanismo QFF/QNH, el tamaño de su efecto y la interpretación de causas quedan como hipótesis.
2. **Figura 02.** Se conserva la sensibilidad y se entrega el panel 02f con título en dos líneas y la misma serie de valores. Se distingue el centro de los intervalos de la etiqueta. La comparación entre esquemas no garantiza que sus soportes sean iguales.
3. **Figura 03.** La nueva figura usa «desplazamientos estimados» y perfiles completos; se retiran la atribución categórica al RTC y las tasas de deriva de su lectura vigente. La búsqueda discrimina alineaciones entre señales, que pueden divergir por diferencias meteorológicas, representatividad, procedencia y convenciones temporales.
4. **Figura 04.** Las líneas de corte de 2020 se verificaron independientemente. En la lectura de c, 05:45 para E9 y 15:50 para E4 son las marcas **anteriores** al salto. Las marcas nuevas son 06:50 del 02/10 y 16:55 del 04/10 respectivamente. En la hipótesis candidata, estas nuevas marcas se anotan 09:50 y 19:55 UTC. En b, el +4 h de E4 empieza en la nueva marca escrita de las 13:00 del 23/03, etiquetada 17:00 UTC por el candidato. En a, 05:00–06:55 UTC es la asignación según el candidato y no una verificación instrumental del instante. Las curvas de la figura se centran sobre sus propios puntos y son ilustrativas; los controles apareados están en el TSV de ventanas.
5. **Figura 05.** Conservar ambos sentidos de la evidencia. Por ejemplo, en ΔT de DINAC el candidato empeora en la divergencia de marzo de 2020 (1,675 a 1,812 °C/h) y ligeramente en marzo de 2021 (0,584 a 0,588 °C/h), aunque en presión frente a ERA5 mejora durante la divergencia de 2020. El rótulo de deriva RTC de la figura original se lee como interpretación no confirmada.

## Resultados de los perfiles y decisión subhoraria

El control produjo 9.086 perfiles con 29 candidatos y 6.500 combinaciones de perfil y longitud de bloque con remuestreo. Se aplicaron 399 réplicas por combinación. Los huecos en la evolución mensual indican soporte insuficiente (mínimo de 80 horas comunes para el perfil), especialmente cuando la periodicidad de ausencias impide completar todo el barrido. Los gráficos dejan esos meses abiertos. Una comparación que use horas distintas por candidato puede obtener más puntos, pero estima otra cantidad.

| Sensibilidad mensual | Resultado sobre pares comparables de perfiles |
|---|---|
| DINAC frente a ERA5 cercano | Diferencia absoluta mediana de 10 min. En 215 de 636 pares supera 15 min y en 95 supera 30 min. Son niveles y cambios de presión y temperatura combinados, sin sumar errores de unidades distintas. |
| DINAC completo frente a DINAC sin modelo (2019–2020) | Diferencia mediana absoluta de 0 min. Solo 1 de 636 pares supera 15 min en este control. Los soportes se fijan dentro de cada perfil y pueden diferir entre referencias. |
| ERA5 celda frente a bilineal | Diferencia mediana absoluta de 0 min. Cinco de 636 pares superan 15 min. Comparten el mismo reanálisis. |
| Nivel de presión frente a nivel de temperatura | Diferencia mediana absoluta de 10 min. En 138 de 1.007 pares supera 15 min. |
| Temperatura de nivel frente a su cambio horario | Diferencia mediana absoluta de 10 min. En 238 de 999 pares supera 15 min y en 101 supera 30 min. |
| Hora exacta frente a media centrada o izquierda | Mediana absoluta de 5 min con media centrada y 25 min con etiqueta izquierda. En el último caso, 852 de 876 pares superan 15 min. |
| Hora fija de referencia frente a fila FIUNA fija con referencia lineal | Diferencia absoluta mediana de 5 min. 37 de 876 pares superan 15 min. |
| Estratos de baja y alta variabilidad diaria por régimen | Diferencia absoluta mediana de 5 min. 47 de 387 pares superan 15 min y 7 superan 30 min. |

En presión mensual, la amplitud mediana de la zona de RMSE dentro de 1 % del mínimo es 15 min frente a DINAC y 5 min frente a ERA5. Con bloques de siete días, la envolvente simultánea aproximada mediana alcanza **60 y 50 min**, respectivamente. Incluye cero en 186/266 perfiles frente a DINAC y 139/146 frente a ERA5. Los percentiles del óptimo suelen ser más estrechos que esa envolvente, y pueden existir ganancias descriptivas respecto de cero. Por ejemplo, en E4 de diciembre 2020, presión contra DINAC, el óptimo remuestreado se concentra entre 20 y 65 min, mientras la envolvente del perfil alcanza 0–80 min. El objetivo, los días y la referencia forman parte del estimando. La rejilla de 5 min fija la resolución de búsqueda, no la precisión de un reloj ni un error instrumental de ±5 min.

**Verano 2020–2021.** Entre diciembre y enero caen los óptimos de ΔP contra DINAC en 8 de 10 estaciones (cambio mediano −12,5 min), y en 7 de 10 al comparar diciembre con febrero (−15 min). En nivel de presión solo caen 2 de 10 y 1 de 10, respectivamente. El cambio de temperatura contra DINAC tiene cambio mediano positivo (+12,5 y +15 min). Frente a Estacion10 se encuentran caídas de ΔP en 5 de 9 estaciones en enero y de ΔT en 6 de 9, ambas con mediana de −5 min. Hay evidencia de reducciones coetáneas en algunos contrastes. El cambio de nivel no reproduce el patrón uniforme y falta una segunda referencia absoluta de presión y temperatura para enero–febrero de 2021. Como contrapunto, entre diciembre de 2019 y de 2021, el óptimo de presión crece en 8 de las 9 estaciones comparables con DINAC, con mediana de +15 min. Frente a E10 crece en las ocho comparables, con mediana de +17,5 min. Puede haber evolución tanto absoluta como relativa de las alineaciones, sin identificación del mecanismo.

**Decisión.** Hay capacidad para detectar un desfase de fase inferior a una hora en ciertos contrastes, pero insuficiente estabilidad entre referencias, variables y condiciones para asignar un desplazamiento físico preciso a cada observación. La hipótesis RTC no es necesaria para explicar los resultados y no se dispone de telemetría, registros de sincronización o recepción que la verifiquen. Conservar los desfases subhorarios como incertidumbre observacional. Las curvas de error permiten analizar en etapas posteriores cuánto cambia una conclusión al variar la alineación, sin aplicar una corrección continua a los datos.

## Propuesta metodológica para la discusión

| Estatus | Regla o cuestión | Trazabilidad exigible |
|---|---|---|
| Suficientemente fundamentada | Preservar texto, ID, archivo y línea. Señalar duplicados y secuencias ausentes sin imputar. Tratar la retícula civil como hipótesis y no descartar filas válidas solo por divergencia con su reloj. | Tabla separada de reloj escrito y marca candidata. Informe de filas y soporte por cada decisión. |
| Suficientemente fundamentada en el plano estructural | Identificar las 528 filas de los 22 bloques y demostrar su corrección local por −60 min. | Conservar marca escrita, ajuste explícito y cotejo de entradas, salidas y biyección local. La asignación UTC final depende del régimen. |
| Provisional | Usar los cortes candidatos +3/+4 h por estación para un contraste futuro y la primera fila solo como convención de sensibilidad. En marzo de 2020 guardar el hueco candidato de 12 marcas por estación como tal. | Comparar con la hora civil y conservar líneas límite. La evidencia del corte no identifica los 12 instantes del proceso no exportados. |
| Provisional | Mantener interpretación candidata del PM₁₀ con tres decimales en un campo independiente. | Separar decodificación, validez instrumental y posible uso. Los 94 textos permanecen íntegros. |
| Hipótesis abiertas | Deriva física RTC, ajustes manuales o remotos, procedencia QFF/QNH, origen de las ausencias de 45 min y del salto de ID. | Requieren documentación de firmware/adquisición o fuentes meteorológicas originalizadas. |
| Incertidumbre a propagar | Alineación subhoraria, reloj de recepción y soporte exacto, incluidas las horas de borde. Estacion11 solo tiene evidencia estructural y carece de cotejo meteorológico propio. | Evaluar sensibilidad con ventanas, esquemas y referencias, sin reemplazar marcas físicas por argmínimos del RMSE. |

## Reproducción

Desde REVISION_CODEX con el Python de env_asu y una salida aislada que no sea el directorio original de Carbon:

~~~sh
carbon=$(realpath ..)
salida=$(mktemp -d)
python -B auditar_estructura.py "$carbon" "$salida/tablas"
OPENBLAS_NUM_THREADS=1 python -B contrastar_subhora.py "$carbon" "$salida/tablas"
OPENBLAS_NUM_THREADS=1 python -B cotejar_ventanas.py "$carbon" "$salida/tablas"
MPLCONFIGDIR="$salida/mpl" python -B resumir_y_graficar.py "$carbon" "$salida"
~~~

Los perfiles archivados están comprimidos por estación. Las tablas de mínimos, soporte, remuestreos y síntesis se conservan en TSV. La auditoría no genera un producto de observaciones corregidas.
