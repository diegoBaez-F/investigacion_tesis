#!/usr/bin/env python3
"""E12 29-30/08/2020: origen del penacho, emision PM2.5 horaria (incendios vs antropicas), GFAS y FIRMS a 30 km. Solo lectura."""
import os, zipfile, io, datetime
import numpy as np, pandas as pd, netCDF4 as nc, eccodes
from scipy.special import erf

OUT = "/home/dbaez/.gemini/antigravity-cli/brain/f317b448-8257-4c45-9088-0e268df64e6f/scratch/e12_out"
os.makedirs(OUT, exist_ok=True)
EMIF = "/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emifires/PARAGUAY-CAMS"
EMIS = "/opt/apps/chimere/projects/paraguay_fire_2024/04_data_processed/emisurf/PARAGUAY-CAMS/EMI_2020"
RUN = "/opt/apps/chimere/projects/paraguay_fire_2024/08_chimere_runs_2019_2020"
GEOG = "/opt/apps/chimere/src/chimere_v2023r3/domains/PARAGUAY/geog_PARAGUAY.nc"
NA = 6.02214076e23
smd = np.array([1.0e-8, 2.200710e-8, 4.843125e-8, 1.065832e-7, 2.345586e-7, 5.161956e-7, 1.135997e-6, 2.5e-6, 5e-6, 1e-5, 4e-5])
def lognorm(dm, s):
    d = np.array([0.5*abs(erf(np.log(smd[k+1]/dm)/(np.sqrt(2)*np.log(s))) - erf(np.log(smd[k]/dm)/(np.sqrt(2)*np.log(s)))) for k in range(10)])
    return d/d.sum()
f25 = {"OCAR_fin": lognorm(0.2e-6, 1.2)[:7].sum(), "BCAR_fin": lognorm(0.2e-6, 1.2)[:7].sum(),
       "PPM_fin": lognorm(0.2e-6, 1.2)[:7].sum(), "H2SO4_fin": lognorm(0.2e-6, 1.2)[:7].sum(),
       "OCAR_coa": lognorm(4e-6, 1.1)[:7].sum(), "BCAR_coa": lognorm(4e-6, 1.1)[:7].sum(), "PPM_coa": lognorm(4e-6, 1.1)[:7].sum()}
mw = {k: (96.0 if k.startswith("H2SO4") else 100.0) for k in f25}
conv = lambda m: mw[m] / NA * 1e4  # molec/cm2/s -> g/m2/s

with nc.Dataset(GEOG) as ds:
    lat = np.array(ds["XLAT_M"][0]); lon = np.array(ds["XLONG_M"][0])
    latc = np.array(ds["XLAT_C"][0]); lonc = np.array(ds["XLONG_C"][0])
EARTH = 6371.0e3
def hav(a1, o1, a2, o2):
    p1, p2 = np.radians(a1), np.radians(a2)
    h = np.sin((p2-p1)/2)**2 + np.cos(p1)*np.cos(p2)*np.sin(np.radians(o2-o1)/2)**2
    return 2*6371.0*np.arcsin(np.sqrt(h))
# area de celda (gridvars): xsize*ysize con distancia cuerda
def xyz(j, i):
    c = np.cos(np.radians(lat[j, i])); return np.array([c*np.cos(np.radians(lon[j, i])), c*np.sin(np.radians(lon[j, i])), np.sin(np.radians(lat[j, i]))])
def area(j, i):
    dx = 0.5*EARTH*np.linalg.norm(xyz(j, i+1)-xyz(j, i-1)); dy = 0.5*EARTH*np.linalg.norm(xyz(j+1, i)-xyz(j-1, i)); return dx*dy

cells = [(70, 120), (70, 121), (71, 119), (71, 120), (71, 121), (72, 119), (72, 120), (72, 121)]
JA, IA = 77, 119
J0, J1, I0, I1 = 66, 81, 116, 125

def load_emisf(d):
    with nc.Dataset(f"{EMIF}/EMISf_PARAGUAY_{d}.nc") as ds:
        il = ds["ilonsources"][:]-1; ja = ds["ilatsources"][:]-1
        m = (ja >= J0) & (ja < J1) & (il >= I0) & (il < I1)
        idx = np.where(m)[0]
        out = {}
        for v in ["OCAR_fin", "BCAR_fin", "PPM_fin", "H2SO4_fin", "PPM_coa", "BBOCAR_fin", "BBBCAR_fin", "frpfire", "apt", "mami", "CO", "TPPM_fin", "TPPM_coa", "cfire"]:
            if v in ds.variables:
                arr = np.zeros((24, J1-J0, I1-I0)); raw = np.array(ds[v][:, idx], dtype=float)
                for k, s in enumerate(idx):
                    arr[:, ja[s]-J0, il[s]-I0] += raw[:, k]   # sumar fuentes duplicadas en la misma celda
                out[v] = arr
        cnt = np.zeros((J1-J0, I1-I0))
        for s in idx: cnt[ja[s]-J0, il[s]-I0] += 1
        out["_nsrc"] = cnt
        return out
