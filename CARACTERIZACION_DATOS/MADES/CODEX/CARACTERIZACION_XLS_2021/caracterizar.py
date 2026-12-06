#!/usr/bin/env python3
"""Caracterización de un único XLS, con marcas originales sin huso asignado."""
import argparse
from itertools import groupby
from hashlib import file_digest
from pathlib import Path
import subprocess

import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import xlrd

COLS = ('CO','NO2','OZONE','PM10','PM25','SO2_G','SO2_H')
PM = ('PM25','PM10')
LABEL = {'PM25':'PM₂,₅','PM10':'PM₁₀'}
SHA = '592cf2636c9ec3a13fda96300d5886515ad2c2036543d27a7e18f81847e194f0'
TIPOS = dict(enumerate(('vacia','texto','numero','fecha','booleano','error','blanco_formateado')))
META = dict(CreationDate=None,ModDate=None)


def tsv(x, path):
    x.to_csv(path,sep='\t',na_rep='',index=False,float_format='%.10g',lineterminator='\n')


def read(source,tables):
    with source.open('rb') as f:
        sha = file_digest(f,'sha256').hexdigest()
    assert sha==SHA, (source,sha)
    book=xlrd.open_workbook(source,formatting_info=True)
    assert book.sheet_names()==['Sheet']
    s=book.sheet_by_index(0)
    meta=dict(sha256=sha,bytes=source.stat().st_size,biff=book.biff_version,
              sistema_fechas_excel=book.datemode,usuario_libro=book.user_name,
              hojas=s.name,visibilidad_hoja=s.visibility,filas=s.nrows,columnas=s.ncols,
              rangos_nombrados=len(book.name_obj_list),rangos_combinados=len(s.merged_cells))
    tsv(pd.DataFrame(meta.items(),columns=['campo','valor']),tables/'metadatos.tsv')
    info=subprocess.run(['file','-b',str(source)],check=True,capture_output=True,text=True).stdout
    (tables/'metadatos_contenedor.txt').write_text(info,encoding='utf-8')
    headers=[]
    for j,name in enumerate(('marca',*COLS)):
        formats=sorted({book.format_map[book.xf_list[s.cell_xf_index(i,j)].format_key].format_str
                        for i in range(3,s.nrows)})
        headers.append(dict(columna=chr(65+j),alias=name,encabezado_1=s.cell_value(0,j),
                            encabezado_2=s.cell_value(1,j),encabezado_3=s.cell_value(2,j),
                            formatos_en_datos=' | '.join(formats)))
    tsv(pd.DataFrame(headers),tables/'encabezados.tsv')

    rows=[]
    for i in range(3,s.nrows):
        ts=s.cell(i,0)
        stamp=xlrd.xldate_as_datetime(ts.value,book.datemode) if ts.ctype==xlrd.XL_CELL_DATE else pd.NaT
        row=dict(fila_excel=i+1,marca=stamp)
        for j,name in enumerate(COLS,1):
            c=s.cell(i,j)
            row[name]=c.value if c.ctype==xlrd.XL_CELL_NUMBER and np.isfinite(c.value) else np.nan
            row[name+'_tipo']=TIPOS[c.ctype]
        rows.append(row)
    df=pd.DataFrame(rows)
    df['mes']=df.marca.dt.month
    grid=pd.date_range('2021-01-01','2021-12-31 23:00',freq='h')
    assert df.marca.is_unique and list(df.marca)==list(grid)
    return df,grid


