"""Sondeo acotado de la API oficial de MADES. No imprime ni persiste la clave."""
import argparse
import ast
from datetime import date, datetime, timezone
from getpass import getpass
import json
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, ProxyHandler, Request

HOST = 'calidadaire.mades.gov.py'
BASE = f'https://{HOST}/api/v1'
MAX_CALLS = 36
HIST = Path('/home/dbaez/tesis/projects/anteproyecto/22_mades_download.ipynb')
STATION_FIELDS = ('id','name','type','station_code','city','department','latitude','longitude',
                  'is_active','is_collecting_data','is_under_maintenance','instrument','instrumentation','model','manufacturer')
PAR_FIELDS = ('id','parameter_name','name','unit','units','unit_symbol','description','resolution','frequency','sampling_interval')


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, hdrs, newurl):
        return None


def get_key(notebook):
    if os.getenv('MADES_API_KEY'):
        return os.environ['MADES_API_KEY'].strip(), 'entorno'
    if notebook:
        n = json.loads(notebook.read_text())
        for i in [0,10,12]:
            for stmt in ast.parse(''.join(n['cells'][i]['source'])).body:
                if not isinstance(stmt,ast.Assign) or not any(
                    isinstance(t,ast.Name) and t.id.lower().replace('_','') in ('apikey','token') for t in stmt.targets):
                    continue
                if isinstance(stmt.value,ast.Constant) and isinstance(stmt.value.value,str):
                    return stmt.value.value.strip(), f'notebook histórico, celda {i+1}'
        return '', 'sin clave local utilizable'
    return getpass('Clave MADES: ').strip(), 'entrada oculta'