EF = {d: load_emisf(d) for d in ["20200829", "20200830", "20200831"]}
print("fuentes GFAS-celda por celda CHIMERE (max):", max(EF[d]["_nsrc"].max() for d in EF))

def load_emis(dow):
    with nc.Dataset(f"{EMIS}/EMIS.PARAGUAY.08.{dow}.s.nc") as ds:
        out = {}
        for v in ["OCAR_fin", "BCAR_fin", "H2SO4_fin"]:
            out[v] = np.array(ds[v][:, :, :, J0:J1, I0:I1], dtype=float).sum(axis=(0, 2))
        return out
ES = {"20200829": load_emis("Saturday"), "20200830": load_emis("Sunday"), "20200831": load_emis("Monday") if os.path.exists(f"{EMIS}/EMIS.PARAGUAY.08.Monday.s.nc") else None}

def fire_pm25_kgh(d, j, i, h):  # nodo UTC hora h del dia d
    jj, ii = j-J0, i-I0; a = area(j, i)
    g = sum(EF[d][m][h, jj, ii]*conv(m)*f25[m] for m in ["OCAR_fin", "BCAR_fin", "PPM_fin", "H2SO4_fin", "PPM_coa"] if m in EF[d])
    return g*a*3.6
def fire_mode_kgh(d, j, i, h, m):
    return EF[d][m][h, j-J0, i-I0]*conv(m)*area(j, i)*3.6
def anth_pm25_kgh(d, j, i, h):
    if ES[d] is None: return np.nan
    jj, ii = j-J0, i-I0; a = area(j, i)
    g = sum(ES[d][m][h, jj, ii]*conv(m)*f25[m] for m in ES[d])
    return g*a*3.6

# nodos 29/08 00 UTC .. 31/08 00 UTC
nodes = [("20200829", h) for h in range(24)] + [("20200830", h) for h in range(24)] + [("20200831", 0)]
rows = []
for d, h in nodes:
    t = datetime.datetime.strptime(d, "%Y%m%d") + datetime.timedelta(hours=h)
    r = {"UTC": t.strftime("%d/%m %H:%M"), "Asuncion UTC-4": (t-datetime.timedelta(hours=4)).strftime("%d/%m %H:%M")}
    tot = 0.0; totcoa = 0.0; tota = 0.0; frps = []
    for (j, i) in cells:
        v = fire_pm25_kgh(d, j, i, h); r[f"inc_{j}_{i}"] = round(v, 1); tot += v
        totcoa += fire_mode_kgh(d, j, i, h, "PPM_coa")
        tota += anth_pm25_kgh(d, j, i, h)
        frps.append(EF[d]["frpfire"][h, j-J0, i-I0])
    r["incendios_bloque_kg_h"] = round(tot, 1); r["PPMcoa_bloque_kg_h_masa_emitida"] = round(totcoa, 1)
    r["antropicas_bloque_kg_h"] = round(tota, 2); r["antropicas_Asuncion_kg_h"] = round(anth_pm25_kgh(d, JA, IA, h), 2)
    r["inc_Asuncion_kg_h"] = round(fire_pm25_kgh(d, JA, IA, h), 3)
    r["frp_max_bloque_W_m2"] = round(float(max(frps)), 2)
    rows.append(r)
df = pd.DataFrame(rows); df.to_csv(f"{OUT}/emision_horaria_E12.tsv", sep="\t", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 100)
print(df[["UTC", "Asuncion UTC-4", "incendios_bloque_kg_h", "PPMcoa_bloque_kg_h_masa_emitida", "antropicas_bloque_kg_h", "antropicas_Asuncion_kg_h", "inc_Asuncion_kg_h", "frp_max_bloque_W_m2"]].to_string(index=False))
print(df[["UTC"] + [f"inc_{j}_{i}" for j, i in cells]].to_string(index=False))

# totales diarios (trapecio entre nodos)  UTC 29, UTC 30, y dia local 29/30 (04:00 UTC a 04:00 UTC)
vals = {c: np.array([fire_pm25_kgh(d, c[0], c[1], h) for d, h in nodes]) for c in cells}
blk = sum(vals.values())
trap = lambda a, k0, k1: float(np.sum(0.5*(a[k0:k1]+a[k0+1:k1+1])))
print("\nTOTAL incendios bloque (kg PM2.5, definicion CHIMERE): UTC 29: %.0f | UTC 30: %.0f | local 29 (04UTC29-04UTC30): %.0f | local 30 (04UTC30-04UTC31): %.0f" % (trap(blk, 0, 24), trap(blk, 24, 48), trap(blk, 4, 28), trap(blk, 28, 48)))
for c in cells: print(c, "UTC29 %.0f  UTC30 %.0f kg" % (trap(vals[c], 0, 24), trap(vals[c], 24, 48)), "lat/lon %.5f %.5f" % (lat[c], lon[c]), "area km2 %.2f" % (area(*c)/1e6))

