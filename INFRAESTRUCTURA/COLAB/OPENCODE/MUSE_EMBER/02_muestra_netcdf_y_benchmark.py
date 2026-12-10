#!/usr/bin/env python3
"""
Unidad 01 - Muestra pequena NetCDF + recursos + benchmark de lectura Drive.

- No descarga masivamente: abre metadatos con h5py (lazy) y lee solo cortes pequenos.
- Unica copia local: el archivo CHIMERE mas pequeno (.nc-gas, ~22 MB) a /tmp
  para comparar Drive-FUSE vs disco local. Se borra al terminar salvo --conservar-copia.
- Recursos: CPU/RAM/disco/GPU por inspeccion directa del entorno (sin credenciales).
Salida: muestra_netcdf.txt (stdout tambien) con tiempos y rendimiento.
Uso: python3 02_muestra_netcdf_y_benchmark.py [--conservar-copia]
"""
import argparse
import os
import platform
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

RAIZ = "/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO"


def tam(p):
    return os.stat(p).st_size


def buscar(predicao, limite=None):
    out = []
    for dp, dns, fns in os.walk(RAIZ):
        dns.sort()
        for f in sorted(fns):
            p = os.path.join(dp, f)
            if predicao(f, p):
                out.append(p)
    out.sort(key=lambda p: (tam(p), p))
    return out[:limite] if limite else out


def describir_h5(ruta, leer_corte=True):
    """Metadatos HDF5/NetCDF4: dims, variables, atributos globales y coordenada temporal."""
    import h5py
    t0 = time.perf_counter()
    info = {"ruta": ruta, "tamano_bytes": tam(ruta)}
    with open(ruta, "rb") as fh:
        info["magic"] = fh.read(4).hex()
    with h5py.File(ruta, "r") as ds:
        t_open = time.perf_counter() - t0
        info["t_apertura_metadatos_s"] = round(t_open, 4)
        info["atributos_globales"] = {k: (str(v)[:300]) for k, v in ds.attrs.items()}
        vars_ = []
        def visita(name, obj):
            if isinstance(obj, h5py.Dataset):
                vars_.append({
                    "nombre": name, "shape": list(obj.shape),
                    "dtype": str(obj.dtype),
                    "attrs": {k: str(v)[:200] for k, v in obj.attrs.items()
                              if k in ("units", "long_name", "description", "_FillValue", "missing_value")},
                })
        ds.visititems(visita)
        info["n_variables"] = len(vars_)
        info["variables"] = vars_
        # Coordenada temporal habitual
        for cand in ("Times", "time"):
            if cand in ds:
                d = ds[cand]
                t1 = time.perf_counter()
                if d.dtype.kind in "SUO" and len(d.shape) == 2:  # WRF Times: (Time, DateStrLen) bytes
                    primero = d[0].tobytes().decode("utf-8", "replace").strip("\x00")
                    ultimo = d[-1].tobytes().decode("utf-8", "replace").strip("\x00")
                    info[f"{cand}_primero_ultimo"] = [primero, ultimo]
                    info[f"{cand}_shape"] = list(d.shape)
                else:
                    vals = d[...]
                    info[f"{cand}_shape"] = list(d.shape)
                    info[f"{cand}_dtype"] = str(d.dtype)
                    info[f"{cand}_attrs"] = {k: str(v) for k, v in d.attrs.items()}
                    try:
                        info[f"{cand}_primero_ultimo_crudo"] = [float(vals.flat[0]), float(vals.flat[-1])]
                    except Exception:
                        info[f"{cand}_primero_ultimo_crudo"] = str(vals.flat[:3])
                info["t_lectura_temporal_s"] = round(time.perf_counter() - t1, 4)
                break
        # Corte pequeno de la primera variable numerica 3D/4D (max 5x5x1)
        resultado_corte = None
        t_corte = None
        if leer_corte:
            for v in vars_:
                if len(v["shape"]) >= 3 and v["dtype"].startswith(("float", "int")):
                    t1 = time.perf_counter()
                    d = ds[v["nombre"]]
                    idx = tuple(slice(0, 1) if i == 0 else slice(0, min(5, s))
                                for i, s in enumerate(d.shape))
                    arr = d[idx]
                    t_corte = time.perf_counter() - t1
                    resultado_corte = {
                        "variable": v["nombre"], "corte_shape": list(arr.shape),
                        "bytes_corte_logicos": int(arr.nbytes),
                    }
                    break
        info["corte"] = resultado_corte
        info["t_lectura_corte_s"] = round(t_corte, 4) if t_corte is not None else None
    return info


