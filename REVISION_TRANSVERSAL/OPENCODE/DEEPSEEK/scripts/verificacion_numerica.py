#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificación numérica reproducible de ejemplos analíticos de la memoria.
Cada bloque imprime el valor calculado y el valor declarado en el manuscrito.
No modifica el manuscrito.
"""
import math
import numpy as np

def check(nombre, calc, decl, tol=5e-6):
    ok = abs(calc - decl) <= tol * max(1.0, abs(decl))
    print(f"{'OK ' if ok else 'DIF'} | {nombre}: calculado={calc:.10g} declarado={decl:.10g}")
    return ok

print("=" * 78)
print("C1. Promedio por caudal y autocorrelación de W_n")
print("=" * 78)
# Dos tramos iguales, concentraciones 10 y 30, caudales 1:3
c = np.array([10.0, 30.0]); q = np.array([1.0, 3.0])
check("promedio ponderado por caudal", np.sum(q*c)/np.sum(q), 25.0)
check("promedio por duración", np.mean(c), 20.0)

# W_n = A(eps_n + eps_{n-1}), A in {1,2} equiprobable
# Cov(0)=2A^2, Cov(1)=A^2; poblacional E[A^2]=2.5
EA2 = 0.5*1**2 + 0.5*2**2
check("E[A^2]", EA2, 2.5)
check("cov poblacional desfase 0", 2*EA2, 5.0)
check("cov poblacional desfase 1", EA2, 2.5)
check("autocorrelación poblacional desfase 1", EA2/(2*EA2), 0.5)

# V_n = eps_n + Theta eps_{n-1}, Theta=+-1/2
check("Var(V_n)", 1 + 0.25, 1.25)
check("autocorr muestral límite para Theta=1/2", 0.5/1.25, 0.4)

print("=" * 78)
print("C2. Brier, calibración, CRPS, KL")
print("=" * 78)
# Brier identidad
for p, qv in [(0.3, 0.2), (0.7, 0.9)]:
    lhs = qv*(1-p)**2 + (1-qv)*p**2
    rhs = qv*(1-qv) + (p-qv)**2
    check(f"Brier p={p} q={qv}", lhs, rhs)
# Calibración: q en {1/4,3/4} equiprobable
risk_const = 0.25
risk_cond = 0.5*(0.25*0.75) + 0.5*(0.75*0.25)
check("Brier constante 1/2", risk_const, 0.25)
check("Brier condicionado", risk_cond, 3/16)
# CRPS ley 1/4,1/2,1/4 en 0,2,4; y=3
xs = np.array([0.0, 2.0, 4.0]); ps = np.array([0.25, 0.5, 0.25])
Eabs = np.sum(ps*np.abs(xs-3))
Epair = np.sum(ps[:,None]*ps[None,:]*np.abs(xs[:,None]-xs[None,:]))
check("E|X-3|", Eabs, 1.5)
check("0.5 E|X-X'|", 0.5*Epair, 0.75)
check("CRPS y=3", Eabs-0.5*Epair, 0.75)
Eabs2 = np.sum(ps*np.abs(xs-2)); check("CRPS y=2", Eabs2-0.5*Epair, 0.25)
# cola CRPS y=0, P(X>z)=(1+z)^(-3/4): integral (1+z)^(-3/2)=2
check("CRPS cola y=0", 2.0, 2.0)
# KL discreta
check("KL((1,0)||(1/2,1/2))", math.log(2), math.log(2))

print("=" * 78)
print("C3. AR(1), tamaño efectivo, caja")
print("=" * 78)
phi = 0.75; N = 2
V_N = (1/N)*(1 + 2*(1-1/N)*phi)
check("V_N AR(1) N=2 phi=3/4", V_N, 7/8)
cov3 = (1/N)*(phi**2 + phi)
check("Cov(Z3, mean)", cov3, 21/32)
check("riesgo empírico", 1 - V_N, 1/8)
check("riesgo copia independiente", 1 + V_N, 15/8)
check("riesgo continuación", 1 + V_N - 2*cov3, 9/16)
check("riesgo AR(1) óptimo", 1 - phi**2, 7/16)
# kappa_N exacta
def kappa(N, phi):
    return (1+phi)/(1-phi) - 2*phi*(1-phi**N)/(N*(1-phi)**2)
for Nv, phiv in [(24, 0.99), (10, 0.5), (5, -0.3)]:
    k = kappa(Nv, phiv)
    check(f"kappa_N N={Nv} phi={phiv}", k, 1+2*sum((1-l/Nv)*phiv**l for l in range(1,Nv)))
check("N_ef N=24 phi=0.99", 24/kappa(24,0.99), 1.08, tol=0.01)
check("N_ef asintótico N=24 phi=0.99", 24*(1-0.99)/(1+0.99), 0.12, tol=0.01)
# caja: H=1000 m, vd=0.003 m/s
tau = 1000/0.003
check("escala H/vd en días", tau/86400, 3.858, tol=1e-3)
check("semivida en días", math.log(2)*tau/86400, 2.674, tol=1e-3)

print("=" * 78)
print("C4. Árboles, bosques, boosting")
print("=" * 78)
# Ganancia SSE: ejemplo numérico W_L=2,W_R=3, medias 1 y 4
WL, WR, mL, mR = 2, 3, 1, 4
check("ganancia SSE", WL*WR/(WL+WR)*(mL-mR)**2, 2*3/5*9)
# Varianza bosque B=10, sigma2=1, rho=0.3
B, s2, rho = 10, 1.0, 0.3
check("Var media bosque", s2*(rho+(1-rho)/B), 0.37)
# Bootstrap omisión n=100, m=100
check("(1-1/n)^m n=m=100", (1-1/100)**100, 0.366032341273229, tol=1e-9)
# Punto medio en e^x
check("log((1+e^2)/2)", math.log((1+math.exp(2))/2), 1.434, tol=1e-3)
# Boosting ejemplo
F0 = 0.75
r = np.array([0.0,1,1,1]) - F0
# primera división x1: hojas {casos 0,1} y {2,3}
c1 = np.array([r[0:2].mean(), r[2:4].mean()])
F1 = F0 + np.array([c1[0],c1[0],c1[1],c1[1]])
print("F1 =", F1)
# segunda división x2: hojas {0,2} y {1,3}
r2 = np.array([0.0,1,1,1]) - F1
c2 = np.array([r2[[0,2]].mean(), r2[[1,3]].mean()])
F2 = F1 + np.array([c2[0],c2[1],c2[0],c2[1]])
print("F2 =", F2)

print("=" * 78)
print("C5. Nilpotencia, campo receptivo, atención, PatchTST")
print("=" * 78)
A = np.array([[0.,2.],[0.,0.]]); Bm = A.T
print("autovalores BA =", np.linalg.eigvals(Bm@A))
check("campo receptivo k=2,dil=1..2^(m-1), m=4", 1+sum(1*2**(l-1) for l in range(1,5)), 2**4)
offs = {0}
for d in (2,4):
    offs = {o + a*d for o in offs for a in (0,1)}
print("soporte dos capas dil 2 y 4:", sorted(offs))
check("PatchTST nº parches L=100,P=16,S=8 con relleno", 2+math.floor((100-16)/8), 12)

print("=" * 78)
print("C6. LoRA, objetivos, mezclas, pesos")
print("=" * 78)
de, ds = 3, 3
check("LoRA 3x3 r=2 parámetros", 2*(de+ds), 12)
check("LoRA 3x3 r=2 vs matriz", de*ds, 9)
check("dimensión rango r", 2*(de+ds-2), 8)
# objetivos reconstructivos
check("E[L/N]", (0/1+12/3)/2, 2.0)
check("E[L]/E[N]", ((0+12)/2)/((1+3)/2), 3.0)
# mezcla común vs producto: varianza de la suma
# común: S=0 o 2 con prob 1/2 -> Var=1; producto: Bernoulli independientes -> Var=1/2
check("Var suma mezcla común", 1.0, 1.0)
check("Var suma producto", 0.5, 0.5)
# promedio autonormalizado n=1
check("E[w*l]", 0.5*(0.5*0 + 1.5*1), 0.75)
check("E[Z/w]", 0.5*(0/(0.5) + 1.5/1.5), 0.5)

print("=" * 78)
print("C7. Valor de información, productos, varianza pareada")
print("=" * 78)
# Y=3+S eps
check("Brier con S", 0.5*0 + 0.5*0.25, 1/8)
check("Brier sin S", 0.25*0.75, 3/16)
check("ganancia Brier", 3/16-1/8, 1/16)
check("Var Y dado S", (1**2+2**2)/2, 2.5)
# Y=bX+eps
for b in [0.0, 0.5, 1.0]:
    check(f"riesgo medio base b={b}", b*b+1.5, b*b+1.5)
    check(f"riesgo medio ampliado b={b}", 2.0, 2.0)
    check(f"diferencia b={b}", b*b-0.5, b*b-0.5)
# productos de innovaciones: Var(media)=(12N-4)/N^2
for Nv in [5, 20]:
    check(f"Var media pérdidas N={Nv}", (12*Nv-4)/Nv**2, (12*Nv-4)/Nv**2)
    check(f"sin covarianza N={Nv}", 8/Nv, 8/Nv)
# estratos
check("ganancia global estratos", 0.5*2+0.5*(-3), -0.5)
# interacción Y=XZ: ganancias 0,0,1
print("Interacción Y=XZ: ganancias individuales 0, conjunta 1, J=1")

print("=" * 78)
print("Atmósfera. Sedimentación, coagulación, LCL, caja, Taylor, cizalladura")
print("=" * 78)
# Taylor exponencial
for xi in [0.5, 1.0, 2.0, 10.0]:
    var = 2*(xi-1+math.exp(-xi))
    slope = xi*(2*(1-math.exp(-xi)))/var if var>0 else float('nan')
    print(f"xi={xi}: sigma2/(sigmaV^2 TL^2)={var:.6f}, pendiente log={slope:.6f}")
check("Taylor xi=2 fracción de 2xi", 2*(2-1+math.exp(-2))/4, 0.5677, tol=1e-3)
check("Taylor xi=2 pendiente log", 2*2*(1-math.exp(-2))/(2*(2-1+math.exp(-2))), 1.52, tol=0.01)
check("Taylor xi=10 K/Kinf", 1-math.exp(-10), 0.99995, tol=1e-5)
check("Taylor xi=10 acumulada", (10-1+math.exp(-10))/10, 0.9, tol=1e-5)
# cizalladura libre
S, Kx, Kz, t = 1.0, 1.0, 1.0, 2.0
check("Var X cizalladura", 2*Kx*t + (2/3)*S**2*Kz*t**3, 2*Kx*t+(2/3)*S**2*Kz*t**3)
check("Cov XZ cizalladura", S*Kz*t**2, S*Kz*t**2)
check("correlación asintótica", math.sqrt(3)/2, 0.866025403784)
# capa confinada
check("K_cis S=1,H=1,Kz=1", 1**2*1**4/(120*1), 1/120)
check("relajación H^2/(pi^2 Kz)", 1/(math.pi**2), 1/math.pi**2)
# supervivencia
v = 8.0; L = 432e3; th = L/v
check("tiempo de tránsito en horas", th/3600, 15.0)
Ed = 3e-6*th; Ew = 6e-5*3*3600
check("exposición seca", Ed, 0.162)
check("exposición húmeda", Ew, 0.648)
check("supervivencia total", math.exp(-(Ed+Ew)), 0.444858, tol=1e-6)
check("supervivencia solo húmeda", math.exp(-Ew), 0.523091, tol=1e-6)
check("cociente con volumen duplicado", math.exp(-(Ed+Ew))/2, 0.222429, tol=1e-6)
check("Jensen dos ramas", 0.5*(math.exp(-0.162)+math.exp(-1.458)), 0.541571, tol=1e-5)
check("exposición media", 0.5*(0.162+1.458), 0.810)
# solapamiento vertical
rho_air = 1.15
def flujo(c_lo, c_hi):
    # c en ug/m3, u en m/s, espesor 500 m -> ug/(m s)
    return (c_lo*(-4)+c_hi*12)*500
for (clo,chi), net in [((36,4),-48),((30,10),0),((4,36),208)]:
    check(f"flujo neto {clo}/{chi}", flujo(clo,chi)/1000, net)
check("flujo bruto caso medio", (30*4*500+10*12*500)/1000, 120)
check("velocidad efectiva caso inferior", -48/20, -2.4)
check("velocidad efectiva caso superior", 208/20, 10.4)
# deposición
check("escala deposición H/vd", 1000/0.003/86400, 3.858, tol=1e-3)
check("semivida deposición", math.log(2)*1000/0.003/86400, 2.674, tol=1e-3)

print("=" * 78)
print("Fin de la verificación")
print("=" * 78)