# razon de masa: OCAR+BCAR PM2.5 vs PPM_coa y vs GFAS pm2p5 en celda (70,121) y (71,120) hora pico 30/08
for (j, i) in [(70, 121), (71, 120)]:
    d = "20200830"; h = int(np.argmax(EF[d]["frpfire"][:, j-J0, i-I0]))
    oc = fire_mode_kgh(d, j, i, h, "OCAR_fin"); bc = fire_mode_kgh(d, j, i, h, "BCAR_fin"); co = fire_mode_kgh(d, j, i, h, "PPM_coa"); pf = fire_mode_kgh(d, j, i, h, "PPM_fin")
    print(f"celda {j,i} 30/08 {h:02d} UTC: OCAR_fin {oc:.0f} + BCAR_fin {bc:.0f} + PPM_fin {pf:.0f} kg/h ; PPM_coa(masa) {co:.0f} kg/h ; frp {EF[d]['frpfire'][h,j-J0,i-I0]:.2f} W/m2")
    for v in ["TPPM_fin", "TPPM_coa", "BBOCAR_fin", "BBBCAR_fin"]:
        if v in EF[d]: print("   ", v, EF[d][v][h, j-J0, i-I0])

# perfil vertical _fem en hora pico: fraccion por capa
with nc.Dataset(f"{RUN}/chim_paraguay_fnl_cams_gfas_2020083000_24_fem.nc") as ds:
    t = 16  # etiqueta 17:00 UTC
    col = np.array(ds["OCAR_fin"][t, :, 71, 120], dtype=float)
    print("perfil vertical OCAR_fin (71,120) 17 UTC 30/08, fraccion por capa 1..15:", np.round(col/col.sum(), 3))
with nc.Dataset(f"{RUN}/chim_paraguay_fnl_cams_gfas_2020083000_24_out.nc") as ds:
    hl = np.array(ds["hlay"][16, :, 71, 120]) if "hlay" in ds.variables else None
    print("hlay:", None if hl is None else np.round(hl, 0)); 
    print("pblh 17UTC (71,120):", float(ds["pblh"][16, 71, 120]))

# centroide ponderado por emision 30/08 UTC
w = np.array([trap(vals[c], 24, 48) for c in cells]); la = np.array([lat[c] for c in cells]); lo = np.array([lon[c] for c in cells])
clat = float((w*la).sum()/w.sum()); clon = float((w*lo).sum()/w.sum())
print("\ncentroide emision 30/08: lat %.5f lon %.5f" % (clat, clon), " dist a Asuncion %.1f km" % hav(clat, clon, lat[JA, IA], lon[JA, IA]))
for c in cells:
    j, i = c
    print("esquinas celda", c, "SW(%.5f,%.5f) SE(%.5f,%.5f) NE(%.5f,%.5f) NW(%.5f,%.5f)" % (latc[j, i], lonc[j, i], latc[j, i+1], lonc[j, i+1], latc[j+1, i+1], lonc[j+1, i+1], latc[j+1, i], lonc[j+1, i]))
CL = (clat, clon)

# --- GFAS ---
gf = []
with open("/home/dbaez/pm25_ml_experiment/01_data_raw/fire_external/gfas/2020/gfas_v1.2_202008_south_america.grib", "rb") as fh:
    while True:
        g = eccodes.codes_grib_new_from_file(fh)
        if g is None: break
        try:
            dd = eccodes.codes_get(g, "dataDate")
            if dd in (20200829, 20200830):
                s = eccodes.codes_get(g, "shortName")
                la = eccodes.codes_get_array(g, "latitudes"); lo_ = eccodes.codes_get_array(g, "longitudes"); lo_ = np.where(lo_ > 180, lo_-360, lo_)
                v = eccodes.codes_get_array(g, "values")
                m = (hav(la, lo_, CL[0], CL[1]) <= 33) & (np.abs(la) > 0)
                for a, b, c_ in zip(la[m], lo_[m], v[m]): gf.append((dd, s, round(float(a), 2), round(float(b), 2), float(c_)))
        finally:
            eccodes.codes_release(g)
