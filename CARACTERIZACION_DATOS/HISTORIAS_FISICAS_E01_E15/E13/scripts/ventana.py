"""Parámetros comunes y verificación horaria (con cambio oficial DST) de E13."""
import argparse
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

TZ_NAME = 'America/Asuncion'
TZ = ZoneInfo(TZ_NAME)
H1 = pd.Timedelta(hours=1)
CAMBIO_DST_UTC = pd.Timestamp('2020-10-04 04:00:00')

parser = argparse.ArgumentParser()
parser.add_argument('--inicio-local', default='2020-09-01 20:00')
parser.add_argument('--fin-local', default='2020-10-04 20:00')
parser.add_argument('--zona', default=TZ_NAME)
args, _ = parser.parse_known_args()

TZ = ZoneInfo(args.zona)
INICIO_LOCAL = pd.Timestamp(args.inicio_local, tz=TZ)
FIN_LOCAL = pd.Timestamp(args.fin_local, tz=TZ)
INICIO_UTC = INICIO_LOCAL.tz_convert('UTC').tz_localize(None)
FIN_UTC = FIN_LOCAL.tz_convert('UTC').tz_localize(None)

# Malla física continua en UTC (sin huecos ni duplicados)
T_UTC = pd.date_range(INICIO_UTC, FIN_UTC, freq='h', name='utc')
T_LOCAL = T_UTC.tz_localize('UTC').tz_convert(TZ)
T_LOCAL.name = 'local'
T_LOCAL_ISO = pd.Index([t.isoformat() for t in T_LOCAL], name='local')

HUSO_EJE = 'UTC−4; UTC−3 desde 04/10'


def a_local(ts):
    """Convierte Timestamp, Series o DatetimeIndex en UTC a hora oficial con desfase."""
    if isinstance(ts, pd.Timestamp):
        if pd.isna(ts):
            return pd.NaT
        u = ts.tz_localize('UTC') if ts.tzinfo is None else ts.tz_convert('UTC')
        return u.tz_convert(TZ)
    if isinstance(ts, pd.DatetimeIndex):
        u = ts.tz_localize('UTC') if ts.tz is None else ts.tz_convert('UTC')
        return u.tz_convert(TZ)
    s = pd.to_datetime(ts)
    u = s.dt.tz_localize('UTC') if s.dt.tz is None else s.dt.tz_convert('UTC')
    return u.dt.tz_convert(TZ)


def fmt_local_iso(ts):
    """Devuelve cadena ISO-8601 con desfase oficial (-04:00 o -03:00)."""
    loc = a_local(ts)
    if isinstance(loc, pd.Timestamp):
        return '' if pd.isna(loc) else loc.isoformat()
    return [t.isoformat() if pd.notna(t) else '' for t in loc]


def fmt_local_corta(ts, con_huso=False):
    """Formatea un instante UTC en hora oficial local DD/MM HH:MM."""
    if pd.isna(ts):
        return '—'
    loc = a_local(pd.Timestamp(ts))
    base = loc.strftime('%d/%m %H:%M')
    if not con_huso:
        return base
    off = int(loc.utcoffset().total_seconds() // 3600)
    huso = f'UTC{off:+d}'.replace('-', '−')
    return f'{base} ({huso})'


def verificar_horario():
    """Comprueba continuidad UTC, cambio DST del 04/10 00:00 y ausencia de huecos/duplicados."""
    assert len(T_UTC) == 792, f'Esperadas 792 h, obtenidas {len(T_UTC)}'
    diffs = T_UTC.to_series().diff().dropna()
    assert (diffs == H1).all(), 'Existen huecos o saltos en la malla UTC'
    assert not T_UTC.duplicated().any(), 'Duplicados en UTC'
    assert not T_LOCAL.duplicated().any(), 'Duplicados en hora local con desfase'
    local_naive = T_LOCAL.tz_localize(None)
    assert not local_naive.duplicated().any(), 'Duplicados en hora local civil'
    assert T_LOCAL[0].isoformat() == '2020-09-01T20:00:00-04:00', T_LOCAL[0].isoformat()
    assert T_LOCAL[-1].isoformat() == '2020-10-04T20:00:00-03:00', T_LOCAL[-1].isoformat()

    # Cotejo explícito contra la regla legal (UTC-4 antes de 2020-10-04 04:00 UTC, UTC-3 desde allí)
    esperado_off = np.where(T_UTC < CAMBIO_DST_UTC, -4, -3)
    real_off = np.array([int(t.utcoffset().total_seconds() // 3600) for t in T_LOCAL])
    assert np.array_equal(esperado_off, real_off), 'Desfase oficial distinto de la regla DST'
    esperado_naive = T_UTC + pd.to_timedelta(esperado_off, unit='h')
    assert (local_naive == esperado_naive).all(), 'Inconsistencia en hora civil local'

    # Hora inexistente 2020-10-04 00:00 no debe aparecer
    assert pd.Timestamp('2020-10-04 00:00:00') not in local_naive, 'Aparece hora inexistente 04/10 00:00'

    # Verificación exacta del paso por la transición
    i_dst = T_UTC.get_loc(CAMBIO_DST_UTC)
    assert T_LOCAL[i_dst - 1].isoformat() == '2020-10-03T23:00:00-04:00'
    assert T_LOCAL[i_dst].isoformat() == '2020-10-04T01:00:00-03:00'
    assert (T_UTC[i_dst] - T_UTC[i_dst - 1]) == H1

    return {
        'horas': len(T_UTC),
        'inicio_utc': str(T_UTC[0]),
        'fin_utc': str(T_UTC[-1]),
        'inicio_local': T_LOCAL[0].isoformat(),
        'fin_local': T_LOCAL[-1].isoformat(),
        'antes_dst_utc': str(T_UTC[i_dst - 1]),
        'antes_dst_local': T_LOCAL[i_dst - 1].isoformat(),
        'despues_dst_utc': str(T_UTC[i_dst]),
        'despues_dst_local': T_LOCAL[i_dst].isoformat(),
        'horas_utc_m4': int((real_off == -4).sum()),
        'horas_utc_m3': int((real_off == -3).sum()),
    }


VERIFICACION_HORARIO = verificar_horario()

if __name__ == '__main__':
    for k, v in VERIFICACION_HORARIO.items():
        print(f'{k}: {v}')
