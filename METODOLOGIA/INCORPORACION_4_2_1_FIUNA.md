# Incorporación de §4.2.1. Observaciones superficiales de FIUNA

18 de diciembre de 2026. Aprobación preliminar del investigador de la consolidación, tabla y mapa. Se preservaron los originales de la propuesta, dictamen y consolidación junto con los cuatro archivos reproducibles del mapa; sus huellas coinciden con las registradas en la consolidación.

## Precisiones finales

- Caudal OPC-N2. Recalde et al. (2026), `recalde2026eadatos`, §7.2, p. impresa/PDF 7, declara un caudal nominal de 1,2 L/min sin distinguir el caudal total del de muestra en ese pasaje. Recalde Acosta (2021), `recaldeacosta2021eacmaq`, §5.1.1, p. impresa 63/PDF 78, especifica explícitamente caudal total de 1,2 L/min y caudal de muestra de 220 mL/min para el OPC-N2 de la red. Se consultaron los ejemplares locales ya disponibles, en especial `biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf`. La distinción se incorpora con su cita existente [86]. La ficha del fabricante no se recuperó nuevamente. La densidad asumida de 1,65 g/cm³ conserva la atribución a Recalde et al. (2026).
- Calibración. Se abrevia la formulación de la consolidación sin eliminar la declaración de calibración de fábrica y validación previa, la ausencia de protocolo y resultados cuantitativos publicados, la posible variación de precisión y la ausencia de certificación ofrecida por INTN al envío del artículo (Recalde et al. 2026, p. 15, Limitations).
- Estación 4. La nota de la Tabla 4.1 conserva las tres denominaciones (ponencia 2021, Fig. 1, PDF p. 3; metadatos de 2026; tesis de Recalde Acosta, p. impresa 102). Se utiliza el nombre corto Perón y el identificador 4. Se mantienen ambas ubicaciones de Cerrito y la adopción provisional de las coordenadas asociadas a 2026.
- La Tabla 4.1 y la Figura 4.2 se integran con referencias cruzadas de LaTeX. Se ajustaron encabezados y composición de las celdas de la tabla para evitar desbordamientos y se mantuvieron juntas las explicaciones de equipo y calibración. El mapa de la figura es idéntico al PDF aprobado. Los detalles de generación permanecen en FIUNA_4_2_1.

## Verificación

XeLaTeX + Biber mediante latexmk, en copia aislada. 205 páginas, 129 referencias, archivo main.bbl idéntico a la compilación de §4.1. Citas [74], [75], [86] y referencias cruzadas resueltas. Sin nuevas advertencias de composición (5 Overfull y 69 Underfull preexistentes) ni errores. Se inspeccionaron las páginas PDF 187–190, impresas 186–189. La Tabla 4.1 y la Figura 4.2 figuran en las páginas impresas 187 y 188. Se conserva la cartografía aprobada y no se incorpora figura instrumental.

PDF compilado SHA-256 `b91f1eba23de5bd4d18ecd537f322233bf6f6217829892b58f9c4c0bb8f3c8b0`. PDF anotado personal SHA-256 `b17ef7143e600cba17eaa6b14a035a560b3c7cdb7bb4b0696fc769e36aac5fae`. Figura 4.2 SHA-256 `a88411370efe7368b83b9ff39fec208db93d62985bf8cdfe1ff404997ad04bfd`.

Se reserva la evaluación de cobertura, relojes y tratamiento observacional para §4.3. Quedan diferidas las comprobaciones documentales de las bitácoras por instrumento y el archivo de metadatos del depósito. No se consultó cluster ni se iniciaron investigaciones o experimentos. Próxima acción: revisión personal de §4.2.1 antes de iniciar §4.2.2. Sincronización con cluster pendiente.

## Código LaTeX incorporado

~~~latex
\section{Fuentes de datos}

\subsection{Observaciones superficiales de FIUNA}
\label{sec:observaciones_fiuna}

La Facultad de Ingeniería de la Universidad Nacional de Asunción (FIUNA), mediante su Laboratorio de Mecánica y Energía, implementó una red de monitoreo continuo de material particulado atmosférico en el marco del proyecto PINV15--658, financiado por el Consejo Nacional de Ciencia y Tecnología (CONACYT). Su propósito fue estudiar las concentraciones superficiales de material particulado, su variabilidad espacial y temporal y su relación con las condiciones meteorológicas. El inicio operativo de la red se sitúa el 18 de abril de 2019, fecha a partir de la cual se desarrolló el primer estudio anual de las concentraciones de \(\mathrm{PM}_{2{,}5}\) y \(\mathrm{PM}_{10}\) \cite{recalde2021eamono}.

