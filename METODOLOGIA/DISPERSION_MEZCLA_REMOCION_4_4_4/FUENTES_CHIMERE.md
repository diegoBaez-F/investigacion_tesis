# Código local cotejado para las salidas de deposición

Versión declarada en los archivos XIOS examinados: CHIMERE v2023r3. Raíz del árbol fuente local: /opt/apps/chimere/src/chimere_v2023r3. Las huellas corresponden a los archivos fuente cotejados. El cotejo enlaza la implementación de la versión archivada con la convención visible en NetCDF. La identidad byte a byte entre ese árbol y cada ejecutable histórico queda fuera del alcance.

| Ruta relativa a la raíz fuente | Función cotejada | SHA-256 |
|---|---|---|
| src/worker.F90, líneas 309, 369–380 | Acumulación de precipitación, salida y reinicio de acumuladores al cumplirse la cadencia. | 463e5c0176235083f79a9ea53b7e37b2d327d97fdef802a271dab11455b5150f |
| src/ciom_mod.F90, líneas 420–469, 993–1064 | Cadencia de XIOS, definición de unidades, conversión de masa y envío de campos. | c68a652705969779ee6b8a4917fe4afe63b7557450658f3abc6ee60f6b21db42 |
| src/splitting.F90, líneas 156–163 | Incrementos diagnósticos de deposición seca y húmeda por subpaso. | 24cbdab27d52b92757beaf3cb3de228d5d1b4beff1c622b370f8d76dbb842912 |
| src/twostep_mod.F90, líneas 215–216 | Incremento diagnóstico mediante la otra rutina de integración archivada. | 67dca8dfb27dd8bc50803ca1acc7dd9d86ef5b9940b5a4a94e66a17bd523f0fd |
| xml/field_def_chimere.xml, línea 944 | Asociación del campo interno de precipitación con el nombre NetCDF topc. | ae802f6087b26c953d5455782741bea3649c7aa75c9f55094afdcd5389d8b75d |

El piloto histórico consultado está en wrf_chimere_scientific_products/pilots/results/deposition_e08_6hourly.csv, dentro de la cuenta del investigador. Se cotejaron sus 28 intervalos con una extracción nueva del mismo NetCDF, sin usar los archivos del piloto como insumo del cálculo.
