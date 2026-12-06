# Informe de redacción y cotejo — Sección 3.2 del Estado del arte

**Sección:** 3.2 *De la reconstrucción atmosférica al pronóstico de composición* (`\label{sec:ea_reconstruccion_pronostico}`)  
**Estructura aprobada:** `1f7cba2` (`ESTADO_DEL_ARTE/ESTRUCTURA/CODEX/ESTRUCTURA_ESTADO_DEL_ARTE.md` y `MATRIZ_ARGUMENTAL_ESTADO_DEL_ARTE.tsv`, proposiciones `EA-EST-05` a `EA-EST-08`)  
**Manuscrito base (intacto):** `/home/dbaez/tesis_maestria` (`bde73ce`)  
**Investigación vigente:** `/home/dbaez/investigacion_tesis` (`ed06518`)  
**Directorio de entrega:** `ESTADO_DEL_ARTE/REDACCION/SECCION_02/ANTIGRAVITY/NEON/`

---

## 1. Decisiones científicas y cotejo bibliográfico directo

- **Continuidad con §3.1 y enlace con el Capítulo 2:** la sección retoma la pregunta de cierre de §3.1 y organiza la evidencia según cinco distinciones explícitas: (1) factibilidad técnica de implementación, (2) sensibilidad a meteorología, emisiones e inyección vertical, (3) concordancia diferenciada por observable (superficie, perfiles verticales y AOD), (4) reconstrucción retrospectiva y análisis frente a pronóstico operativo, y (5) desempeño por horizonte y disponibilidad efectiva de insumos en el origen de emisión. Remite sin repetir derivaciones a la cadena física `(2.209)`, a la regla de procedencia `(2.208)` y a la elegibilidad temporal `(2.213)`.
- **Antecedente paraguayo (`Recalde Acosta, 2021`):** cotejado directamente en `ciencias_atmosfericas/circulacion_regional/Recalde2021_Tesis_WRF_SMOKE_CMAQ.pdf` (pp. 66–69, 80–87 y 106–108 / PDF 81–84, 95–102 y 121–123). Se documenta la configuración WRF v4.1.5 (5 km $110\times 110$ y 1 km $111\times 111$, 33 niveles, YSU/Noah, NCEP GDAS/FNL $0{,}25^\circ$) y SMOKE–CMAQ (CB06r5, 4 días de julio de 2019, emisiones CAMS sin biogénicas). Se delimita explícitamente que acredita factibilidad y límites de inventario/duración, sin ofrecer una distribución espacial interpretable de $\mathrm{PM}_{2,5}$ en la Fig. 24 ni un cotejo pareado contra FIUNA ni documentación del ciclo operativo disponible de GDAS/FNL.
- **Concordancia superficial y sensibilidades regionales:** se cotejaron directamente los ejemplares PDF locales de `Mazzeo et al. (2018)` (subestimación media de `PBLH` de 30–40 %, acierto de categoría en 9/14 días bajo vientos observados con advertencia expresa de no comparabilidad con pronóstico operativo en p. 203, subestimación $>2\times$ el 25 de julio y brecha entre Cerro Navia y Pudahuel separadas por $1{,}8\,\mathrm{km}$ en p. 205), `Lapere et al. (2021)` ($r=0{,}77$ y $0{,}69$ en interior frente a $0{,}34$ y $0{,}25$ en costa en p. 6434; escenario sin emisiones de Santiago en p. 6438 delimitado como sensibilidad condicionada) y `Pachón et al. (2024)` (`CV > 100 %` en Santiago invernal y Ciudad de México, compensación en Ciudad de México frente a sesgo compartido $>+61\,\%$ en São Paulo y subestimación regional en Bogotá/Santiago, más los 15 días faltantes de CHIMERE en p. 7469).
- **Inyección vertical, perfiles y AOD:** se verificaron en sus PDF originales `Archer-Nicholls et al. (2015)` ($5$–$20\,\mu\mathrm{g}\,\mathrm{sm}^{-3}$ a $6$–$8\,\mathrm{km}$ frente a caída medida sobre $2$–$4\,\mathrm{km}$, reajuste de tamaño de fuego y factor de emisión $1{,}3 \to 5$, persistencia de exceso a $4$–$5\,\mathrm{km}$ y sobrestimación en fase II en pp. 549 y 562), `Reddington et al. (2019)` (subestimación de AOD incluso donde el perfil de masa se reproduce o sobrestima en Amazonia occidental e incertidumbre de $-40\,\%$ a $+90\,\%$ en AOD por higroscopicidad y humedad submalla en p. 9146), `Hodzic et al. (2007)` (correlaciones espaciales $0{,}4$–$0{,}9$ frente a MODIS/POLDER con escasa captura temporal en sitios AERONET en p. 4043) y `Forgioni et al. (2025)` (extensión de la pluma de septiembre de 2024 vía SALLJ con subestimación de AOD de $45{,}1\,\%$ frente a MODIS y $35{,}1\,\%$ frente a MERRA-2 el 2 de septiembre en p. 15, sin verificación superficial ni lavado húmedo/realimentación).
- **Pronóstico operativo, disponibilidad de insumos y desempeño por horizonte:** se cotejaron `Colette et al. (2025)` (separación análisis $D-1$ frente a pronóstico $0$–$96\,\mathrm{h}$ y persistencia de emisiones `GFAS` de $D-2$ durante los 4 días en pp. 6838–6841 y 6846) y `Li et al. (2020)` (112 configuraciones HYSPLIT, dispersión de $1000\,\mu\mathrm{g}\,\mathrm{m}^{-3}$ en Stockton el 10 de noviembre, subestimación en la segunda semana y mezcla de forzantes reanalizados y pronosticados en pp. 14–16). Para `Vara-Vela et al. (2021)` (`EA3-22`) y `Keller et al. (2021)` (`EA3-18`), cuyas versiones editoriales completas se consultaron en línea en `EA3` sin PDF local, se conservan exclusivamente las cifras verificadas en el expediente `EA3` y su registro de afirmaciones identifica expresamente dicha procedencia.
- **Trazabilidad:** el [registro de afirmaciones](REGISTRO_AFIRMACIONES_EA_03_02.tsv) reúne las 14 entradas (`EA32-01` a `EA32-14`) con localizador impreso, página física del PDF, ejemplar y límite de inferencia. Las 12 claves nuevas en [referencias propuestas](REFERENCIAS_PROPUESTAS_EA_03_02.bib) no duplican ninguna de las 85 claves vigentes de `bibliografia/referencias.bib`.