La red está constituida por once estaciones, diez distribuidas en el área metropolitana de Asunción y una situada en Cerrito, en el distrito de Benjamín Aceval, región Occidental del Paraguay. El diseño original comprende nueve emplazamientos asociados al tránsito vehicular y dos estaciones de fondo, una urbana y otra rural. La Tabla~\ref{tab:estaciones_fiuna} y la Figura~\ref{fig:estaciones_fiuna} presentan su identificación y distribución espacial a partir de las coordenadas asociadas al conjunto de datos publicado en 2026 y la clasificación funcional del diseño original \cite{recalde2021eamono}. Las separaciones entre estaciones metropolitanas se encuentran entre aproximadamente 2 y 14 km, mientras que Cerrito dista entre 32 y 43 km de ellas. Las coordenadas de Cerrito publicadas en 2021 corresponden a un punto situado aproximadamente 1,07 km de la ubicación asociada al depósito posterior. Ambas posiciones se conservan en la documentación y se utiliza provisionalmente la segunda para los análisis espaciales.

\begin{table}[!t]
  \centering
  \caption{Identificación y localización de las estaciones de la red FIUNA.}
  \label{tab:estaciones_fiuna}
  \small
  \setlength{\tabcolsep}{3pt}
  \renewcommand{\arraystretch}{1.15}
  \begin{tabular}{@{}r p{2.0cm} p{3.9cm} r r p{1.65cm} l@{}}
    \toprule
    ID & Sitio & Referencia de 2021 & Latitud (\(^{\circ}\)) & Longitud (\(^{\circ}\)) & Tipo & Archivos \\
    \midrule
    1 & {\raggedright Campus UNA\par} & {\raggedright Mcal. López y Campus UNA\par} & \(-25{,}333601\) & \(-57{,}513937\) & {\raggedright Tráfico\par} & 2020--2021 \\
    2 & {\raggedright Zona Multiplaza\par} & {\raggedright Eusebio Ayala y Defensores del Chaco\par} & \(-25{,}320145\) & \(-57{,}560500\) & {\raggedright Tráfico\par} & 2019--2021 \\
    3 & {\raggedright Acceso Sur\par} & {\raggedright Acceso Sur casi Defensores del Chaco\par} & \(-25{,}340240\) & \(-57{,}584315\) & {\raggedright Tráfico\par} & 2019--2021 \\
    4 & {\raggedright Perón\par} & {\raggedright Juan Domingo Perón y Luis María Argaña\par} & \(-25{,}328370\) & \(-57{,}627069\) & {\raggedright Tráfico\par} & 2019--2021 \\
    5 & {\raggedright Villa Morra\par} & {\raggedright Mcal. López y San Martín\par} & \(-25{,}295113\) & \(-57{,}577086\) & {\raggedright Tráfico\par} & 2019--2021 \\
    6 & {\raggedright Barrio Jara\par} & {\raggedright España y San Francisco\par} & \(-25{,}288335\) & \(-57{,}603299\) & {\raggedright Tráfico\par} & 2019--2021 \\
    7 & {\raggedright San Roque\par} & {\raggedright Cerro Corá y Brasil\par} & \(-25{,}289367\) & \(-57{,}625160\) & {\raggedright Tráfico\par} & 2019--2021 \\
    8 & {\raggedright Centro de Asunción\par} & {\raggedright Colón e Ygatimí\par} & \(-25{,}286404\) & \(-57{,}647011\) & {\raggedright Tráfico\par} & 2019--2021 \\
    9 & {\raggedright Ñu Guasu\par} & {\raggedright MADES (fondo urbano)\par} & \(-25{,}264585\) & \(-57{,}547935\) & {\raggedright Fondo urbano\par} & 2019--2021 \\
    10 & {\raggedright Botánico\par} & {\raggedright Transchaco y Dr. Semidei\par} & \(-25{,}246474\) & \(-57{,}549285\) & {\raggedright Tráfico\par} & 2019--2021 \\
    11 & {\raggedright Cerrito\par} & {\raggedright Cerrito (fondo rural)\par} & \(-24{,}954630\) & \(-57{,}544753\) & {\raggedright Fondo rural\par} & 2019--2021 \\
    \bottomrule
  \end{tabular}

  \begin{minipage}{\textwidth}
    \footnotesize
    \vspace{3pt}
    Coordenadas WGS 84 asociadas al conjunto de datos de 2026. Clasificación y referencias de emplazamiento según \cite{recalde2021eamono}. Los intervalos indican años con archivos CSV disponibles.
    En la estación 4, la ponencia de 2021 indica Juan Domingo Perón y Luis María Argaña, los metadatos indican Primero de Marzo y Perón y la tesis de Recalde Acosta menciona Félix Bogado y Gral. Santos \cite{recaldeacosta2021eacmaq}. Se conserva el identificador 4 y se adopta la denominación corta Perón.
    Cerrito carece de observaciones válidas de temperatura, humedad relativa y presión en los archivos originales.
  \end{minipage}
\end{table}

