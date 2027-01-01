from pathlib import Path
import os, ast, subprocess, csv, hashlib, tempfile
from urllib.error import HTTPError
from urllib.request import urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from time import sleep
import xml.etree.ElementTree as ET

home=Path('/home/dbaez')
out=home/'entrega_meteo_E01_E15'
work=out/'.trabajo'
os.environ['MPLBACKEND']='Agg'
os.environ['MPLCONFIGDIR']=str(work/'mpl')
import numpy as np, netCDF4 as nc, matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from shapefile import Reader
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.collections import LineCollection
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image

control=home/'investigacion_tesis/CARACTERIZACION_DATOS/GFAS/OPENCODE/tablas/episodios_e01_e15.tsv'
episodes=list(csv.DictReader(control.open(),delimiter='\t'))
zone=ZoneInfo('America/Asuncion')
city_lat,city_lon=-25.29287,-57.59796
p_lev=np.arange(950,1071,2);temp_levels=np.arange(-12,49,4)
color=np.array(plt.get_cmap('Spectral_r')(np.linspace(0,1,256)))
color[:,:3]=.55*color[:,:3]+.45
tcol=ListedColormap(color)
root=home/'.local/share/cartopy/shapefiles/natural_earth'
coast=root/'physical/ne_50m_coastline.shp'
shp=root/'cultural/ne_50m_admin_0_boundary_lines_land.shp'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5,'pdf.fonttype':42})
original=Path('/tmp/e10_isobaras_y_cortes.py')
tree=ast.parse(original.read_text())
tree.body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ('lines','smooth')]
exec(compile(tree,str(original),'exec'))
borders=lines([shp,coast])

def frame_times(e):
    start=datetime.fromisoformat(e['inicio'])
    end=datetime.fromisoformat(e['fin_exclusivo'])
    return [start+timedelta(hours=12*n) for n in range(2*(end-start).days)]

def local_stamp(stamp):
    local=stamp.replace(tzinfo=timezone.utc).astimezone(zone)
    return local.strftime('%d/%m/%Y · %H:%M')+f' (UTC{local:%z}'[:7]+')' if False else local.strftime('%d/%m/%Y  %H:%M (UTC%z)')[:-3]+')'

def drawing(stamp,source,data,pdf):
    lat,lon,h,p,temp,u,v=data
    is_wrf=source=='WRF'
    sigma=(30/9,30/9) if is_wrf else (30/27.8,30/(27.8*np.cos(np.deg2rad(27.5))))
    mask=(h>1500)|~np.isfinite(h)
    fig,ax=plt.subplots(figsize=(10,7.9))
    fig.subplots_adjust(left=.095,right=.89,top=.90,bottom=.10)
    fig.text(.095,.957,local_stamp(stamp),fontsize=12,weight='bold',va='top')
    mesh=ax.pcolormesh(lon,lat,smooth(temp,mask,sigma),cmap=tcol,norm=BoundaryNorm(temp_levels,tcol.N,clip=True),shading='nearest',rasterized=True)
    fig.colorbar(mesh,ax=ax,fraction=.038,pad=.028,ticks=temp_levels[1::2],extend='both',label='Temperatura a 2 m (°C)')
    ax.add_collection(LineCollection(borders,colors='#687780',linewidths=.60,zorder=4))
    c=ax.contour(lon,lat,smooth(p,mask,sigma),levels=p_lev,colors='#243d4d',linewidths=.78,zorder=5)
    ax.clabel(c,c.levels,inline=True,fontsize=7.4,fmt='%d',inline_spacing=2)
    side=13 if is_wrf else 9
    s=np.s_[side//2::side,side//2::side]
    q=ax.quiver(lon[s],lat[s],np.ma.masked_where(mask,u)[s],np.ma.masked_where(mask,v)[s],scale=185,width=.0021,
                angles='uv',pivot='middle',color='#182e3a',alpha=.85,zorder=6)
    ax.quiverkey(q,.995,1.026,10,'10 m/s',labelpos='W',coordinates='axes',fontproperties={'size':8})
    ax.scatter(city_lon,city_lat,s=30,facecolor='white',edgecolor='#162c3a',linewidth=.85,zorder=8)
    ax.annotate('Asunción',(city_lon,city_lat),xytext=(4,-11),textcoords='offset points',fontsize=8,weight='bold',
                bbox=dict(facecolor='white',edgecolor='none',alpha=.78,pad=1),zorder=9)
    if is_wrf:
        ax.set(xlim=(np.min(lon),np.max(lon)),ylim=(np.min(lat),np.max(lat)))
        xt=[-66,-62,-58,-54,-50];yt=[-30,-26,-22,-18]
    else:
        ax.set(xlim=(-80,-40),ylim=(-45,-10))
        xt=[-80,-70,-60,-50,-40];yt=[-45,-40,-30,-20,-10]
    ax.set_aspect(1/np.cos(np.deg2rad(27)))
    ax.set_xticks(xt,[f'{-i}° O' for i in xt]);ax.set_yticks(yt,[f'{-i}° S' for i in yt])
    ax.tick_params(length=0)
    pdf.savefig(fig,dpi=120);plt.close(fig)

def reuse_e10(source,times,pdf):
    previous=home/f'entrega_E10_meteo/isobaras/{source.lower()}_isobaras_12h.pdf'
    with tempfile.TemporaryDirectory(dir=work,prefix='e10_figuras_') as d:
        subprocess.run(['pdftoppm','-scale-to','1250','-png',str(previous),str(Path(d)/'p')],check=True)
        frames=sorted(Path(d).glob('p-*.png'))
        assert len(frames)==len(times)
        for src,stamp in zip(frames,times):
            with Image.open(src) as img:
                w,h=img.size
                # Preserve the entire plotted field, key and colour bar. Replace header/footer only.
                field=img.crop((0,round(h*.121),w,round(h*.878)))
                fig,ax=plt.subplots(figsize=(10,7.9))
                fig.subplots_adjust(left=0,right=1,bottom=.045,top=.918)
                ax.imshow(field);ax.set_axis_off()
                fig.text(.095,.955,local_stamp(stamp),fontsize=12,weight='bold',va='top')
                pdf.savefig(fig,dpi=145);plt.close(fig)

def url(stamp):
    return f'https://thredds.rda.ucar.edu/thredds/ncss/grid/files/g/d083003/{stamp:%Y/%Y%m}/gdas1.fnl0p25.{stamp:%Y%m%d%H}.f00.grib2'

fields=('Pressure_reduced_to_MSL_msl','Temperature_height_above_ground','u-component_of_wind_height_above_ground',
        'v-component_of_wind_height_above_ground','Geopotential_height_surface')
levels=(None,2,10,10,None)
groups=[((0,4),None),((1,),2),((2,3),10)]
retry_source=Path('/tmp/e10_isobaras_fnl_retry.py')
tree=ast.parse(retry_source.read_text())
tree.body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ('field','decode_groups')]
exec(compile(tree,str(retry_source),'exec'))

