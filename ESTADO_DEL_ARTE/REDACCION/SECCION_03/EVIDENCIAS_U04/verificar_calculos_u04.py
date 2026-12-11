"""Verifica cifras publicadas de U04 y reconstrucciones propias. No ajusta modelos."""
import argparse
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import savgol_coeffs


def verificar_tablas_santiago():
    """Tablas 3 y 4 de Peña-Ancavil, p. 6 impresa y PDF."""
    horizontes = (1, 7, 14, 21, 28)
    rmse = np.array([
        [7.61, 11.09, 11.39, 12.17, 12.98],
        [7.78, 11.39, 11.86, 12.59, 13.33],
        [7.82, 11.49, 11.99, 13.37, 13.37],
        [14.24, 14.24, 14.01, 14.80, 16.13],
    ])
    r2 = np.array([
        [0.754, 0.477, 0.449, 0.371, 0.284],
        [0.743, 0.449, 0.402, 0.327, 0.245],
        [0.740, 0.439, 0.390, 0.241, 0.240],
        [0.138, 0.138, 0.167, 0.070, -0.106],
    ])
    varianzas = rmse**2 / (1 - r2)
    print('Santiago: RMSE²/(1 − R²), en (µg/m³)²')
    print('días\tLSTM\tARIMA\tSARIMA\tSemanal')
    for h, valores in zip(horizontes, varianzas.T):
        print(h, *(f'{x:.6f}' for x in valores), sep='\t')
    print(f'intervalo {varianzas.min():.6f} a {varianzas.max():.6f}')
    print(f'media {varianzas.mean():.6f}; desviación típica correspondiente {np.sqrt(varianzas.mean()):.6f} µg/m³')
    inferior = (rmse - 0.005)**2 / (1 - (r2 - 0.0005))
    superior = (rmse + 0.005)**2 / (1 - (r2 + 0.0005))
    print(f'intersección por redondeo {inferior.max():.6f} a {superior.min():.6f}')
    print('reducción del RMSE de LSTM, % respecto de cada comparador')
    for nombre, comparador in zip(('ARIMA', 'SARIMA', 'Semanal'), rmse[1:]):
        print(nombre, ' '.join(f'{v:.3f}' for v in 100 * (1 - rmse[0] / comparador)))


def cargar_serie(archivo):
    fechas = []
    valores = []
    with archivo.open(newline='') as registro:
        for fila in csv.DictReader(registro):
            fechas.append(datetime(*(int(fila[k]) for k in ('year', 'month', 'day', 'hour'))))
            valor = fila['pm2.5']
            valores.append(float(valor) if valor not in ('', 'NA') else np.nan)
    assert len(fechas) == 43824 and fechas[0] == datetime(2010, 1, 1)
    assert all(a + timedelta(hours=1) == b for a, b in zip(fechas, fechas[1:]))
    assert np.isnan(valores[:24]).all()
    corte = fechas.index(datetime(2014, 1, 1))
    return np.array(valores[24:corte]), np.array(valores[corte:])


def duraciones_huecos(serie):
    bordes = np.diff(np.r_[0, np.isnan(serie).astype(int), 0])
    return np.flatnonzero(bordes == -1) - np.flatnonzero(bordes == 1)


