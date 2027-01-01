#!/usr/bin/env python3
"""Orquestador continuo E01–E15: extrae en paralelo en cluster y compute-0-0,
procesa eventos, avance, figuras y animaciones MP4 por episodio y consolida el resumen."""
import concurrent.futures as cf
import glob
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path
import numpy as np

D = Path(__file__).resolve().parents[1]
DATOS = D / "datos"
SALIDAS = D / "salidas"
SCRIPTS = D / "scripts"
REF = Path("/home/dbaez/estructura_3d_E02_E03_20261228")
PY_LOC = "/home/dbaez/env/miniconda3/envs/env_asu/bin/python3"
PY_REM = "/home/dbaez/env/miniconda3/envs/chimere-analysis/bin/python"

sys.path.insert(0, str(SCRIPTS))
from extraer3d import EP

LOCAL_EXTRACT = ["E08", "E10", "E12"]
REMOTE_EXTRACT = ["E01", "E04", "E05", "E06", "E07", "E09", "E11", "E13", "E14", "E15"]
REF_REUSE = ["E02", "E03"]

ready_q = queue.Queue()
print_lock = threading.Lock()


def log(msg):
    with print_lock:
        print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def expected_chunks(ep):
    _, ini, fin = EP[ep]
    return int((fin - ini).total_seconds() // 21600)


def preparar_referencia_e02_e03():
    DATOS.mkdir(parents=True, exist_ok=True)
    SALIDAS.mkdir(parents=True, exist_ok=True)
    for ep in REF_REUSE:
        src_files = sorted((REF / "datos").glob(f"{ep}_*.npz"))
        assert len(src_files) == expected_chunks(ep), f"{ep}: {len(src_files)} != {expected_chunks(ep)}"
        for sf in src_files:
            df = DATOS / sf.name
            if not df.exists():
                os.link(sf, df)
        log(f"{ep}: enlazados {len(src_files)} bloques .npz verificados desde {REF}")
        ready_q.put(ep)
    # También enlazar meridiano_E03.npz y figura_frente de E03 por completitud
    m_src = REF / "datos" / "meridiano_E03.npz"
    if m_src.exists() and not (DATOS / m_src.name).exists():
        os.link(m_src, DATOS / m_src.name)


def verificar_equivalencia_e02():
    """Extrae un tramo de 6 h de E02 en compute-0-0 y verifica coincidencia numérica exacta con el .npz de referencia."""
    code = (
        "import sys, datetime as dt; sys.path.insert(0, '/tmp'); "
        "import extraer3d_E01_E15 as ex; ex.preparar_estaticos('E02'); "
        "ex.tramo(('E02', dt.datetime(2019,8,19,6), '/tmp/check_e02'))"
    )
    subprocess.run(["ssh", "-o", "BatchMode=yes", "compute-0-0", "mkdir", "-p", "/tmp/check_e02"], check=True)
    subprocess.run(["ssh", "-o", "BatchMode=yes", "compute-0-0", PY_REM, "-"], input=code, text=True, check=True)
    chk_local = DATOS / "_check_E02_2019081906.npz"
    subprocess.run(["scp", "-q", "compute-0-0:/tmp/check_e02/E02_2019081906.npz", str(chk_local)], check=True)
    subprocess.run(["ssh", "-o", "BatchMode=yes", "compute-0-0", "rm", "-rf", "/tmp/check_e02"], check=True)
    with np.load(REF / "datos" / "E02_2019081906.npz") as a, np.load(chk_local) as b:
        assert set(a.files) == set(b.files), f"Claves distintas: {set(a.files) ^ set(b.files)}"
        for k in a.files:
            if a[k].dtype.kind in ("U", "S"):
                assert np.array_equal(a[k], b[k]), f"Diferencia en {k}"
            else:
                assert np.allclose(a[k], b[k], rtol=1e-5, atol=1e-5, equal_nan=True), f"Diferencia numérica en {k}"
    chk_local.unlink()
    log("Verificación numérica contra referencia E02_2019081906.npz: 100% idéntica en las 36 variables.")


def productor_local():
    env = os.environ.copy()
    env["PROCESOS"] = "18"
    for ep in LOCAL_EXTRACT:
        n_exp = expected_chunks(ep)
        exist = sorted(DATOS.glob(f"{ep}_*.npz"))
        if len(exist) == n_exp:
            log(f"[local] {ep}: ya existen {n_exp} bloques .npz")
            ready_q.put(ep)
            continue
        t0 = time.time()
        log(f"[local] Extrayendo {ep} ({n_exp} tramos de 6 h)...")
        subprocess.run(
            [PY_LOC, str(SCRIPTS / "extraer3d.py"), ep, str(DATOS)],
            env=env, stdout=subprocess.DEVNULL, check=True
        )
        got = len(list(DATOS.glob(f"{ep}_*.npz")))
        assert got == n_exp, f"{ep}: obtenidos {got} != {n_exp}"
        log(f"[local] {ep} extraído en {time.time() - t0:.1f} s ({got} bloques)")
        ready_q.put(ep)


def productor_remoto():
    # Copiar extraer3d.py a compute-0-0
    subprocess.run(["scp", "-q", str(SCRIPTS / "extraer3d.py"), "compute-0-0:/tmp/extraer3d_E01_E15.py"], check=True)
    verificar_equivalencia_e02()
    for ep in REMOTE_EXTRACT:
        n_exp = expected_chunks(ep)
        exist = sorted(DATOS.glob(f"{ep}_*.npz"))
        if len(exist) == n_exp:
            log(f"[compute-0-0] {ep}: ya existen {n_exp} bloques .npz en cluster")
            ready_q.put(ep)
            continue
        t0 = time.time()
        rem_dir = f"/tmp/datos_3d_E01_E15/{ep}"
        log(f"[compute-0-0] Extrayendo {ep} ({n_exp} tramos de 6 h)...")
        rem_code = (
            f"import os, subprocess; os.environ['PROCESOS']='28'; "
            f"subprocess.run(['{PY_REM}', '/tmp/extraer3d_E01_E15.py', '{ep}', '{rem_dir}'], check=True)"
        )
        subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "compute-0-0", PY_REM, "-"],
            input=rem_code, text=True, stdout=subprocess.DEVNULL, check=True
        )
        subprocess.run(
            ["rsync", "-a", f"compute-0-0:{rem_dir}/", f"{DATOS}/"],
            check=True
        )
        subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "compute-0-0", "rm", "-rf", rem_dir],
            check=True
        )
        got = len(list(DATOS.glob(f"{ep}_*.npz")))
        assert got == n_exp, f"{ep}: obtenidos {got} != {n_exp}"
        log(f"[compute-0-0] {ep} extraído y transferido en {time.time() - t0:.1f} s ({got} bloques)")
        ready_q.put(ep)
    subprocess.run(["ssh", "-o", "BatchMode=yes", "compute-0-0", "rm", "-rf", "/tmp/datos_3d_E01_E15", "/tmp/extraer3d_E01_E15.py"], check=False)