def paired(d):
    both=d.dropna(subset=list(PM))
    diff=both.PM10-both.PM25
    nonneg=both.PM25.ge(0)&both.PM10.ge(0)
    pos=both.PM25.gt(0)&both.PM10.gt(0)
    return dict(pares=len(both),pares_no_negativos=int(nonneg.sum()),pares_positivos=int(pos.sum()),
                inversiones=int(diff.lt(0).sum()),inversiones_no_negativas=int((diff.lt(0)&nonneg).sum()),
                inversiones_positivas=int((diff.lt(0)&pos).sum()),
                iguales=int(diff.eq(0).sum()),iguales_positivos=int((diff.eq(0)&pos).sum()),
                ambos_cero=int((both.PM25.eq(0)&both.PM10.eq(0)).sum()),
                solo_pm25=int((d.PM25.notna()&d.PM10.isna()).sum()),
                solo_pm10=int((d.PM10.notna()&d.PM25.isna()).sum()),
                sin_ambas_mediciones=int(d[list(PM)].isna().all(axis=1).sum()),
                delta_min=diff.min(),delta_p50=diff.median(),delta_max=diff.max())


def characterize(d,grid,tables):
    types=[]
    for name in COLS:
        for kind,n in d[name+'_tipo'].value_counts().items():
            types.append(dict(variable=name,tipo_celda=kind,n=n))
    tsv(pd.DataFrame(types),tables/'tipos_celda.tsv')
    groups=[(str(m),g,grid[grid.month==m]) for m,g in d.groupby('mes')]
    groups.append(('anual',d,grid))
    coverage=[]; dist=[]; coherence=[]
    for m,g,expected in groups:
        stamps=pd.DatetimeIndex(g.marca.dropna())
        coverage.append(dict(mes=m,esperadas=len(expected),filas=len(g),marcas_unicas=stamps.nunique(),
                             excedentes_repetidos=len(stamps)-stamps.nunique(),
                             marcas_sin_fila=len(expected.difference(stamps))))
        coherence.append(dict(mes=m,**paired(g)))
        for name in COLS:
            x=g[name].dropna()
            n=len(x)
            q=x.quantile([.01,.05,.25,.5,.75,.95,.99])
            blank=g[name+'_tipo'].isin(['vacia','blanco_formateado']).sum()
            dist.append(dict(mes=m,variable=name,numericos=n,blancos=blank,no_numericos_no_vacios=len(g)-n-blank,
                             cobertura_pct=100*n/len(g),dias_con_numero=g.loc[x.index,'marca'].dt.date.nunique(),
                             ceros=int(x.eq(0).sum()),ceros_pct=100*x.eq(0).sum()/n if n else np.nan,
                             negativos=int(x.lt(0).sum()),minimo=x.min(),p01=q.iloc[0],p05=q.iloc[1],
                             p25=q.iloc[2],mediana=q.iloc[3],p75=q.iloc[4],p95=q.iloc[5],p99=q.iloc[6],
                             maximo=x.max(),iqr=q.iloc[4]-q.iloc[2],desv_est=x.std()))
    tsv(pd.DataFrame(coverage),tables/'reticula_mensual.tsv')
    tsv(pd.DataFrame(dist),tables/'distribuciones_mensuales.tsv')
    tsv(pd.DataFrame(coherence),tables/'coherencia_mensual.tsv')
    b=d.dropna(subset=list(PM)).copy()
    b['PM10_menos_PM25']=b.PM10-b.PM25
    tsv(b[b.PM10_menos_PM25.lt(0)][['fila_excel','marca',*PM,'PM10_menos_PM25']],tables/'inversiones.tsv')
    gaps=[]
    for name in PM:
        for missing, indices in groupby(range(len(d)),key=lambda i:pd.isna(d.at[i,name])):
            if missing:
                span=list(indices)
                gaps.append(dict(variable=name,primera_hora=d.at[span[0],'marca'],
                                 ultima_hora=d.at[span[-1],'marca'],horas=len(span)))
    tsv(pd.DataFrame(gaps),tables/'rachas_sin_medicion.tsv')
    extremes=[]
    for name in PM:
        for side,g in [('minimos',d.nsmallest(10,name)),('maximos',d.nlargest(10,name))]:
            for _,r in g.iterrows():
                extremes.append(dict(variable=name,extremo=side,fila_excel=r.fila_excel,marca=r.marca,
                                     PM25=r.PM25,PM10=r.PM10))
    tsv(pd.DataFrame(extremes),tables/'extremos.tsv')
    assert tuple(d[list(PM)].count())==(7182,7201)
    assert d.PM25.eq(0).sum()==11 and d.PM10.eq(0).sum()==13
    return pd.DataFrame(dist),coherence[-1]


