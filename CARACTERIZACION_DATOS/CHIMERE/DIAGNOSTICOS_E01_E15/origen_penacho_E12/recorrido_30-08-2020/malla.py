from pathlib import Path
import numpy as np
from netCDF4 import Dataset
from pyproj import Transformer
from shapely.geometry import Polygon

OUT=Path(__file__).resolve().parent
HOME=Path.home()
PROJECT=Path("/opt/apps/chimere/projects/paraguay_fire_2024")
GEO=Path("/opt/apps/chimere/src/chimere_v2023r3/domains/PARAGUAY/geog_PARAGUAY.nc")
MODEL=PROJECT/"08_chimere_runs_2019_2020/chim_paraguay_fnl_cams_gfas_2020083000_24_out.nc"
WRF=PROJECT/"06_wrf/WRF_EPISODIC_2019_2020/E12_20200824_20200831/run/wrfout_d01_2020-08-30_00:00:00"
ARCH=HOME/"investigacion_tesis/CARACTERIZACION_DATOS/CHIMERE/DIAGNOSTICOS_E01_E15/origen_penacho_E12"
CELLS=((70,120),(70,121),(71,119),(71,120),(71,121),(72,119),(72,120),(72,121))
ASU=(77,119)

with Dataset(GEO) as ds:
    lat=np.asarray(ds["XLAT_M"][0])
    lon=np.asarray(ds["XLONG_M"][0])
    clat=np.asarray(ds["XLAT_C"][0])
    clon=np.asarray(ds["XLONG_C"][0])

projection=f"+proj=laea +lat_0={lat[ASU]} +lon_0={lon[ASU]} +datum=WGS84 +units=m"
xy=Transformer.from_crs("EPSG:4326", projection, always_xy=True)
x,y=xy.transform(lon,lat)
cx,cy=xy.transform(clon,clat)
polygons={}
for j,i in CELLS:
    corners=((j,i),(j,i+1),(j+1,i+1),(j+1,i))
    polygons[(j,i)] = Polygon([(cx[a],cy[a]) for a in corners])

def cell_id(cell):
    return f"J{cell[0]:02d}–I{cell[1]:03d}"

# Historical diagnostic uses the 30 August UTC integrated preprocessed flux
# to define the centre of the emitting block.
def block_center():
    import pandas as pd
    d=pd.read_csv(ARCH/"emision_horaria_E12.tsv",sep="\t")
    cols=[f"inc_{j}_{i}" for j,i in CELLS]
    mass=np.trapezoid(d[cols].iloc[24:49].to_numpy(),axis=0)
    return xy.transform(float(np.average([lon[c] for c in CELLS],weights=mass)),
                        float(np.average([lat[c] for c in CELLS],weights=mass)))