def selected(obj, fields):
    return {k:obj[k] for k in fields if k in obj and (obj[k] is None or isinstance(obj[k],(str,float,int,bool)))}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('salida',type=Path)
    p.add_argument('--notebook',type=Path)
    p.add_argument('--solo-parametros',action='store_true')
    p.add_argument('--sin-parametros',action='store_true')
    p.add_argument('--timeout-parametros',type=int,default=100)
    args = p.parse_args()
    args.salida.mkdir(exist_ok=False,parents=True)
    key, mode = get_key(args.notebook)
    if key and not re.fullmatch(r'[!-~]{5,512}',key):
        key,mode = '', 'valor local no utilizable como encabezado'
    opener = build_opener(NoRedirect(), ProxyHandler({}))
    journal = []
    last = 0.
    halted = False

    def save(name,obj):
        def clean(value):
            if isinstance(value,str): return value.replace(key,'[omitido]') if key else value
            if isinstance(value,dict): return {clean(k):clean(v) for k,v in value.items()}
            if isinstance(value,list): return [clean(v) for v in value]
            return value
        (args.salida/f'{name}.json').write_text(json.dumps(clean(obj),ensure_ascii=False,indent=2)+'\n')

    def get(route,label,params=None,auth=True):
        nonlocal last, halted
        if halted or len(journal)>=MAX_CALLS: return {}
        assert route in ('/stations','/parameters') or re.fullmatch(r'/stations/\d+(/data)?',route)
        if auth and not key: return {}
        time.sleep(max(0,1.3-(time.monotonic()-last)))
        url = BASE+route+('?' + urlencode(params) if params else '')
        req = Request(url, headers={'Accept':'application/json','User-Agent':'Reconocimiento academico MADES/1.0'})
        if auth: req.add_header('X-Api-Key',key)
        last=time.monotonic()
        item=dict(etiqueta=label,ruta=route,autenticada=auth,fecha_utc=datetime.now(timezone.utc).isoformat())
        if params:
            item['consulta']={k:v for k,v in params.items() if k!='cursor'}
            item['cursor_presente']='cursor' in params
        try:
            with opener.open(req,timeout=args.timeout_parametros if route=="/parameters" else 25) as r:
                item.update(estado=r.status,bytes=0)
                item['headers']={k:r.headers[k] for k in ('Content-Type','X-RateLimit-Limit','X-RateLimit-Remaining','Retry-After') if k in r.headers}
                body=r.read(1_500_001)
                item['bytes']=len(body)
                if len(body)>1_500_000:
                    item['resultado']='límite local de cuerpo'
                    return {}
                result=json.loads(body)
                if not isinstance(result,dict): 
                    item['resultado']='JSON sin objeto raíz'
                    return {}
                item['claves']=sorted(result)
                if isinstance(result.get('data'),list): item['filas']=len(result['data'])
                return result
        except HTTPError as e:
            item.update(estado=e.code)
            item['headers']={k:e.headers[k] for k in ('Content-Type','X-RateLimit-Limit','X-RateLimit-Remaining','Retry-After') if k in e.headers}
            if e.code==429 or (auth and e.code in (401,403)): halted=True
        except (URLError,TimeoutError,OSError,ValueError) as e:
            item.update(estado=None,tipo_error=type(e).__name__)
            reason=getattr(e,'reason',None)
            if reason is not None: item['tipo_causa']=type(reason).__name__
        finally:
            journal.append(item)
            save('consultas',{'origen_autenticacion':mode,'solicitudes':journal})
        return {}

    if args.solo_parametros:
        stations = {}
    else:
        get('/stations','control_sin_clave',auth=False)
        stations=get('/stations','catalogo_estaciones')
    ss=[selected(v,STATION_FIELDS) for v in stations.get('data',[]) if isinstance(v,dict)]
    if not args.solo_parametros: save('estaciones',ss)
    params={} if args.sin_parametros else get('/parameters','catalogo_parametros')
    pp=[]
    for v in params.get('data',[]):
        d=selected(v,PAR_FIELDS)
        d['stations']=[selected(s,STATION_FIELDS+PAR_FIELDS+('data_from','data_to')) for s in v.get('stations',[])]
        pp.append(d)
    if not args.sin_parametros: save('parametros',pp)
    if args.solo_parametros:
        print('Parámetros del catálogo:',len(pp))
        return
    if not ss:
        print('Sondeo sin catálogo autenticado. Consultas:',len(journal))
        return
    by_id={s['id']:s for s in ss}
    # Un detalle por familia activa, incluida la referencia de nombre explícito cuando existe.
    ids={}
    for s in ss: ids.setdefault(s.get('type'),s['id'])
    if 1 in by_id: ids['referencia_id_1']=1
    details=[]
    for sid in dict.fromkeys([*ids.values(),4]):
        v=get(f'/stations/{sid}',f'detalle_{sid}').get('data',{})
        if isinstance(v,dict):
            details.append(selected(v,STATION_FIELDS+PAR_FIELDS) | {'campos_disponibles':sorted(v)})
    save('detalles',details)
    # Ejemplos acotados por familias y una comprobación histórica en una estación ausente.
    probes = [(2, 'pm25', '2024-12-21'), (3, 'pm10','2024-12-21'),
              (2,'temperature','2025-05-10'),(2,'relative_humidity','2025-05-10'),
              (2,'co','2025-05-10'),(2,'no2','2025-05-10'),(2,'o3','2025-05-10'),
              (2,'wind_speed','2025-05-10'),(1,'pm25','2026-03-28'),
              (8,'pm25','2025-12-02'),(4,'pm25','2025-05-10'),
              (2,'pm25','2004-12-31'),(2,'aqi','2026-03-24')]
    for pinfo in pp:
        name=pinfo.get('parameter_name')
        if name not in ('pm25','pm10','so2','dew_point','pressure','rain','battery_voltage','leq'):
            continue
        entries=[v for v in pinfo.get('stations',[]) if v.get('data_to') and type(v.get('id')) is int]
        if entries:
            newest=max(entries,key=lambda v:v['data_to'])
            day=str(newest['data_to'])[:10]
            if re.fullmatch(r'\d{4}-\d{2}-\d{2}',day): probes.append((newest['id'],name,day))
    samples=[]
    first_cursor_test=False
    for sid,name,day in dict.fromkeys(probes):
        opts=dict(parameter_name=name,date_from=day,date_to=day,per_page=12)
        route=f'/stations/{sid}/data'
        data=get(route,f'muestra_{sid}_{name}_{day}',opts)
        link=data.get('next_page_url') or (data.get('links') or {}).get('next')
        samples.append(dict(estacion=sid,parametro=name,fecha=day,pagina=1,
                            filas=[selected(x,('date_time','parameter_name','parameter_value','unit','units')) for x in data.get('data',[])],
                            siguiente=bool(link or data.get('next_cursor'))))
        if not first_cursor_test and (link or data.get('next_cursor')):
            first_cursor_test=True
            cursor=data.get('next_cursor')
            if link:
                u=urlsplit(link)
                assert u.scheme in ('','https') and u.hostname in (None,HOST) and u.path==f'/api/v1{route}'
                q=parse_qs(u.query)
                cursor=cursor or q.get('cursor',[None])[0]
                drops=sorted(set(opts)-set(q))
            else: drops=sorted(opts)
            if cursor:
                tail=get(route,'control_cursor',opts|{'cursor':cursor})
                samples.append(dict(estacion=sid,parametro=name,fecha=day,pagina=2,
                                    filtros_omitidos_url=drops,filas=[selected(x,('date_time','parameter_name','parameter_value','unit','units')) for x in tail.get('data',[])]))
    save('muestras',samples)
    print('Estaciones:',len(ss),'parámetros:',len(pp),'consultas:',len(journal))


if __name__=='__main__':
    main()