---

## 2. Prueba de composición PDF y verificación técnica

La [prueba PDF](PRUEBA_ESTADO_DEL_ARTE_03_02.pdf) se compiló mediante `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` sobre una copia temporal de `/home/dbaez/tesis_maestria` (`bde73ce`), anexando únicamente `COMPOSICION_EA_03_02.tex` al final de `capitulos/03_estado_del_arte.tex` y `REFERENCIAS_PROPUESTAS_EA_03_02.bib` al final de `bibliografia/referencias.bib`.

| Control | Resultado |
|---|---|
| PDF completo | 186 páginas (A4) |
| Sección 3.2 | Impresas 168–172 / PDF 169–173 (`\label{sec:ea_reconstruccion_pronostico}`) |
| Referencias añadidas | `[86]`–`[97]` (97 entradas totales en `main.bbl`), impresas 184–185 / PDF 185–186 |
| Remisiones cruzadas | `\eqref{eq:c7_cadena_fisica}` $\to$ `(2.209)`, `\eqref{eq:c6_regla_procedencia}` $\to$ `(2.208)` y `\eqref{eq:c7_elegibilidad}` $\to$ `(2.213)` resueltas |
| Preservación previa | Texto extraído idéntico en PDF 3–168 (Capítulo 1, Capítulo 2 y §3.1 hasta p. impresa 167); capítulos posteriores renumerados consecutivamente en la copia (Cap. 4 Metodología en p. 173 a Cap. 7 Conclusiones en p. 176) |
| Registros (`main.log`, `main.blg`) | Sin errores, sin citas ni referencias indefinidas y sin advertencias de Biber. En `main.log` aparece un único `Overfull \hbox` menor (`3.47 pt`) en la bibliografía (entrada `[97]`, sin afectar el cuerpo de §3.2) |
| Inspección visual | Rasterizadas a 150 ppp y revisadas las 7 páginas nuevas (PDF 169–173 y 185–186): maquetación limpia, márgenes regulares y citas/remisiones legibles |

El repositorio oficial `/home/dbaez/tesis_maestria` permanece intacto en `bde73ce` y no se ejecutaron *commits* en ninguno de los repositorios.
