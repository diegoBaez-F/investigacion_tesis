# Plan episódico WRF→CHIMERE, 2019–2020

## Objetivo

La finalidad de estas simulaciones no es producir una climatología continua, sino generar simulaciones físico-químicas WRF→CHIMERE de episodios empíricamente reportados de humo en Asunción, para utilizarlas posteriormente como referencia complementaria en la evaluación de un modelo de machine learning multivariado temporal que incorpora información de incendios.

La serie ML se divide cronológicamente en train, validation y test consecutivos y disjuntos. Los episodios NO se seleccionan según esa partición: se seleccionan por evidencia empírica y después caen naturalmente donde corresponda temporalmente.

## Principio de selección

- La primera fuente empírica son reportes de humo en Asunción y observaciones meteorológicas de humo, incluyendo METAR FU.
- Todo reporte empírico identificado entra inicialmente como candidato a simulación.
- Reportes temporalmente cercanos pueden condensarse en una única ventana cuando representan razonablemente una misma campaña física.
- No usar los top-10 de PM2.5 como orquestador de las simulaciones.
- Los top-10 PM2.5 son solamente una fuente complementaria de contraste/validación.
- No imponer una duración fija de 7 días: una semana es una duración típica para eventos cortos; campañas persistentes deben simularse durante ventanas mayores.
- La selección inicial es independiente de PM2.5, GFAS/FIRMS, HYSPLIT, WRF, CHIMERE y de la partición train/validation/test.
- Esas fuentes se cruzarán posteriormente para caracterizar y priorizar científicamente cada ventana, no para eliminar retrospectivamente reportes empíricos.

## Ventanas iniciales 2019–2020

| ID | Reporte(s) empíricos contenidos | Inicio propuesto | Fin propuesto | Duración aproximada | Observación |
|---|---|---|---|---|---|
| E01 | 2019-07-22 | 2019-07-19 | 2019-07-26 | 7 días | evento aislado |
| E02 | 2019-08-22 y reporte oficial 2019-08-26 | 2019-08-19 | 2019-08-29 | 10 días | incluye episodio documentado de humo/incendios |
| E03 | 2019-09-09 | 2019-09-06 | 2019-09-13 | 7 días | evento aislado |
| E04 | 2019-09-15 a 2019-09-16 | 2019-09-12 | 2019-09-20 | 8 días | episodio documentado de humo regional |
| E05 | 2019-09-30 | 2019-09-27 | 2019-10-04 | 7 días | ventana alrededor del reporte |
| E06 | 2019-11-02 | 2019-10-30 | 2019-11-06 | 7 días | evento aislado |
| E07 | 2019-12-20 | 2019-12-17 | 2019-12-24 | 7 días | evento aislado |
| E08 | 2019-12-31 | 2019-12-28 | 2020-01-04 | 7 días | cruza cambio de año |
| E09 | 2020-02-08 a 2020-02-09 | 2020-02-05 | 2020-02-12 | 7 días | dos días consecutivos con humo |
| E10 | 2020-03-05 a 2020-03-15 | 2020-03-02 | 2020-03-19 | 17 días | campaña prolongada con varios reportes |
| E11 | 2020-07-30 | 2020-07-27 | 2020-08-03 | 7 días | evento aislado |
| E12 | 2020-08-27 a 2020-08-28 | 2020-08-24 | 2020-08-31 | 7 días | humo consecutivo |
| E13 | múltiples reportes entre 2020-09-05 y 2020-10-02 | 2020-09-02 | 2020-10-05 | 33 días | campaña extensa; no fragmentar inicialmente |
| E14 | 2020-10-14 | 2020-10-11 | 2020-10-18 | 7 días | evento separado de la campaña anterior |
| E15 | 2020-11-23 | 2020-11-20 | 2020-11-27 | 7 días | evento aislado |

Estas ventanas son iniciales y podrán ampliarse, fusionarse o dividirse únicamente después de inspeccionar evidencia física adicional.

## Relación con datos ya existentes

El repositorio ya contiene fuentes que se cruzarán posteriormente con estas ventanas empíricas:

- catálogo top-10 de episodios fuertes de PM2.5: [04_features/experiments/pm25_strong_episodes_2019_2020/top10_strong_pm25_episodes_2019_2020.md](/home/dbaez/pm25_ml_experiment/04_features/experiments/pm25_strong_episodes_2019_2020/top10_strong_pm25_episodes_2019_2020.md)
- catálogo maestro de episodios: [04_features/experiments/pm25_episode_master_catalog_2019_2020/pm25_episode_master_catalog.md](/home/dbaez/pm25_ml_experiment/04_features/experiments/pm25_episode_master_catalog_2019_2020/pm25_episode_master_catalog.md)
- análisis HYSPLIT backward: [04_features/experiments/pm25_fire_episode_attribution_summary/episode_attribution_top10.md](/home/dbaez/pm25_ml_experiment/04_features/experiments/pm25_fire_episode_attribution_summary/episode_attribution_top10.md)
- conectividad GFAS–HYSPLIT: [04_features/experiments/gfas_hysplit_connectivity_top10/README.md](/home/dbaez/pm25_ml_experiment/04_features/experiments/gfas_hysplit_connectivity_top10/README.md)
- FIRMS: [00_docs/adquisicion_datos.md](/home/dbaez/pm25_ml_experiment/00_docs/adquisicion_datos.md) y [00_docs/notas_decisiones.md](/home/dbaez/pm25_ml_experiment/00_docs/notas_decisiones.md)
- productos de persistencia de focos: [04_features/experiments/pm25_fire_episode_attribution_summary/episode_attribution_top10.csv](/home/dbaez/pm25_ml_experiment/04_features/experiments/pm25_fire_episode_attribution_summary/episode_attribution_top10.csv) y [04_features/experiments/pm25_fire_episode_attribution_summary/run_status_top10.csv](/home/dbaez/pm25_ml_experiment/04_features/experiments/pm25_fire_episode_attribution_summary/run_status_top10.csv)

## Flujo posterior previsto

Reporte empírico
→ definición de ventana
→ cruce PM2.5 / GFAS-FIRMS / HYSPLIT
→ REAL
→ WRF
→ preparación meteorológica para CHIMERE
→ CHIMERE
→ comparación con observaciones y posterior evaluación del ML.

## Estado

| ID | Estado |
|---|---|
| E01 | CANDIDATE_NOT_SIMULATED |
| E02 | CANDIDATE_NOT_SIMULATED |
| E03 | CANDIDATE_NOT_SIMULATED |
| E04 | CANDIDATE_NOT_SIMULATED |
| E05 | CANDIDATE_NOT_SIMULATED |
| E06 | CANDIDATE_NOT_SIMULATED |
| E07 | CANDIDATE_NOT_SIMULATED |
| E08 | CANDIDATE_NOT_SIMULATED |
| E09 | CANDIDATE_NOT_SIMULATED |
| E10 | CANDIDATE_NOT_SIMULATED |
| E11 | CANDIDATE_NOT_SIMULATED |
| E12 | CANDIDATE_NOT_SIMULATED |
| E13 | CANDIDATE_NOT_SIMULATED |
| E14 | CANDIDATE_NOT_SIMULATED |
| E15 | CANDIDATE_NOT_SIMULATED |

No crear todavía directorios de corrida por episodio.