def fetch(stamp,indices,lev,style):
    accept,exact,alt=style
    params=[('var',fields[i]) for i in indices]
    params += [('north',-10),('south',-45),('west',280 if alt else -80),('east',320 if alt else -40),('accept',accept)]
    if exact: params.append(('time',f'{stamp:%Y-%m-%dT%H:%M:%S}Z'))
    if lev is not None: params.append(('vertCoord',lev))
    with urlopen(url(stamp)+'?'+urlencode(params),timeout=45) as response:
        buf=response.read()
        length=response.headers.get('Content-Length')
    if length and int(length)!=len(buf):raise ValueError('Respuesta incompleta')
    return [tuple(fields[i] for i in indices),lev,buf]

def decode_all(stamp,pay):
    with nc.Dataset('mem.nc',memory=pay) as ds:
        rows=[field(ds,k,z,stamp) for k,z in zip(fields,levels)]
    p,y,x=rows[0]
    lon,lat=np.meshgrid((x+180)%360-180,y)
    assert lat.shape==(141,161) and np.nanmedian(p)>90000
    assert all(np.array_equal(y,m[1]) and np.array_equal(x,m[2]) for m in rows)
    t,u,v,h=[m[0] for m in rows[1:]]
    return lat,lon,h,p/100,t-273.15,u,v

def cache_path(stamp):return work/f'fnl_{stamp:%Y%m%d%H}.npz'

def retrieve(stamp,whole):
    cache=cache_path(stamp)
    if cache.exists():
        with np.load(cache) as z:return tuple(z[f'arr_{i}'] for i in range(7))
    error=None
    styles=[('netcdf',False,False),('netcdf',True,False),('netcdf4',True,False),('netcdf',True,True),('netcdf',False,False)]
    for n,style in enumerate(styles):
        try:
            if whole and n<2:
                data=decode_all(stamp,fetch(stamp,tuple(range(len(fields))),None,style)[2])
            else:
                data=decode_groups(stamp,[fetch(stamp,ids,lev,style) for ids,lev in groups],fields)
            np.savez_compressed(cache,*[a.astype('float32') for a in data])
            return data
        except Exception as e:
            error=e
            if n==0: print('FNL reintento',stamp,repr(e),flush=True)
            sleep(.8*2**n)
    raise RuntimeError(f'{stamp}: {error!r}')

def point():
    e=episodes[0];t=frame_times(e)[0]
    try:
        decode_all(t,fetch(t,tuple(range(len(fields))),None,('netcdf',False,False))[2])
        return True
    except Exception as er:
        print('FNL consultas por nivel',repr(er),flush=True)
        return False

if __name__=='__main__':
    whole=point()
    missing=out/'.trabajo/fnl_fallos.tsv'
    with missing.open('w') as log, ThreadPoolExecutor(max_workers=2) as pool:
        log.write('episodio\thora_utc\tmotivo\n')
        for e in episodes:
            ep=e['episodio'];dest=out/ep;dest.mkdir(exist_ok=True)
            output=dest/'mapas_fnl_isobaras_12h.pdf'
            if output.exists():
                print('FNL existe',ep,flush=True);continue
            times=frame_times(e)
            tmp=work/f'{ep}_fnl_preparacion.pdf'
            if ep=='E10':
                with PdfPages(tmp) as pdf:reuse_e10('FNL',times,pdf)
                tmp.replace(output)
                print('FNL E10 maquetación de los mapas existentes',flush=True)
                continue
            futures={stamp:pool.submit(retrieve,stamp,whole) for stamp in times}
            rendered=0
            with PdfPages(tmp) as pdf:
                for stamp in times:
                    try:
                        drawing(stamp,'FNL',futures[stamp].result(),pdf);rendered+=1
                    except Exception as exc:
                        print('FNL FALTA',ep,stamp,repr(exc),flush=True)
                        log.write(f'{ep}\t{stamp}\t{exc!s}\n');log.flush()
            if rendered>0:tmp.replace(output)
            print('FNL',ep,rendered,'/',len(times),flush=True)
