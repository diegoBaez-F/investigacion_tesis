# Registro de búsqueda y fuentes R03

Fecha 18/12/2026. Se parte de R01, R02, B04–B06, consolidaciones U06–U07, §3.4 de la memoria, inventario C7 y EA3. Los resultados de ARGENCON se recuperaron del cotejo anterior y del registro de R01. No se reauditaron fuentes consolidadas. Se contrastaron nuevos DOI y autores contra el archivo bibliográfico y el árbol main del repositorio de investigación mediante búsqueda literal. Para Dong, Pappa, Xu, Chimla y Djalalova no se localizaron sus DOI en dicho árbol. Ye se incorpora como referencia complementaria física, sin afirmar que sea un antecedente inédito del corpus.

## Consultas ejecutadas

| Consulta | Resultado y tratamiento |
|---|---|
| "Machine Learning Bias Correction of HRRR-Smoke Surface PM2.5 Forecasts" Dong Alaska wildfire 2026 | Editorial ACS y NOAA; fuente prioritaria. |
| "5c00409" pdf Dong HRRR smoke training testing CNN1D forecast Alaska supporting information; Dong Mao Alaska HRRR Smoke machine learning bias correction CNN1D training 2022 2023 2024 pdf; "Machine Learning Bias Correction" "HRRR-Smoke" supporting information figshare | Registro NOAA, manuscrito aceptado completo. |
| wildfire smoke surface PM2.5 forecast machine learning bias correction chemical transport model hourly vertical plume independent fire events | Ye et al., intercomparación física de Williams Flats, pertinente para interpretar discrepancias de AOD/superficie. |
| PM2.5 chemical transport model machine learning residual bias correction hourly forecast persistence independent stations forecast wildfire smoke | Xu y Chimla et al., selección por residuo e integración. |
| Forecasting Particulate Pollution in an Urban Area From Copernicus to Sub-Km Scale analog ensemble LSTM forecast | Pappa y Kioutsioukis, retomado de R02. |
| "Machine learning based bias correction for numerical chemical transport models" training testing PM2.5 residual forecast | Catálogo TU Delft y editorial, acceso a resumen. |
| hourly PM2.5 forecast correction machine learning CMAQ residual forecast persistence lead time training independent wildfire postprocessing bias correction | Djalalova et al. y nota NOAA sobre sesgo en episodios con pocos análogos. |
| "PM2.5 analog forecast and Kalman filter post-processing" pdf Djalalova Wilczak CMAQ 2015 forecast 716 sites; air quality PM2.5 forecast bias correction learning residual forecast independent test NOAA CMAQ surface PM2.5 analog Kalman persistence Djalalova | Manuscrito NOAA de la versión en vol. 119, pp. 431–442, DOI 10.1016/j.atmosenv.2015.05.057. Se localiza también versión vol. 108 y erratum relacionado; evitar duplicarlas como estudios independientes. |

## Acceso efectivo y localizadores

| ID | Fuente original y estado | Localizadores |
|---|---|---|
| R03-01 | [Bertrand, HTML editorial](https://acp.copernicus.org/articles/23/5317/2023/), reutiliza auditoría U06 | §2, tablas 2–3, figs. 5–6 |
| R03-02 | [Dong, NOAA manuscrito aceptado](https://repository.library.noaa.gov/view/noaa/74016/noaa_74016_DS1.pdf), PDF recuperado e inspeccionado por extracción de texto | PDF 2–5 (§2, tabla 1), 6–9 (figs. 1–2, tabla 2), 11–14 (tabla 3, figs. 4–6). |
| R03-03 | [Pappa, texto HTML completo](https://www.mdpi.com/2073-4433/12/7/881) | §§2.2, 3.3–3.4, conclusiones |
| R03-04 | [Djalalova, PDF NOAA](https://repository.library.noaa.gov/view/noaa/68213/noaa_68213_DS1.pdf), acceso a texto | §§3, 4 y 5, PDF 9, 16, 22–23 |
| R03-05 | [Xu, repositorio institucional](https://repository.tudelft.nl/record/uuid:ce12fa48-8d28-42af-84f9-80fc07a6fc8d), ficha/resumen | DOI 10.1016/j.atmosenv.2020.118022, no se certificó metodología completa |
| R03-06 | [Chimla et al., texto HTML completo](https://www.mdpi.com/2073-4433/16/11/1304) | §§2.3–2.5, fig. 2, tabla 4, §3.2 |
| Complementaria | [Ye, HTML completo](https://acp.copernicus.org/articles/21/14427/2021/index.html) | §4, fig. 24 |

Dong: la editorial requiere acceso y la herramienta web no pudo leer el PDF NOAA directamente. Se recuperó mediante descarga HTTP reanudada tras timeout. Archivo de 2.563.982 bytes, 25 páginas. Su SHA-512 coincide con la huella publicada por NOAA:

```
2fb21ec4dae0eff734f03ab281bc6cb873cca3e3c278c4970cd424fafa8ee963a05a493e4cf56e298a782df0fd3fe8396e42304ef61f64827a604a9bb223531c
```

Se registra la ruta de acceso reproducible y la huella del manuscrito aceptado; la copia íntegra del artículo se mantiene fuera del historial Git. El suplemento citado por Dong no se verificó. Cualquier detalle que dependa de él queda sujeto a revisión. No se incorpora al manuscrito ninguna referencia nueva en esta ronda. El conjunto es una búsqueda dirigida, no una revisión exhaustiva, y no establece originalidad internacional.
