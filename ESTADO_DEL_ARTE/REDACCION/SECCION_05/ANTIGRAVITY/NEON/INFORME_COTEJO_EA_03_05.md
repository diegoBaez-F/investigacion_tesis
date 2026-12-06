# Informe de cotejo y confrontación crítica — Sección 3.5 del Estado del arte

## 1. Objeto, referencias de versión y alcance

- **Sección:** 3.5 *Síntesis crítica y brechas de conocimiento* (`\section{Síntesis crítica y brechas de conocimiento}`, etiqueta `sec:ea_sintesis_brechas`).
- **Versiones de referencia:** `/home/dbaez/tesis_maestria` en `be5d502` (con §§3.1–3.4 incorporadas y 125 claves en `bibliografia/referencias.bib`; no modificado) e `/home/dbaez/investigacion_tesis` en `83383e1` (estructura aprobada en `1f7cba2`).
- **Identificación de directorio y modelo:** expediente generado en el directorio solicitado `ESTADO_DEL_ARTE/REDACCION/SECCION_05/ANTIGRAVITY/NEON/`, ejecutado con **Gemini 4 Carbon High**.
- **Política bibliográfica:** las 42 fuentes y fundamentos citados en la síntesis pertenecen íntegramente a las **125 referencias ya incorporadas** en `bibliografia/referencias.bib`; conforme a la instrucción de no ampliar innecesariamente la bibliografía y generar `REFERENCIAS_PROPUESTAS_EA_03_05.bib` únicamente si fueran indispensables nuevas fuentes, no se requirió crear archivo `.bib` adicional.

## 2. Confrontación crítica de las tres brechas aprobadas en `1f7cba2` frente a §§3.1–3.4

En lugar de reproducir literalmente las proposiciones `EA-EST-17` a `EA-EST-19` de `1f7cba2`, cada brecha se sometió a contraste con la evidencia refinada y auditada de §§3.1–3.4 y `EA6`, identificando contraejemplos internos y debilidades argumentales que obligan a acotar su formulación:

### 2.1. Primera brecha (`EA-EST-17`): del transporte regional a la concentración superficial de $\mathrm{PM}_{2{,}5}$ en Paraguay

- **Dictamen:** *Se sostiene en su núcleo, pero requiere acotamiento físico y metrológico simultáneo.*
- **Contraejemplos y límites del corpus que restringen su alcance:**
  1. *No equivalencia ni garantía de señal entre columna/trayectoria y superficie:* además del desacople vertical en capas residuales o troposfera libre y la subdeterminación entre altura de inyección, factor de emisión y humedad submalla (`Mulena 2024`, `Darbyshire 2019`, `Archer-Nicholls 2015`, `Reddington 2019`), el corpus incluye contraejemplos directos donde filtros estrictos dejan correlaciones `AOD–PM2,5` bajas perdiendo la mitad de los datos (`Toth 2014`) o donde columnas satelitales (`TROPOMI`) no aportan mejora apreciable en una red urbana rala (`Aira 2026`).
  2. *Debilidad argumental explícita (confusión metrológica en el receptor):* presentar la brecha solo como «falta cuantificar cuánto humo regional llega a la superficie» pasaría por alto que los registros continuos locales de alta frecuencia (`Recalde 2026`, `Prox 2022`) provienen de contadores ópticos cuya respuesta depende de la humedad relativa y de la composición del aerosol (`Crilley 2018, 2020`, `Gramsch 2020`, neblina del 18 de junio de 2019 en `Recalde 2021`) y cuyos archivos mezclan lecturas primarias con interpolaciones y medias centradas.
- **Reformulación adoptada:** no se presupone que los indicadores regionales porten una señal horaria intensa sobre el receptor; la pregunta abierta se acota a determinar en qué regímenes meteorológicos, soportes temporales y condiciones instrumentales contienen información físicamente pertinente y metrológicamente distinguible.

### 2.2. Segunda brecha (`EA-EST-18`): valor predictivo incremental bajo información efectivamente disponible al emitir

- **Dictamen:** *Se sostiene únicamente bajo una formulación estrictamente bilateral (neutra respecto del signo del efecto).*
- **Contraejemplos y debilidades argumentales frente a nuestra línea de investigación:**
  1. *Riesgo de sesgo de confirmación:* sería científicamente inválido inferir que, una vez corregidas las limitaciones de independencia de prueba, líneas base y relojes de preprocesamiento/calibración de los antecedentes locales (`Carlés 2023, 2024`) e incorporadas variables de fuego, transporte o salidas físico-químicas bajo disponibilidad efectiva (`ecs. 2.120, 2.123, 2.208, 2.213`), el desempeño predictivo mejorará necesariamente.
  2. *Contraejemplos verificados en §§3.3–3.4:* (a) frente a referencias autorregresivas o de persistencia bien construidas sobre series sin suavizar, las ventajas de modelos no lineales pueden ser mínimas o nulas al crecer el horizonte (`Peña-Ancavil 2026`, `Aira 2026`, `Milli 2026`); (b) concatenar viento o ampliar covariables meteorológicas sin estructura o regularización puede degradar el error fuera de muestra (`Hettige 2024` Ap. A.5, `Bertrand 2023` OLS en sensibilidad); y (c) los esquemas híbridos que lograron mejoras consistentes mediante operadores espaciales sobre grafos (`AirPhyNet`) o posprocesamiento global en ventana corta (`Bertrand 2023`) **dependieron de redes espaciales densas** (decenas a cientos de estaciones), condición ausente en Asunción. Además, aun bajo protocolo común, una ablación predictiva no identifica por sí sola el mecanismo atmosférico causal (`Shmueli 2010`, `R34-21`).