\begin{figure}[!t]
  \centering
  \includegraphics[width=\textwidth]{figuras/fig_04_estaciones_fiuna.pdf}
  \caption{Distribución espacial de las estaciones de FIUNA. (a) Localización de Cerrito y del conjunto metropolitano. El rectángulo delimita la ampliación del panel (b). Se indica además la posición de Cerrito derivada de las coordenadas publicadas en 2021. (b) Distribución e identificación de las estaciones metropolitanas según la clasificación funcional del diseño original. Elaboración propia a partir de los metadatos archivados, \cite{recalde2021eamono} y cartografía Natural Earth.}
  \label{fig:estaciones_fiuna}
\end{figure}

\begin{samepage}
Las estaciones fueron equipadas con plataformas Libelium Smart Environment Pro, provistas de contadores ópticos de partículas Alphasense OPC--N2 y sensores ambientales Libelium 9370--P. El contador óptico estima las concentraciones másicas de \(\mathrm{PM}_{1}\), \(\mathrm{PM}_{2{,}5}\) y \(\mathrm{PM}_{10}\) a partir de las partículas detectadas mediante dispersión de luz. Las especificaciones publicadas indican una densidad de partícula de \(1{,}65\,\mathrm{g\,cm}^{-3}\) para la conversión a masa \cite{recalde2026eadatos}. El OPC--N2 presenta un caudal total nominal de \(1{,}2\,\mathrm{L\,min}^{-1}\) y un caudal de muestra de \(220\,\mathrm{mL\,min}^{-1}\) \cite{recaldeacosta2021eacmaq}. El sensor ambiental registra la temperatura del aire, la humedad relativa y la presión atmosférica. Las estaciones disponen de alimentación mediante panel solar y batería, almacenamiento local en tarjeta SD y comunicación celular \cite{recalde2026eadatos}.\par
\end{samepage}

\begin{samepage}
Las concentraciones de material particulado se expresan en \(\mu\mathrm{g}\,\mathrm{m}^{-3}\), la temperatura en \({}^{\circ}\mathrm{C}\) y la humedad relativa en porcentaje. La presión corresponde a la presión barométrica local sin reducción al nivel del mar y se interpreta en hPa, de acuerdo con la escala de los valores originales y su contraste con observaciones meteorológicas y reanálisis. También se registra el nivel de carga de la batería en porcentaje. Los autores declaran calibración de fábrica y validación previa a la puesta en servicio, cuyo protocolo y resultados cuantitativos no se publican. Advierten que la precisión pudo variar durante el estudio y que el Instituto Nacional de Tecnología, Normalización y Metrología (INTN) no ofrecía certificación de calibración para estos instrumentos al momento del envío del artículo \cite{recalde2026eadatos}.\par
\end{samepage}

El sistema fue configurado para adquirir observaciones cada cinco minutos y efectuar transmisiones al servidor central cada treinta minutos. Las mediciones se acumulaban en un búfer no volátil en la tarjeta SD y se conservaban hasta la confirmación de su recepción, lo que permitía su transmisión posterior al restablecerse la conectividad. El servidor almacenaba los datos recibidos en una base MySQL \cite{recalde2026eadatos}. Los archivos publicados conservan la fecha y la hora del reloj de la estación junto con un identificador secuencial entero. Carecen de marcas temporales de recepción en el servidor, por lo que el momento efectivo de disponibilidad de cada registro no puede determinarse a partir de la hora de observación y del intervalo programado de transmisión.

La fuente primaria de las observaciones FIUNA utilizadas en esta investigación son los 32 archivos CSV originales del conjunto de datos publicado en Mendeley Data, versión 1, con DOI \href{https://doi.org/10.17632/7zxs93dv42.1}{10.17632/7zxs93dv42.1} \cite{recalde2026eadatos}. Los archivos carecen de encabezado y se encuentran organizados por año y estación en las carpetas \texttt{Datos 2019}, \texttt{Datos 2020} y \texttt{Datos 2021} del directorio \texttt{data/raw}. Cada registro contiene diez campos correspondientes al identificador, la fecha, la hora, las tres concentraciones de material particulado, la temperatura, la humedad relativa, la presión y el nivel de batería. La identificación de la estación se recupera del nombre del archivo. Los productos intermedio y final del depósito y los cuadernos computacionales publicados se emplean como antecedentes para el contraste de los procedimientos de tratamiento.

Las primeras marcas escritas en los archivos de 2019 corresponden al 1 de abril y aparecen escalonadamente en los diez emplazamientos con archivos disponibles hasta el 17 de abril. El archivo de Campus UNA correspondiente a 2019 está ausente del depósito y su serie publicada comienza el 1 de enero de 2020. Se dispone de archivos de las once estaciones para 2020 y 2021, con registros hasta el 31 de diciembre de 2021. En Cerrito, los archivos originales contienen mediciones de material particulado y carecen de observaciones válidas de temperatura, humedad relativa y presión atmosférica. El período de las observaciones finalmente utilizables y su cobertura se establecen mediante los procedimientos de reconstrucción temporal y evaluación de los registros descritos en la Sección~4.3.
~~~
