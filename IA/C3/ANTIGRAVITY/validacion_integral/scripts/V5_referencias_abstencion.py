"""V5. Disponibilidad efectiva, versiones, referencias estacionales y abstenciones (prioridad 6).

(a) Fórmula del homólogo n+h-s*ceil(h/s) frente a búsqueda exhaustiva del último índice <= n congruente con n+h.
(b) Catálogo con versiones y latencia: selección por validez, por acceso y por versión; fuga si se elige por el índice objetivo sin filtrar acceso.
(c) Abstención de una referencia: inversión del orden entre el subconjunto común y todos los orígenes (aritmética exacta).
(d) Selección por disponibilidad del blanco (verificación ausente): sesgo de la media de pérdidas.
"""
from fractions import Fraction as F
from math import ceil

print('== (a) homólogo en malla regular inmediata')
bad = 0
for s in range(1, 13):
    for n in range(0, 80):
        for h in range(1, 60):
            formula = n + h - s * ceil(h / s)
            brute = max(i for i in range(-200, n + 1) if (i - (n + h)) % s == 0)
            if formula != brute or not (n - s < formula <= n):
                bad += 1
print('discrepancias:', bad, '(s=1..12, n=0..79, h=1..59)')

print('\n== (b) catálogo (índice de validez, versión, acceso, valor); blanco 26, período 4')
cat = [(18, 1, 18, 25), (22, 1, 25, 42), (22, 2, 28, 99), (23, 1, 23, 63)]
def admisibles(corte):
    return [r for r in cat if r[0] <= corte and r[2] <= corte]
def ultimo(rows):
    return max(rows, key=lambda r: (r[0], r[2], r[1])) if rows else None
for corte in (24, 25, 28):
    adm = admisibles(corte)
    pers = ultimo(adm)
    est = ultimo([r for r in adm if (r[0] - 26) % 4 == 0])
    print(f'corte {corte}: persistencia {pers}, homólogo estacional {est}')
corte = 25
fuga = max([r for r in cat if (r[0] - 26) % 4 == 0 and r[0] <= corte], key=lambda r: (r[0], r[1]))
print(f'selección sólo por índice y versión máxima (sin filtrar acceso) al corte 25: {fuga} -> usa un valor accesible en {fuga[2]} > 25 (fuga)')
f24 = 24 + 2 - 4 * ceil(2 / 4)
print('fórmula (2.177) con n=24, h=2, s=4 da índice', f24, '(asume disponibilidad inmediata; el catálogo con latencia entrega 18 al corte 24)')

print('\n== (c) abstención: orden entre referencia con abstención (P) y modelo (M) en subconjunto común y en todos los orígenes')
pQ, pE = F(4, 5), F(1, 5)                 # régimen tranquilo / episodio
availQ, availE = F(1), F(1, 4)            # P emite sólo si dispone de la última lectura
mseP = {'Q': F(1, 2), 'E': F(3)}          # error cuadrático de P cuando emite
mseM = {'Q': F(3, 5), 'E': F(2)}          # error cuadrático de M (siempre emite)
mseC = {'Q': F(1), 'E': F(3)}             # climatología (siempre disponible; respaldo de P)
pA = pQ * availQ + pE * availE
com_P = (pQ * availQ * mseP['Q'] + pE * availE * mseP['E']) / pA
com_M = (pQ * availQ * mseM['Q'] + pE * availE * mseM['E']) / pA
all_M = pQ * mseM['Q'] + pE * mseM['E']
all_Pfb = pQ * availQ * mseP['Q'] + pE * availE * mseP['E'] + pE * (1 - availE) * mseC['E']
print(f'P(P emite) = {pA} = {float(pA):.3f}')
print(f'subconjunto común: MSE_P = {com_P} = {float(com_P):.4f}   MSE_M = {com_M} = {float(com_M):.4f}   -> gana P')
print(f'todos los orígenes: MSE_M = {all_M} = {float(all_M):.4f}   MSE_P con respaldo climatológico = {all_Pfb} = {float(all_Pfb):.4f}   -> gana M')
print('la inversión no contradice ninguna pérdida condicionada: R = R_comun P(A=1) + R_ausentes P(A=0); el promedio común estima E[L | A=1].')

print('\n== (d) selección por disponibilidad del blanco (monitor ausente más a menudo en episodios)')
verE = F(1, 4)   # probabilidad de que el blanco llegue a verificarse en episodios; 1 en tranquilo
mse_true = pQ * mseM['Q'] + pE * mseM['E']
mse_ver = (pQ * mseM['Q'] + pE * verE * mseM['E']) / (pQ + pE * verE)
print(f'MSE de M con todos los blancos = {mse_true} = {float(mse_true):.3f};  sólo blancos verificados = {mse_ver} = {float(mse_ver):.3f} (subestima en {float(mse_true - mse_ver):.3f})')
print('esta disponibilidad no se conoce al corte: no es un evento de G_n y no puede tratarse como abstención de la regla.')