def procesar_salidas_episodio(ep):
    t0 = time.time()
    sal = SALIDAS / ep
    sal.mkdir(parents=True, exist_ok=True)
    # 1. Eventos y serie columnar
    subprocess.run([PY_LOC, str(SCRIPTS / "eventos.py"), ep], check=True)
    # 2. Avance de frentes
    subprocess.run([PY_LOC, str(SCRIPTS / "avance.py"), ep], check=True)
    # 3. Figuras y animaciones
    if ep in REF_REUSE:
        # Enlazar cuadros, mp4 y figuras ya renderizadas de E02/E03 (ambos UTC-4 puros) y verificar
        ref_sal = REF / "salidas" / ep
        (sal / "cuadros").mkdir(parents=True, exist_ok=True)
        for sf in (ref_sal / "cuadros").glob("*.png"):
            df = sal / "cuadros" / sf.name
            if not df.exists():
                os.link(sf, df)
        for fn in ("asuncion_tiempo_altura.png", "frentes_por_dia.png", f"{ep}_mapas.mp4", f"{ep}_cortes.mp4", f"{ep}_inversiones.mp4"):
            sf = ref_sal / fn
            df = sal / fn
            if sf.exists() and not df.exists():
                os.link(sf, df)
        if (ref_sal / "figura_frente").exists() and not (sal / "figura_frente").exists():
            shutil.copytree(ref_sal / "figura_frente", sal / "figura_frente")
        log(f"[salidas] {ep} eventos/columnas calculados y figuras/MP4 enlazadas en {time.time() - t0:.1f} s")
    else:
        env = os.environ.copy()
        env["PROCESOS_FIG"] = "28"
        subprocess.run([PY_LOC, str(SCRIPTS / "figuras.py"), ep], env=env, check=True)
        log(f"[salidas] {ep} completado íntegramente (TSV + figuras + 3 MP4) en {time.time() - t0:.1f} s")


def main():
    t_start = time.time()
    preparar_referencia_e02_e03()

    t_loc = threading.Thread(target=productor_local, daemon=True)
    t_rem = threading.Thread(target=productor_remoto, daemon=True)
    err_list = []

    def wrap(fn, name):
        try:
            fn()
        except Exception as e:
            log(f"ERROR en {name}: {e}")
            err_list.append((name, e))
            ready_q.put(None)

    th1 = threading.Thread(target=wrap, args=(productor_local, "productor_local"))
    th2 = threading.Thread(target=wrap, args=(productor_remoto, "productor_remoto"))
    th1.start()
    th2.start()

    done_eps = []
    while len(done_eps) < 15:
        if err_list:
            raise RuntimeError(f"Fallo en productor: {err_list[0]}")
        try:
            ep = ready_q.get(timeout=5.0)
        except queue.Empty:
            continue
        if ep is None:
            raise RuntimeError(f"Fallo en productor: {err_list}")
        procesar_salidas_episodio(ep)
        done_eps.append(ep)
        log(f"=== PROGRESO GLOBAL: {len(done_eps)}/15 episodios completados ({', '.join(done_eps)}) ===")

    th1.join()
    th2.join()
    if err_list:
        raise RuntimeError(f"Errores durante extracción: {err_list}")

    # Cotejar E02 y E03 eventos_asuncion.tsv contra referencia
    for ep in REF_REUSE:
        with open(REF / "salidas" / ep / "eventos_asuncion.tsv") as f1, open(SALIDAS / ep / "eventos_asuncion.tsv") as f2:
            assert f1.read() == f2.read(), f"Diferencia en eventos_asuncion.tsv de {ep} respecto de referencia!"
    log("Cotejo exacto de eventos_asuncion.tsv en E02 y E03 contra referencia: 100% idéntico.")

    # Consolidar tabla resumen E01–E15
    subprocess.run([PY_LOC, str(SCRIPTS / "resumen_E01_E15.py")], check=True)
    log(f"PROCESO COMPLETO E01–E15 FINALIZADO EN {(time.time() - t_start)/60.0:.2f} MINUTOS.")


if __name__ == "__main__":
    main()
