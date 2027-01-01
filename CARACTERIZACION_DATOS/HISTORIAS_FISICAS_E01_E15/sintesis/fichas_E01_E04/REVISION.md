# Revisión de las fichas E01–E04 (versión del 01/01/2027 10:10)
Los valores de las cuatro tablas de picos, los partes METAR, los sondeos, el AOD, la lluvia diaria y los focos citados que se revisaron coinciden con sus archivos. Falta corregir lo siguiente. Editar las fichas donde están (`~/historia_fisica_E0N_20261231/ficha.md`).

1. **E01, núcleo.** El núcleo sí se puede calcular: mediana de las medias por estación 2 a 10, en `nucleo_horario_E01.csv`. Sustituir la columna «Mediana de lecturas»:
   19/07 06:00 → 33,01 · 22/07 03:00 → 3,06 · 22/07 17:00 → 29,28 · 22/07 20:00 → 49,82 · 23/07 03:00 → 25,82 · 24/07 06:00 → 2,17 · 25/07 01:00 → 1,24.
   En el texto: 17,63 → 18,95; 50,05 → 49,82; 19,84 → 19,82; 1,87 → 2,17. Quitar de «Lo no conseguido» la falta de esa tabla y ajustar la introducción.
2. **E01, AOD.** Está en `~/procedencia_aire_hysplit_2019_2020_20261231/salidas/aod_2019.csv`. Pasadas con ≥ 10 píxeles: 20/07 09:45 (0,296), 20/07 14:05 (0,177) y 21/07 13:10 (0,204). Ninguna válida del 22 al 25/07.
3. **E02, Cerrito.** Su máximo del 26/08 fue 206,09 a las 12:00; la ficha solo cita 186,99 a las 11:00.
4. **E03, redacción.** «FIUNA no reprodujo ese pico» invierte los papeles. Decir: CHIMERE simuló un pico que las observaciones no registraron.
5. **E03, ventana.** El pico del 05/09 18:00 queda fuera de la ventana (empieza a las 20:00). Quitarlo o rotularlo como previo.
6. **E04, picos que faltan.** Cerrito: 81,23 el 14/09 06:00 y 68,53 el 18/09 00:00. Estación 3: 134,27 el 13/09 20:00.
7. **E03 y E04.** Decir en ambas que comparten las 24 horas del 11/09 20:00 al 12/09 19:00.
8. **Las cuatro.** Usar las ventanas de `ENCARGO.md`, el núcleo con dos decimales, la tabla de extremos por estación (`extremos_estaciones.csv`) y los picos con el criterio de E05 (`picos_criterio_E05.csv`). Agregar el paso por fuegos en cada pico desde `paso_fuegos.csv` (columna `f5`; llegada UTC = hora local + 5 h).

No recalcular nada más.