def verificar_csv(archivo):
    print('\nPekín: recuentos y umbrales sobre el CSV de UCI')
    print('SHA-256', sha256(archivo.read_bytes()).hexdigest())
    ajuste, prueba = cargar_serie(archivo)
    completa = np.r_[ajuste, prueba]
    for nombre, serie in [('total desde el 2 de enero', completa), ('ajuste', ajuste), ('prueba', prueba)]:
        huecos = duraciones_huecos(serie)
        print(nombre, 'nominales', len(serie), 'válidas', np.isfinite(serie).sum(),
              'faltantes', np.isnan(serie).sum(), 'huecos', len(huecos),
              'de 1 h', np.count_nonzero(huecos == 1),
              'de >24 h', np.count_nonzero(huecos > 24), 'máximo', max(huecos))
    indices = np.arange(len(ajuste))
    valido = np.isfinite(ajuste)
    observada = ajuste[valido]
    interpolada = np.interp(indices, indices[valido], observada)
    for nombre, datos in [('observada', observada), ('interpolada', interpolada)]:
        q1, q3 = np.percentile(datos, [25, 75], method='linear')
        media = datos.mean()
        sd = datos.std(ddof=1)
        iqr = q3 - q1
        print(f'{nombre}: n={len(datos)}, Q1={q1:.4f}, Q3={q3:.4f}, media={media:.6f}, s={sd:.6f}')
        print(f'IQR inferior/superior {q1-1.5*iqr:.6f} {q3+1.5*iqr:.6f}')
        print(f'z inferior/superior {media-3*sd:.6f} {media+3*sd:.6f}')
    print('correlación de Pearson a retardos 1/6/24 h')
    print('pares observados:', ' '.join(
        f'{np.corrcoef(ajuste[:-h][valido[:-h] & valido[h:]], ajuste[h:][valido[:-h] & valido[h:]])[0,1]:.6f}'
        for h in (1, 6, 24)))
    print('serie interpolada:', ' '.join(
        f'{np.corrcoef(interpolada[:-h], interpolada[h:])[0,1]:.6f}' for h in (1, 6, 24)))


def verificar_filtro():
    print('\nPekín: reconstrucción de la respuesta lineal del filtro Savitzky–Golay')
    b = savgol_coeffs(window_length=23, polyorder=2, pos=22, use='conv')
    cronologico = savgol_coeffs(window_length=23, polyorder=2, pos=22, use='dot')
    np.testing.assert_allclose(b, cronologico[::-1], atol=1e-13, rtol=0.0)
    retardos = np.arange(len(b))

    def respuesta(omega):
        return np.exp(-1j * np.asarray(omega)[..., None] * retardos) @ b

    grilla = np.linspace(0, np.pi, 20001)
    punto = int(np.argmax(np.abs(respuesta(grilla))))
    optimo = minimize_scalar(lambda w: -abs(respuesta(w)),
                             bounds=(grilla[punto - 1], grilla[punto + 1]), method='bounded',
                             options={'xatol': 1e-13})
    assert optimo.success
    valor_diurno = respuesta(2 * np.pi / 24)
    print(f'suma {b.sum():.12f}, suma cuadrados {b @ b:.12f}, peso de retardo cero {b[0]:.12f}')
    print('retardos de peso negativo', ' '.join(str(i) for i in retardos[b < 0]))
    print(f'ganancia máxima {abs(respuesta(optimo.x)):.10f}, período {2*np.pi/optimo.x:.10f} h')
    print(f'24 h: ganancia {abs(valor_diurno):.10f}, fase {np.angle(valor_diurno):.10f} rad '
          f'({np.angle(valor_diurno, deg=True):.10f}°)')
    for nombre, valor in [('MA3', np.exp(-1j * (2*np.pi/24) * np.arange(3)).mean()),
                          ('ES(0.5)', 0.5 / (1 - 0.5 * np.exp(-1j * (2*np.pi/24))))]:
        print(f'{nombre} a 24 h: ganancia {abs(valor):.10f}, fase {np.angle(valor):.10f} rad')
    print('sumas de cuadrados de MA3 y ES(0.5) estacionario: 1/3 para ambos')
    print('retardo\tpeso')
    for retardo, peso in enumerate(b):
        print(f'{retardo}\t{peso:+.12f}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_uci', type=Path, help='CSV original de Beijing PM2.5, ya disponible localmente')
    args = parser.parse_args()
    verificar_tablas_santiago()
    verificar_csv(args.csv_uci)
    verificar_filtro()


if __name__ == '__main__':
    main()