- **Reformulación adoptada:** se formula como interrogante abierta tanto la magnitud como el **signo** (positivo, nulo o negativo) de la diferencia predictiva (`ec. 2.212`) bajo dependencia serial (`ec. 2.214`) sobre blancos, orígenes válidos y procedencia temporal estrictamente comparables.

### 2.3. Tercera brecha (`EA-EST-19`): transferencia, cobertura efectiva y habilidad durante episodios

- **Dictamen:** *Se sostiene, pero exige desagregar funcional de decisión, cobertura efectiva y verificador para no contradecir hallazgos parciales favorables del corpus.*
- **Contraejemplos internos que impiden generalizaciones simples:**
  1. *Inversión de desempeño según la decisión evaluada en humo:* no puede afirmarse que los modelos físico-químicos fallen uniformemente en incendios ni que los modelos estadísticos/fundacionales los superen o viceversa. En `Berlinghieri 2026`, mientras la persistencia superó a `Aurora` y varios sistemas omitieron episodios locales o generaron abundantes falsas alarmas en alertas de 24 h, tres CTM redujeron casi a la mitad la exposición horaria en exceso (`MEE`) dentro de los días con excedencia observada; y en `Qiu 2024`, los CTM sobreestimaron mega-incendios occidentales pero superaron al aprendizaje automático satelital bajo humo moderado en el este.
  2. *Divergencia entre sesgo medio, variabilidad y conservación local:* en `Li 2026`, `Aurora` logró menor sesgo medio anual contra estaciones en China que su propio maestro `CAMS` análisis, pero redujo variabilidad espacial y atenuó picos invernales; en `d'Hondt 2026`, imponer preservación exacta de medias de concentración en bloques $2\times 2$ sin corrección estructural previa agravó el error.
  3. *Distorsión por selección muestral y cobertura:* evaluar solo extremos ocurridos omite falsas alarmas (`Lerch 2017`, `Petetin 2022`), puntuar contra series suavizadas infla métricas (`Milli 2026`), y el filtrado satelital/instrumental o fallos técnicos (`Toth 2014`, `Pachón 2024`, `Díaz-Robles 2026`, `López-Restrepo 2021`) cambian la población efectivamente evaluada.
- **Reformulación adoptada:** separa explícitamente períodos, receptores, estratos de cobertura efectiva y funcionales de evaluación (error continuo, detección por umbral, temporización intradiaria e intervalos calibrados).

## 3. Delimitación epistémica y transición `TR-01` hacia Metodología

- **Ausencia de evidencia frente a evidencia de inexistencia:** el párrafo inicial explicita que esta revisión focalizada no constituye una revisión sistemática ni exhaustiva de literatura gris o desarrollos inéditos, por lo que los vacíos identificados se circunscriben estrictamente al corpus documentado y verificable.
- **Aplicación de `TR-01` y necesidad de caracterización previa de datos:** dado que la literatura descarta una familia universalmente superior y advierte que rezagos de acceso, huecos de cobertura y sensibilidad higroscópica/instrumental pueden mimetizar o enmascarar señal física, el párrafo final establece que cualquier elección metodológica posterior deberá apoyarse en teoría (capítulo 2), evidencia empírica (capítulo 3), **propiedades verificadas de los datos** o inferencias explícitas, tratando como hipótesis verificables aquellas alternativas sin respaldo suficiente. Esto justifica directamente abrir el Capítulo 4 con la caracterización científica de los registros observacionales y atmosféricos antes de fijar decisiones definitivas.

## 4. Verificación técnica de la prueba compilada

- **Entregables en `ESTADO_DEL_ARTE/REDACCION/SECCION_05/ANTIGRAVITY/NEON/`:** `COMPOSICION_EA_03_05.tex`, `REGISTRO_AFIRMACIONES_EA_03_05.tsv` (`EA35-01` a `EA35-05`), `INFORME_COTEJO_EA_03_05.md`, `PRUEBA_ESTADO_DEL_ARTE_03_05.pdf` (**203 páginas**) y `SHA256SUMS_EA_03_05.txt`.
- **Compilación XeLaTeX/Biber:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` finalizó con código `0`, resolviendo las **125 claves bibliográficas** existentes sin errores, referencias indefinidas ni `Overfull \hbox` nuevos.
- **Etiqueta e integridad del contenido anterior:** verificada `sec:ea_sintesis_brechas` (`{3.5}{184}`); la comparación textual (`pdftotext` + `diff -u`) sobre las páginas físicas 4 a 184 frente a `/home/dbaez/tesis_maestria/main.pdf` (`be5d502`) arrojó diferencia nula (`DIFF_EXIT=0`).
- **Inspección visual:** verificadas visualmente las páginas físicas `185`–`188` (páginas impresas `184`–`187`, cierre limpio del Capítulo 3 y apertura del Capítulo 4).
- **Repositorio oficial:** `/home/dbaez/tesis_maestria` permanece limpio y sin modificaciones.