def leer_variable_completa(ruta):
    """Lee UNA variable completa (solo para el archivo pequeno de benchmark)."""
    import h5py
    with h5py.File(ruta, "r") as ds:
        # variable numerica mas pequena pero con datos (evita coordenadas gigantes)
        candidatas = []
        def visita(name, obj):
            # Variable de datos 3D+ (no coordenadas Time/Times) con tamano apreciable
            if (isinstance(obj, h5py.Dataset) and obj.dtype.kind == "f"
                    and obj.ndim >= 3 and obj.size >= 10000
                    and os.path.basename(name) not in ("Time", "Times")):
                candidatas.append((obj.size, name))
        ds.visititems(visita)
        candidatas.sort()
        if not candidatas:
            raise RuntimeError("sin variable 3D float >=10000 elementos")
        size, name = candidatas[0]
        t1 = time.perf_counter()
        arr = ds[name][...]
        dt = time.perf_counter() - t1
        return {"variable": name, "shape": list(arr.shape), "bytes_leidos": int(arr.nbytes),
                "t_s": round(dt, 4), "MB_s": round(arr.nbytes / dt / 1e6, 3) if dt > 0 else None}


def recursos():
    lineas = []
    lineas.append(f"fecha_utc={datetime.now(timezone.utc).isoformat()}")
    lineas.append(f"plataforma={platform.platform()} python={platform.python_version()}")
    lineas.append(f"cpu_count_os={os.cpu_count()}")
    try:
        info = open("/proc/meminfo").read().splitlines()[:3]
        lineas.append("meminfo=" + "; ".join(info))
    except OSError as e:
        lineas.append(f"meminfo no disponible: {e}")
    try:
        lineas.append("loadavg=" + str(os.getloadavg()))
    except OSError:
        pass
    for ruta in ("/content", "/content/drive"):
        try:
            u = shutil.disk_usage(ruta)
            lineas.append(f"disco {ruta}: total={u.total} libre={u.free} usado={u.used}")
        except OSError as e:
            lineas.append(f"disco {ruta}: {e}")
    lineas.append(f"COLAB_IMAGE_TYPE={os.environ.get('COLAB_IMAGE_TYPE','')} COLAB_GPU={os.environ.get('COLAB_GPU','(vacio)')}")
    lineas.append(f"COLAB_RELEASE_TAG={os.environ.get('COLAB_RELEASE_TAG','')}")
    try:
        r = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True, timeout=5)
        lineas.append(f"nvidia-smi: rc={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()[:200]!r}")
    except Exception as e:
        lineas.append(f"nvidia-smi no disponible: {e}")
    for mod in ("h5py", "xarray", "h5netcdf", "numpy", "pandas", "dask"):
        try:
            m = __import__(mod)
            lineas.append(f"paquete {mod}={getattr(m,'__version__','?')}")
        except Exception as e:
            lineas.append(f"paquete {mod}=NO DISPONIBLE ({e})")
    try:
        import netCDF4  # noqa
        lineas.append("paquete netCDF4=presente")
    except Exception as e:
        lineas.append(f"paquete netCDF4=NO DISPONIBLE ({e})")
    return lineas


