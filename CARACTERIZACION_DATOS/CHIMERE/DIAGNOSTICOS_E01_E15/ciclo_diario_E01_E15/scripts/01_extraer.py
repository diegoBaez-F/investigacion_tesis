"""Solo lectura: PM2,5 de la capa inferior y masa columnar en las celdas de las estaciones FIUNA.
Igual selección de celda que el cotejo de E13; masa columnar con compute_column_from_profile de la
evaluación publicada. Argumentos: 'id:lat:lon,...' y 'AAAAMMDD,...'. Escribe CSV en la salida estándar."""
import sys, datetime as dt, numpy as np, netCDF4 as nc
P = "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_{}00_24_out.nc"
est = [(int(a), float(b), float(c)) for a, b, c in (x.split(":") for x in sys.argv[1].split(","))]
cell = {}
print("utc,station_id,iy,ix,cell_lat,cell_lon,iy_geod,ix_geod,pm25,mcol", flush=True)
for f in sys.argv[2].split(","):
    d = dt.datetime.strptime(f, "%Y%m%d")
    with nc.Dataset(P.format(f)) as ds:
        if not cell:
            la, lo = np.asarray(ds["nav_lat"][:]), np.asarray(ds["nav_lon"][:])
            for s, y, x in est:
                a = np.unravel_index(np.argmin((la - y)**2 + (lo - x)**2), la.shape)
                r = np.radians
                h = np.sin(r(la - y)/2)**2 + np.cos(r(y))*np.cos(r(la))*np.sin(r(lo - x)/2)**2
                g = np.unravel_index(np.argmin(h), la.shape)
                cell[s] = (tuple(map(int, a)), tuple(map(int, g)), float(la[a]), float(lo[a]))
        t = np.asarray(ds["time_instant"][:], dtype=float)
        times = [dt.datetime(1900, 1, 1) + dt.timedelta(seconds=float(v)) for v in t]
        assert times[0] == d + dt.timedelta(hours=1) and len(times) == 24, (f, times[0], len(times))
        a_vc = np.asarray(ds["a_vcoord"][:], float); b_vc = np.asarray(ds["b_vcoord"][:], float)
        cache = {}
        for s, ((j, i), (gj, gi), y, x) in cell.items():
            if (j, i) not in cache:
                pm15 = np.asarray(ds["PM25"][:, :, j, i], float)
                airm = np.asarray(ds["airm"][:, :, j, i], float)
                psfc = 101325.0 * np.exp(-float(ds["HGT_M"][j, i]) / 8400.0)
                p_top = a_vc * 100000.0 + b_vc * psfc
                dp = (np.concatenate(([psfc], p_top[:-1])) - p_top)[None, :]
                dz = dp / (airm * 1e6 * (0.0289647 / 6.02214076e23) * 9.80665)
                cache[(j, i)] = (pm15[:, 0], np.sum(pm15 * dz, axis=1) * 1e-3)
            pm, mc = cache[(j, i)]
            for tt, v, m in zip(times, pm, mc):
                print(f"{tt:%Y-%m-%d %H:%M:%S},{s},{j},{i},{y:.4f},{x:.4f},{gj},{gi},{v:.4f},{m:.5f}", flush=True)
