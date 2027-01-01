# Respaldo de trabajo de la sección 5.7

Copia hecha el 1 de enero de 2027, de cuatro carpetas de `/tmp` con los guiones de cotejo y de figuras de la sección 5.7 del manuscrito. Los originales se conservan en `/tmp`.

| Carpeta | Sección | Episodios | Figuras |
|---|---|---|---|
| `tesis-episodios-57/` | 5.7.1 | E10, E04 | `fig_05_E10_detalle`, `fig_05_E04_frente` |
| `tesis-limpieza-572/` | 5.7.2 | E03, E06 | `fig_05_E03_giro`, `fig_05_E06_giro` |
| `tesis-noches-calma-573/` | 5.7.3 | E08, E11, E14 | `fig_05_E14_detalle` |
| `tesis-limites-modelo-574/` | 5.7.4 | E12, E13 | `fig_05_E12_maximo` |

- `cotejo.py` comprueba las cifras del texto. El de 5.7.1 contiene el sector de focos de E10 y el de 5.7.3, el filtro de humedad.
- `figuras.py` y `figura.py` generan las figuras en su propia carpeta. Los seis PDF son idénticos a los de `figuras/` del manuscrito en el commit `898373d`.
- `figura_E03_nucleo/` contiene la versión posterior de `fig_05_E03_giro`, con CHIMERE calculado para el núcleo urbano (mediana de las estaciones 2 a 10 y promedio de los estados que delimitan la hora).
- Los guiones leen datos de `/home/dbaez` que no están en esta carpeta.
- El texto extraído de Crilley et al. (2018), `tesis-noches-calma-573/crilley.txt`, no se versiona ni figura en las sumas. Los guiones no lo usan.

Verificación: `sha256sum -c SHA256SUMS.txt`.