G = pd.DataFrame(gf, columns=["dataDate", "var", "lat", "lon", "val"]).pivot_table(index=["dataDate", "lat", "lon"], columns="var", values="val").reset_index()
G["dist_km"] = hav(G["lat"], G["lon"], CL[0], CL[1])
G = G[G["dist_km"] <= 30].copy()
G["area_km2"] = (6371.0**2*np.radians(0.1)*(np.sin(np.radians(G["lat"]+0.05))-np.sin(np.radians(G["lat"]-0.05))))
G["FRP_MW"] = G["frpfire"]*G["area_km2"]
G["pm25_kg_h"] = G["pm2p5fire"]*G["area_km2"]*1e6*3600
G = G[(G["frpfire"] > 0) | (G["pm2p5fire"] > 0)]
G.to_csv(f"{OUT}/gfas_30km.tsv", sep="\t", index=False)
print("\nGFAS pixeles con FRP>0 a <=30 km del centroide:")
print(G[["dataDate", "lat", "lon", "dist_km", "frpfire", "FRP_MW", "pm2p5fire", "pm25_kg_h", "ocfire", "bcfire", "apt", "injh"]].round(4).to_string(index=False))
print(G.groupby("dataDate")[["FRP_MW", "pm25_kg_h"]].agg(["count", "sum"]).round(1))

# --- FIRMS ---
pq = pd.read_parquet("/home/dbaez/pm25_ml_experiment/03_data_curated/firms_viirs_snpp_curated.parquet")
pq["dt"] = pd.to_datetime(pq["datetime_utc"], utc=True)
sel = pq[(pq["dt"] >= "2020-08-28 20:00") & (pq["dt"] < "2020-08-31 04:00")].copy()
sel["dist_km"] = hav(sel["latitude"].values, sel["longitude"].values, CL[0], CL[1])
sel = sel[sel["dist_km"] <= 30].copy()
sel["UTC"] = sel["dt"].dt.strftime("%d/%m %H:%M"); sel["Asu"] = (sel["dt"]-pd.Timedelta(hours=4)).dt.strftime("%d/%m %H:%M")
sel.sort_values("dt")[["UTC", "Asu", "latitude", "longitude", "dist_km", "frp", "confidence", "type", "daynight", "satellite"]].to_csv(f"{OUT}/firms_snpp_30km.tsv", sep="\t", index=False)
print("\nFIRMS VIIRS S-NPP curado a <=30 km, 28/08 20UTC..31/08 04UTC: n =", len(sel))
sel["fecha_utc"] = sel["dt"].dt.strftime("%d/%m"); sel["fecha_loc"] = (sel["dt"]-pd.Timedelta(hours=4)).dt.strftime("%d/%m")
print(sel.groupby(["fecha_utc", "type", "confidence"]).agg(n=("frp", "size"), frp_sum=("frp", "sum"), frp_max=("frp", "max")).round(2))
print(sel.groupby("fecha_loc").agg(n=("frp", "size"), frp_sum=("frp", "sum")).round(1))
print(sel.groupby(["fecha_utc", "UTC"]).agg(n=("frp", "size")).T.to_string()[:1500])
# crudo
raw = pd.read_csv("/home/dbaez/pm25_ml_experiment/01_data_raw/fire/firms/downloads/viirs_snpp_region_chimere_bbox/firms_VIIRS_SNPP_SP_20200828_20200901.csv")
raw = raw[raw["acq_date"].isin(["2020-08-29", "2020-08-30"])].copy()
raw["dist_km"] = hav(raw["latitude"].values, raw["longitude"].values, CL[0], CL[1])
r30 = raw[raw["dist_km"] <= 30]
print("CSV crudo SNPP (acq_date UTC 29-30) a <=30 km: n =", len(r30), " tipos:", r30["type"].value_counts().to_dict(), " conf:", r30["confidence"].value_counts().to_dict())
# otros sensores (zips crudos)
zd = "/home/dbaez/tesis/data/firms/viirs/raw"
for z in sorted(os.listdir(zd)):
    if not z.endswith(".zip"): continue
    with zipfile.ZipFile(os.path.join(zd, z)) as zf:
        for nm in zf.namelist():
            if nm.endswith(".csv"):
                x = pd.read_csv(zf.open(nm), usecols=lambda c: c in ("latitude", "longitude", "acq_date", "acq_time", "frp", "confidence", "instrument", "satellite", "type"))
                a = x[x["acq_date"].isin(["2020-08-29", "2020-08-30"])]
                a = a.assign(dist_km=hav(a["latitude"].values, a["longitude"].values, CL[0], CL[1])); a = a[a["dist_km"] <= 30]
                print("ZIP", z, nm, "filas totales", len(x), "rango", x["acq_date"].min(), x["acq_date"].max(), "| 29-30/08 a <=30 km:", len(a))
                if len(a): a.to_csv(f"{OUT}/firms_{z[:-4]}_30km.tsv", sep="\t", index=False)
