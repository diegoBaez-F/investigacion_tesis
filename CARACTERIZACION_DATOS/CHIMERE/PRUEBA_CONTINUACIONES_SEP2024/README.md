# Prueba de continuaciones WRF–CHIMERE (septiembre de 2024)

Este expediente versiona los guiones, notas y tablas de verificación copiados de `/home/dbaez/prueba_continuaciones_sep2024`.

## Archivos pesados conservados fuera de Git

| Producto excluido | Ubicación en disco local | Tamaño aprox. | Cómo se regenera |
|---|---|---:|---|
| 28 archivos NetCDF de salida CHIMERE (`chim_paraguay_fnl_cams_gfas_202409*.nc`) | `/home/dbaez/prueba_continuaciones_sep2024/nc/` | 60,85 GiB | Salidas de las simulaciones WRF–CHIMERE de septiembre de 2024 conservadas en disco local (sin reejecutar el modelo). Las tablas de verificación de `salidas/` se regeneran ejecutando `scripts/extraer.py`, `scripts/comparar.py` y `scripts/validar_registro_no_declarado.py` apuntando a `/home/dbaez/prueba_continuaciones_sep2024/nc/`. |

## Integridad

Las huellas SHA-256 de todos los archivos versionados en este expediente constan en `SHA256SUMS.txt` y se comprueban con `sha256sum -c SHA256SUMS.txt`.
