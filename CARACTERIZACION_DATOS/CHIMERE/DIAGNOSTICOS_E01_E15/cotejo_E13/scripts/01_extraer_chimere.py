"""Lee (solo lectura) PM2,5 de la capa inferior en las celdas de las estaciones FIUNA.
Se ejecuta en compute-0-0 por SSH (entrada estándar) y escribe CSV en la salida estándar.
Argumentos: lista 'id:lat:lon' y episodio 'AAAAMMDD_ini AAAAMMDD_finexcl'."""
import sys, datetime as dt, numpy as np, netCDF4 as nc
P = "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_{:%Y%m%d}00_24_out.nc"
est = [(int(a), float(b), float(c)) for a, b, c in (x.split(":") for x in sys.argv[1].split(","))]
d0, d1 = (dt.datetime.strptime(x, "%Y%m%d") for x in sys.argv[2:4])
cell = {}
print("utc,station_id,iy,ix,cell_lat,cell_lon,iy_geod,ix_geod,pm25")
d = d0
while d < d1:
    with nc.Dataset(P.format(d)) as ds:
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
        assert times[0] == d + dt.timedelta(hours=1) and len(times) == 24, (d, times[0], len(times))
        for s, ((j, i), (gj, gi), y, x) in cell.items():
            pm = np.asarray(ds["PM25"][:, 0, j, i], dtype=float)
            for tt, v in zip(times, pm):
                print(f"{tt:%Y-%m-%d %H:%M:%S},{s},{j},{i},{y:.4f},{x:.4f},{gj},{gi},{v:.4f}")
    d += dt.timedelta(days=1)