def benchmark_copia(ruta_pequena):
    """Copia Drive->local del archivo pequeno y compara lectura de una variable."""
    destino = f"/tmp/opencode_bench_{os.path.basename(ruta_pequena)}"
    os.makedirs("/tmp", exist_ok=True)
    t0 = time.perf_counter()
    shutil.copyfile(ruta_pequena, destino)
    t_copia = time.perf_counter() - t0
    mb_s_copia = tam(ruta_pequena) / t_copia / 1e6 if t_copia > 0 else None
    res = {"archivo": ruta_pequena, "bytes_copiados": tam(ruta_pequena),
           "t_copia_drive_a_local_s": round(t_copia, 4),
           "rendimiento_copia_MB_s": round(mb_s_copia, 3) if mb_s_copia else None}
    res["lectura_variable_Drive"] = leer_variable_completa(ruta_pequena)
    res["lectura_variable_local"] = leer_variable_completa(destino)
    # segunda lectura local (cache caliente) para contraste
    res["lectura_variable_local_2a"] = leer_variable_completa(destino)
    return res, destino


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--salida", default="muestra_netcdf.txt")
    ap.add_argument("--conservar-copia", action="store_true")
    args = ap.parse_args()
    idx = __import__("pathlib").Path(__file__).resolve().parent
    salida = args.salida if os.path.isabs(args.salida) else str(idx / args.salida)

    L = []
    L.append("# Unidad 01 - Recursos, muestra NetCDF y benchmark (Drive FUSE)")
    L.append("\n## 1. Recursos computacionales (inspeccion directa)")
    L.extend(recursos())

    # Muestra determinista: el mas pequeno de cada familia + un wrfout regular (solo metadatos/corte)
    muestra = []
    gas = buscar(lambda f, p: f.endswith(".nc-gas"), 1)
    aer = buscar(lambda f, p: f.endswith(".nc-aer"), 1)
    dep = buscar(lambda f, p: f.endswith("_dep.nc"), 1)
    wrf_peq = buscar(lambda f, p: f.startswith("wrfout"), 1)
    # wrfout regular: primero cronologico de E01 (2019-07-19) en compute-0-0
    wrf_reg = "/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO/compute-0-0/paraguay_fire_2024/06_wrf/WRF_EPISODIC_2019_2020/E01_20190719_20190726/run/wrfout_d01_2019-07-19_00:00:00"
    base_dep = "/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO/compute-0-0/paraguay_fire_2024/08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_2019071900_24_dep.nc"
    base_out = "/content/drive/MyDrive/WRF_CHIMERE_ARCHIVO/compute-0-0/paraguay_fire_2024/08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_2019071900_24_out.nc"
    etiquetas = [("CHIMERE .nc-gas mas pequeno", gas[0] if gas else None),
                 ("CHIMERE .nc-aer mas pequeno", aer[0] if aer else None),
                 ("CHIMERE _dep.nc mas pequeno (posible vacio/anomalo)", dep[0] if dep else None),
                 ("CHIMERE _dep.nc representativo 2019-07-19 24h", base_dep),
                 ("CHIMERE _out.nc representativo 2019-07-19 24h (solo metadatos+corte 5x5)", base_out),
                 ("WRF wrfout mas pequeno (cola de episodio)", wrf_peq[0] if wrf_peq else None),
                 ("WRF wrfout regular E01 2019-07-19 (solo metadatos+corte 5x5)", wrf_reg)]
    L.append("\n## 2. Muestra NetCDF (h5py, lectura perezosa de metadatos + corte pequeno)")
    for etiqueta, ruta in etiquetas:
        L.append(f"\n### {etiqueta}")
        if not ruta or not os.path.exists(ruta):
            L.append(f"NO ENCONTRADO: {ruta}")
            continue
        try:
            info = describir_h5(ruta)
            L.append(f"ruta={info['ruta']}")
            L.append(f"tamano={info['tamano_bytes']} magic_hex={info['magic']}")
            L.append(f"t_apertura={info['t_apertura_metadatos_s']}s n_variables={info['n_variables']}")
            L.append(f"atributos_globales={info['atributos_globales']}")
            for k in sorted(info):
                if k.endswith(("primero_ultimo", "shape", "attrs")) or k in ("Times_primero_ultimo", "time_primero_ultimo_crudo"):
                    L.append(f"{k}={info[k]}")
            L.append(f"corte={info['corte']} t_corte_s={info['t_lectura_corte_s']}")
            L.append("variables (nombre shape dtype):")
            for v in info["variables"]:
                L.append(f"  {v['nombre']} {v['shape']} {v['dtype']} attrs={v['attrs']}")
        except Exception as e:
            L.append(f"ERROR al describir {ruta}: {type(e).__name__}: {e}")

    L.append("\n## 3. Benchmark Drive -> local (solo el .nc-gas mas pequeno)")
    destino = None
    if gas:
        try:
            res, destino = benchmark_copia(gas[0])
            for k, v in res.items():
                L.append(f"{k}={v}")
        except Exception as e:
            L.append(f"ERROR benchmark: {type(e).__name__}: {e}")
    if destino and not args.conservar_copia and os.path.exists(destino):
        os.remove(destino)
        L.append(f"copia temporal eliminada: {destino}")

    # xarray (motor h5netcdf) de contraste sobre el pequeno
    L.append("\n## 4. Contraste con xarray (engine=h5netcdf, decode_cf=False, sin cargar datos)")
    if gas:
        try:
            import xarray as xr
            t0 = time.perf_counter()
            with xr.open_dataset(gas[0], engine="h5netcdf", decode_cf=False) as ds:
                L.append(f"dims={dict(ds.sizes)} n_vars={len(ds.data_vars)} t_s={time.perf_counter()-t0:.4f}")
                L.append(f"vars={list(ds.data_vars)[:20]}")
        except Exception as e:
            L.append(f"xarray ERROR: {type(e).__name__}: {e}")

    texto = "\n".join(L) + "\n"
    with open(salida, "w", encoding="utf-8") as fh:
        fh.write(texto)
    print(texto)
    print(f"Escrito: {salida}")


if __name__ == "__main__":
    main()
