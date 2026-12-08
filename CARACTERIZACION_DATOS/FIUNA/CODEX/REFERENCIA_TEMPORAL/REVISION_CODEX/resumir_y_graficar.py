"""Resume sensibilidades y genera el panel 02f corregido y nuevas figuras científicas."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.backends.backend_pdf import PdfPages

REFS=['DINAC','DINAC_sin_modelo','ERA5_celda','ERA5_bilineal','FIUNA_E10']
KEY=['estacion','periodo','tipo_periodo','variable']
COLORS={'DINAC':'#0072B2','DINAC_sin_modelo':'#56B4E9','ERA5_celda':'#D55E00',
        'ERA5_bilineal':'#E69F00','FIUNA_E10':'#009E73'}


def load(path):
    return pd.read_csv(path,sep='\t')


def save(path,df):
    df.to_csv(path,sep='\t',index=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('carbon',type=Path)
    p.add_argument('salida',type=Path)
    a=p.parse_args()
    t=a.salida/'tablas'
    fig=a.salida/'figuras'
    fig.mkdir(exist_ok=True)
    f,b,q=[pd.concat([load(p) for p in sorted(t.glob(stem+'_E*.tsv*'))],ignore_index=True)
           for stem in ('perfiles','minimos','bootstrap')]
    idc=['estacion','referencia','variable','esquema','periodo','tipo_periodo','estrato']
    grouped=f.groupby(idc)
    assert grouped.size().eq(29).all() and grouped.n.nunique().eq(1).all()
    assert len(grouped)==len(b) and sorted(b.estacion.unique())==list(range(1,11))
    main=b[b.estrato.eq('todos')]
    l=main[main.esquema.eq('puntual')]
    def pairs(df,key,dimension,name,pairs):
        pivot=df.pivot(index=key,columns=dimension,values='optimo')
        rows=[]
        for left,right in pairs:
            if left not in pivot or right not in pivot: continue
            d=(pivot[right]-pivot[left]).dropna()
            for group, v in d.groupby(level='tipo_periodo'):
                rows.append(dict(comparacion=name,tipo_periodo=group,izquierda=left,derecha=right,n=len(v),
                    mediana=float(v.median()),mediana_abs=float(v.abs().median()),
                    supera_15=int((v.abs()>15).sum()),supera_30=int((v.abs()>30).sum())))
        return rows
    out=pairs(l,KEY,'referencia','referencia',[
        ('DINAC','ERA5_celda'),('DINAC','DINAC_sin_modelo'),('ERA5_celda','ERA5_bilineal')])
    out+=pairs(main,KEY+['referencia'],'esquema','agregacion',[
        ('puntual','centrada'),('puntual','izquierda'),('puntual','identidad_fiuna_ref_lineal')])
    out+=pairs(l,['estacion','periodo','tipo_periodo','referencia'],'variable','variable',[
        ('pres','temp'),('pres','dpres'),('temp','dtemp')])
    out+=pairs(b[b.esquema.eq('puntual')],KEY+['referencia'],'estrato','meteorologia',[
        ('variabilidad_baja','variabilidad_alta')])
    save(t/'sensibilidades_resumen.tsv',pd.DataFrame(out))
    q=q.copy()
    q['ancho_opt']=q.opt_sup-q.opt_inf
    q['ancho_sim']=q.conjunto_sim_sup-q.conjunto_sim_inf
    q['incluye_cero']=(q.conjunto_sim_inf<=0)&(q.conjunto_sim_sup>=0)
    # El indicador de cero exacto se toma de la ganancia y el conjunto se resume por envolvente.
    l=l.copy()
    l['anchura_1pct']=l.equiv_1pct_max-l.equiv_1pct_min
    qs=q.groupby(['tipo_periodo','referencia','variable','bloque_dias']).agg(
        n=('n','size'),mediana_ancho_opt=('ancho_opt','median'),
        mediana_ancho_sim=('ancho_sim','median'),
        envolvente_incluye_0=('incluye_cero','sum'),
        mejora_vs_0_inf_pos=('ganancia_rmse_inf',lambda x:int((x>0).sum()))).reset_index()
    save(t/'incertidumbre_resumen.tsv',qs)
    ls=l.groupby(['tipo_periodo','referencia','variable']).agg(
        n=('n','size'),mediana_1pct=('anchura_1pct','median'),borde=('borde','sum'),
        optimo_mediano=('optimo','median')).reset_index()
    save(t/'anchuras_resumen.tsv',ls)
    monthly=l[l.tipo_periodo.eq('mes')].groupby(['periodo','referencia','variable']).agg(
        n_estaciones=('estacion','size'),optimo_mediano=('optimo','median'),
        optimo_min=('optimo','min'),optimo_max=('optimo','max')).reset_index()
    save(t/'evolucion_mensual_resumen.tsv',monthly)

    # Panel 02f, con la misma información científica, en una figura legible.
    old=load(a.carbon/'tablas/sensibilidad_agregacion_duplicados.tsv')
    point=load(a.carbon/'tablas/contraste_por_estacion_regimen.tsv')
    pp=point.query('referencia=="ERA5" and regimen=="R1_2019_inv" and st_num==4 and variable=="dpres"')
    centered=old[old.esquema.str.contains('centrada.*R1')&old.variable.eq('dpres')]
    left=old[old.esquema.str.contains('izquierda.*R1')&old.variable.eq('dpres')]
    axes=plt.subplots(figsize=(7.2,4.1),layout='constrained')
    figure,ax=axes
    for df,label in [(pp,'Hora exacta'),(centered,'Media centrada (−2,5 min)'),
                     (left,'Media izquierda (+27,5 min)')]:
        z=df[df.hipotesis.str.startswith('H_UTC')].sort_values('hipotesis')
        assert len(z)==4,z
        ax.plot([2,3,4,5],z.pearson_r,'-o',label=label)
    ax.set(xticks=[2,3,4,5],xlabel='Horas sumadas a la marca FIUNA',ylabel='Pearson de ΔP a una hora',
           title='02f. Sensibilidad a la etiqueta de la media\nEstacion4 · invierno de 2019 · ERA5')
    ax.grid(alpha=.2)
    ax.legend(fontsize=8)
    figure.savefig(fig/'02f_agregacion.pdf')
    plt.close(figure)

    with PdfPages(fig/'03_desplazamientos_y_perfiles.pdf') as pdf:
        figure,axs=plt.subplots(2,2,figsize=(12,7),sharex=True,layout='constrained')
        for ax,var,label in zip(axs.ravel(),['pres','temp','dpres','dtemp'],
                                ['Presión','Temperatura','Cambio horario de presión','Cambio horario de temperatura']):
            for ref,z in monthly[monthly.variable.eq(var)].groupby('referencia'):
                series=z.set_index(pd.to_datetime(z.periodo+'-01')).optimo_mediano.asfreq('MS')
                ax.plot(series.index,series,marker='.',label=ref,color=COLORS[ref])
            ax.axhline(0,color='gray',lw=.8)
            ax.axvspan(pd.Timestamp('2020-12-01'),pd.Timestamp('2021-03-01'),color='gray',alpha=.12)
            ax.set_ylabel('Minutos residuales')
            ax.set_title(label)
            ax.grid(alpha=.2)
        axs[0,0].legend(ncol=2,fontsize=7)
        for ax in axs[-1]:
            ax.set_xlabel('Mes UTC')
            ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[4,10]))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        figure.suptitle('Mediana mensual de los desplazamientos estimados por estación')

        pdf.savefig(figure)
        plt.close(figure)
        figure,axs=plt.subplots(2,2,figsize=(10,7.2),layout='constrained',sharex=True)
        for ax,station,period in zip(axs.ravel(),[4,4,10,10],['2020-12','2021-02','2020-12','2021-02']):
            d=f[(f.estacion==station)&(f.periodo==period)&f.variable.eq('pres')&f.estrato.eq('todos')]
            for (ref,scheme),z in d.groupby(['referencia','esquema']):
                if ref not in ('DINAC','ERA5_celda','FIUNA_E10') or scheme not in ('puntual','centrada','izquierda'):
                    continue
                if scheme!='puntual' and ref!='DINAC':continue
                ax.plot(z.lag,z.rmse,label=f'{ref} {scheme}',color=COLORS[ref],
                        ls={'puntual':'-','centrada':'--','izquierda':':'}[scheme])
            ax.axvline(0,color='gray',lw=.8)
            ax.set_title(f'Estacion{station} · {period}')
            ax.set_ylabel('RMSE de anomalía [hPa]')
            ax.grid(alpha=.2)
            if ax is axs[0,0]: ax.legend(fontsize=7)
        for ax in axs[-1]:ax.set_xlabel('Minutos sumados al candidato horario')
        pdf.savefig(figure)
        plt.close(figure)
    print('Perfiles completos:',len(b),'puntos:',len(f),'remuestreos perfil–bloque:',len(q))


if __name__=='__main__':
    main()