def plot(d,stats,out):
    fig,ax=plt.subplots(2,1,figsize=(11.2,6.2),sharex=True,layout='constrained')
    colors=['#16647b','#ae5324']
    for name,a,col in zip(PM,ax,colors):
        a.plot(d.marca,d[name],color=col,lw=.45)
        x=d[d[name].lt(0)]
        a.scatter(x.marca,x[name],s=7,color='#8e2446',label='Valores negativos',zorder=4)
        zero=d[d[name].eq(0)]
        a.scatter(zero.marca,zero[name],s=8,color=col,label='Ceros registrados',zorder=4)
        a.set_yscale('symlog',linthresh=20)
        a.axhline(0,color='#666666',lw=.55)
        a.set_title(LABEL[name],loc='left')
        a.set_ylabel('Concentración (µg/m³, unidad inferida)')
        a.grid(axis='y',alpha=.24)
        a.legend(frameon=False,loc='lower right')
    ax[-1].set_xlim(pd.Timestamp('2021-01-01'),pd.Timestamp('2021-12-31 23:00'))
    ax[-1].xaxis.set_major_locator(mdates.MonthLocator())
    ax[-1].xaxis.set_major_formatter(mdates.DateFormatter('%m/%Y'))
    ax[-1].set_xlabel('Marca del XLS, sin huso asignado')
    fig.savefig(out/'01_series_horarias.pdf',metadata=META)
    plt.close(fig)

    fig,ax=plt.subplots(2,1,figsize=(11.2,6.8),sharex=True,layout='constrained')
    for name,a,col in zip(PM,ax,colors):
        z=stats[(stats.variable==name)&(stats.mes!='anual')]
        present=z[z.numericos>0]
        boxes=[dict(med=r.mediana,q1=r.p25,q3=r.p75,whislo=r.p05,whishi=r.p95,
                    fliers=[r.minimo,r.maximo]) for r in present.itertuples()]
        a.bxp(boxes,positions=present.mes.astype(int),widths=.53,patch_artist=True,
              boxprops=dict(facecolor=col,alpha=.27),medianprops=dict(color=col,linewidth=1.55),
              flierprops=dict(marker='o',markerfacecolor='none',markeredgecolor=col,markersize=3))
        for r in z.itertuples():
            a.text(int(r.mes),.04,f'{r.numericos:,}'.replace(',','.'),transform=a.get_xaxis_transform(),
                   ha='center',fontsize=8,bbox=dict(facecolor='white',edgecolor='none',alpha=.75,pad=.6))
        a.axhline(0,color='#666666',lw=.55)
        a.set_yscale('symlog',linthresh=20)
        a.set_title(LABEL[name],loc='left'); a.set_ylabel('µg/m³, unidad inferida')
        a.grid(axis='y',alpha=.24)
    ax[-1].set_xticks(range(1,13),['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'])
    ax[-1].set_xlim(.45,12.55)
    ax[-1].set_xlabel('2021 · caja P25–P75, bigotes P5–P95, círculos mínimo y máximo · n al pie')
    fig.savefig(out/'02_distribuciones_mensuales.pdf',metadata=META)
    plt.close(fig)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('xls',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    source,out=a.xls.resolve(),a.salida.resolve()
    if out==source.parent or source.parent in out.parents:
        p.error('La salida debe estar fuera del archivo legado.')
    tables=out/'tablas'; figures=out/'figuras'
    tables.mkdir(parents=True,exist_ok=True); figures.mkdir(exist_ok=True)
    d,grid=read(source,tables)
    stats,pairs=characterize(d,grid,tables)
    plot(d,stats,figures)
    with source.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==SHA
    print('Huella original, grilla, conteos y ceros cotejados.')
    print(pairs)


if __name__=='__main__':
    main()
