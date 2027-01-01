"""Lanza las 504 retrodispersiones con 32 procesos."""
import datetime as dt, multiprocessing as mp, subprocess, time
from pathlib import Path

N = Path(__file__).resolve().parents[1]
EXE = "/home/dbaez/simulations/engines/hysplit.v5.4.2_x86_64_public/exec/hycs_std"
MET = "/home/dbaez/tesis/data/gdas1/raw/"
BASE = ["aug19.w4", "aug19.w5", "sep19.w1", "sep19.w2", "sep19.w3"]
T0, TF = dt.datetime(2019, 9, 1, 0), dt.datetime(2019, 9, 21, 23)


def control(t):
    met = BASE + (["sep19.w4"] if t > dt.datetime(2019, 9, 21, 21) else [])
    a, b = t.strftime("%y %m %d %H"), (t - dt.timedelta(hours=120)).strftime("%y %m %d %H")
    lin = [a, "1", "-25.30 -57.63 10.0", "-120", "0", "10000.0", str(len(met))]
    for f in met:
        lin += [MET, "gdas1." + f]
    lin += ["1", "SENS", "1.0", "1.0", a + " 00", "1", "-17.5 -57.5", "0.5 0.5", "45.0 45.0", "./", "cdump",
            "6", "100 500 1000 2000 3000 5000", a + " 00", b + " 00", "00 01 00",
            "1", "0.0 0.0 0.0", "0.0 0.0 0.0 0.0 0.0", "0.0 0.0 0.0", "0.0", "0.0"]
    return "\n".join(lin) + "\n"


def una(t):
    d = N / "runs" / t.strftime("%Y%m%d%H")
    d.mkdir()
    (d / "CONTROL").write_text(control(t))
    (d / "SETUP.CFG").write_text(" &SETUP\n numpar = 1200,\n /\n")
    with open(d / "hycs_std.log", "w") as log:
        rc = subprocess.run(["/usr/bin/time", "-f", "%e %U %S %M", "-o", "time.txt", EXE],
                            cwd=d, stdout=log, stderr=subprocess.STDOUT).returncode
    e, u, s, m = (d / "time.txt").read_text().split()[-4:]
    ok = "Complete Hysplit" in (d / "hycs_std.log").read_text(errors="ignore")
    return t, rc, ok, float(e), float(u) + float(s), int(m), (d / "cdump").stat().st_size if (d / "cdump").exists() else 0


if __name__ == "__main__":
    llegadas = [T0 + dt.timedelta(hours=i) for i in range(int((TF - T0).total_seconds() // 3600) + 1)]
    ini = time.time()
    with mp.Pool(32) as p:
        res = p.map(una, llegadas, chunksize=1)
    total = time.time() - ini
    with open(N / "salidas" / "corridas.tsv", "w") as f:
        f.write("llegada_utc\trc\tcompleta\treloj_s\tcpu_s\trss_kb\tcdump_bytes\n")
        for r in res:
            f.write("\t".join([r[0].strftime("%Y-%m-%d %H")] + [str(x) for x in r[1:]]) + "\n")
    (N / "salidas" / "reloj_total_s.txt").write_text(f"{total:.1f}\n")
    print(f"corridas {len(res)} | fallidas {sum(1 for r in res if r[1] or not r[2])} | reloj {total/60:.1f} min")
