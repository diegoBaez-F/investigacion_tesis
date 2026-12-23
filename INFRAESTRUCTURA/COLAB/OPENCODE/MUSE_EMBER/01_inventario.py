#!/usr/bin/env python3
"""
Unidad 01 - Inventario reproducible del archivo WRF-CHIMERE (solo lectura).

Recorre /content/drive/MyDrive/WRF_CHIMERE_ARCHIVO con os.scandir/os.walk,
sin abrir el contenido de los archivos NetCDF y sin calcular hashes.
Genera inventario_archivos.tsv y un resumen por stdout (y resumen_inventario.txt).

Uso:
    python3 01_inventario.py [--raiz DIR] [--salida TSV] [--resumen TXT]
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone

RE_FECHA_NOMBRE = re.compile(r"(20\d{2})-(\d{2})-(\d{2})|(20\d{2})(\d{2})(\d{2})(\d{2})?")
RE_EPISODIO = re.compile(r"^(E\d{2})_(\d{8})_(\d{8})$")
RE_CHIMERE_TS = re.compile(r"_(\d{8})(\d{2})_(\d+)_")


def clasificar(nombre: str) -> str:
    n = nombre.lower()
    if n.startswith("wrfout"):
        return "WRF_wrfout"
    if n.startswith("wrfinput"):
        return "WRF_wrfinput"
    if n.startswith("wrfbdy"):
        return "WRF_wrfbdy"
    if n.startswith("wrf"):
        return "WRF_otro"
    if n.endswith(".nc-gas"):
        return "CHIMERE_nc-gas"
    if n.endswith(".nc-aer"):
        return "CHIMERE_nc-aer"
    if n.endswith("_out.nc"):
        return "CHIMERE_out"
    if n.endswith("_dep.nc"):
        return "CHIMERE_dep"
    if n.endswith("_aem.nc"):
        return "CHIMERE_aem"
    if n.endswith("_fem.nc"):
        return "CHIMERE_fem"
    if n.startswith("end.") and n.endswith(".nc"):
        return "CHIMERE_end_nc"
    if n.startswith("chim") and n.endswith(".nc"):
        return "CHIMERE_nc_otro"
    if n.endswith(".nc.rclonelink"):
        return "puntero_rclone_no_dato"
    if n.endswith(".list"):
        return "lista_texto"
    if n.endswith(".txt"):
        return "texto"
    if n.endswith(".nc"):
        return "NetCDF_nc"
    if "namelist" in n:
        return "configuracion"
    return "otro/" + (os.path.splitext(n)[1] or "sin_extension")


def fecha_en_nombre(nombre: str):
    m = RE_CHIMERE_TS.search(nombre)
    if m:
        return f"{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:8]}T{m.group(2)}:00"
    m = RE_FECHA_NOMBRE.search(nombre)
    if not m:
        return ""
    if m.group(1):
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return f"{m.group(4)}-{m.group(5)}-{m.group(6)}"


def episodio_en_ruta(partes):
    for p in partes:
        m = RE_EPISODIO.match(p)
        if m:
            return m.group(1), f"{m.group(2)[:4]}-{m.group(2)[4:6]}-{m.group(2)[6:8]}..{m.group(3)[:4]}-{m.group(3)[4:6]}-{m.group(3)[6:8]}"
    return "", ""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raiz", default="/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO")
    ap.add_argument("--salida", default="inventario_archivos.tsv")
    ap.add_argument("--resumen", default="resumen_inventario.txt")
    args = ap.parse_args()
    raiz = os.path.abspath(args.raiz)
    if not os.path.isdir(raiz):
        sys.exit(f"Raiz no encontrada: {raiz}")
    t0 = datetime.now(timezone.utc)
    filas = []
    errores = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames.sort()
        for nombre in sorted(filenames):
            ruta = os.path.join(dirpath, nombre)
            rel = os.path.relpath(ruta, raiz)
            partes = rel.split(os.sep)
            nodo = partes[0] if len(partes) > 1 else "(raiz)"
            proyecto = partes[1] if len(partes) > 2 else ""
            componente = partes[2] if len(partes) > 3 else ""
            # subdirectorio util: episodio si existe, si no el directorio padre
            ep, ep_rango = episodio_en_ruta(partes[:-1])
            try:
                st = os.stat(ruta)
            except OSError as e:
                errores.append(f"{rel}\t{e}")
                continue
            filas.append({
                "ruta_relativa": rel,
                "nodo_procedencia": nodo,
                "proyecto": proyecto,
                "componente": componente,
                "episodio": ep or (partes[-2] if len(partes) > 1 else ""),
                "episodio_rango_fechas": ep_rango,
                "nombre": nombre,
                "tipo_archivo": clasificar(nombre),
                "tamano_bytes": st.st_size,
                "tamano_GiB": f"{st.st_size/1024**3:.6f}",
                "fecha_modificacion_utc": datetime.fromtimestamp(st.st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "fecha_extraida_del_nombre": fecha_en_nombre(nombre),
            })
    filas.sort(key=lambda r: r["ruta_relativa"])
    campos = list(filas[0].keys()) if filas else []
    with open(args.salida, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t")
        w.writeheader()
        w.writerows(filas)

    total = sum(f["tamano_bytes"] for f in filas)
    por_tipo = Counter(f["tipo_archivo"] for f in filas)
    bytes_tipo = Counter()
    for f in filas:
        bytes_tipo[f["tipo_archivo"]] += f["tamano_bytes"]
    por_nodo = Counter(f["nodo_procedencia"] for f in filas)
    bytes_nodo = Counter()
    for f in filas:
        bytes_nodo[f["nodo_procedencia"]] += f["tamano_bytes"]
    por_ep = Counter(f["episodio"] for f in filas)

    # Duplicados potenciales (SIN hashes): mismo nombre+tamano; misma ruta sin nodo
    por_nombre_tam = defaultdict(list)
    por_ruta_sin_nodo = defaultdict(list)
    por_nombre = defaultdict(list)
    for f in filas:
        por_nombre_tam[(f["nombre"], f["tamano_bytes"])].append(f["ruta_relativa"])
        por_nombre[f["nombre"]].append(f["ruta_relativa"])
        sin_nodo = f["ruta_relativa"].split(os.sep, 1)[1] if os.sep in f["ruta_relativa"] else f["ruta_relativa"]
        por_ruta_sin_nodo[sin_nodo].append(f["ruta_relativa"])
    dup_nombre_tam = {k: v for k, v in por_nombre_tam.items() if len(v) > 1}
    dup_ruta = {k: v for k, v in por_ruta_sin_nodo.items() if len(v) > 1}

    fechas_wrf = sorted(f["fecha_extraida_del_nombre"] for f in filas
                         if f["tipo_archivo"] == "WRF_wrfout" and f["fecha_extraida_del_nombre"])
    fechas_chim = sorted(f["fecha_extraida_del_nombre"] for f in filas
                          if f["tipo_archivo"].startswith("CHIMERE") and f["fecha_extraida_del_nombre"])

    lineas = []
    lineas.append(f"# Resumen inventario - {t0.isoformat()}")
    lineas.append(f"raiz={raiz}")
    lineas.append(f"archivos={len(filas)} errores_stat={len(errores)}")
    lineas.append(f"bytes_total={total} GiB_total={total/1024**3:.3f} TiB_total={total/1024**4:.3f}")
    lineas.append("\n## Por tipo")
    for k in sorted(por_tipo):
        lineas.append(f"{k}\t{por_tipo[k]}\t{bytes_tipo[k]} bytes\t{bytes_tipo[k]/1024**3:.3f} GiB")
    lineas.append("\n## Por nodo de procedencia")
    for k in sorted(por_nodo):
        lineas.append(f"{k}\t{por_nodo[k]}\t{bytes_nodo[k]} bytes\t{bytes_nodo[k]/1024**3:.3f} GiB")
    lineas.append("\n## Por episodio/subdirectorio (conteo)")
    for k, v in por_ep.most_common():
        lineas.append(f"{k}\t{v}")
    lineas.append("\n## Cobertura aparente por nombre")
    if fechas_wrf:
        lineas.append(f"WRF_wrfout: {fechas_wrf[0]} .. {fechas_wrf[-1]} (n={len(fechas_wrf)})")
    if fechas_chim:
        lineas.append(f"CHIMERE (con fecha en nombre): {fechas_chim[0]} .. {fechas_chim[-1]} (n={len(fechas_chim)})")
    lineas.append("\n## Duplicados potenciales (nombre+tamano, SIN verificacion binaria)")
    lineas.append(f"grupos={len(dup_nombre_tam)} archivos_afectados={sum(len(v) for v in dup_nombre_tam.values())}")
    for (nombre, tam), rutas in sorted(dup_nombre_tam.items())[:50]:
        lineas.append(f"{nombre}\t{tam} bytes\t{len(rutas)} copias")
        for r in rutas:
            lineas.append(f"  {r}")
    lineas.append("\n## Mismas rutas relativas ignorando el nodo (cluster vs compute-0-0 ...)")
    lineas.append(f"grupos={len(dup_ruta)} archivos_afectados={sum(len(v) for v in dup_ruta.values())}")
    for ruta_sin_nodo, rutas in sorted(dup_ruta.items())[:50]:
        lineas.append(f"{ruta_sin_nodo}\t{len(rutas)} copias")
        for r in rutas:
            lineas.append(f"  {r}")
    if errores:
        lineas.append("\n## Errores")
        lineas.extend(errores)
    texto = "\n".join(lineas) + "\n"
    with open(args.resumen, "w", encoding="utf-8") as fh:
        fh.write(texto)
    print(texto)
    print(f"TSV escrito: {args.salida} ({len(filas)} filas)")
    print(f"Resumen escrito: {args.resumen}")


if __name__ == "__main__":
    main()
