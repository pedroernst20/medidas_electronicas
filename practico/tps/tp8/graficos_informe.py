#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Medidas Electrónicas I - UTN FRC (2026)
TP8: Gráficos para el informe (barrido grueso, barrido fino, ajuste del modelo RLC serie)
Autores: Valentino Rao (402308) - Pedro Ernst (400624)

Genera en ./figuras_informe/:
  - fig_grueso.pdf : relación Vc/Vin del barrido grueso (eje log) con el modelo ajustado
  - fig_fino.pdf   : relación Vc/Vin del barrido fino, interpolación de -3 dB y modelo ajustado
Con --bn genera las mismas figuras en escala de grises en ./figuras_informe/bn/.
"""

import csv
import os
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

L_NOM = 2.4e-3
C_NOM = 22e-9
R_SERIE = 56.0

# Barrido grueso (19/10): Vc de datos_barrido_grueso.csv, Vin (CH2) leído de las capturas a-g
VIN_GRUESO = {1000: 10.6, 2000: 10.6, 5000: 10.6, 10000: 10.2, 20000: 6.00, 50000: 10.5, 100000: 10.8}

def modelo(f, f0, q, k):
    """|Vc/Vin| de un RLC serie medido sobre el capacitor."""
    x = f / f0
    return k / np.sqrt((1 - x**2)**2 + (x / q)**2)

def leer_fino(archivo):
    with open(archivo, encoding='utf-8') as fh:
        filas = list(csv.reader(fh))[1:]
    f = np.array([float(r[0]) for r in filas])
    h = np.array([float(r[2]) / float(r[4]) for r in filas])
    orden = np.argsort(f)
    return f[orden], h[orden]

def leer_grueso(archivo):
    with open(archivo, encoding='utf-8') as fh:
        filas = list(csv.reader(fh))[1:]
    f = np.array([float(r[0]) for r in filas])
    h = np.array([float(r[2]) / VIN_GRUESO[int(float(r[0]))] for r in filas])
    return f, h

def cruces_3db(f, h):
    """f1 y f2 por interpolación lineal sobre el nivel max/sqrt(2)."""
    i = int(np.argmax(h))
    nivel = h[i] / np.sqrt(2)
    f1 = float(np.interp(nivel, h[:i + 1], f[:i + 1]))
    f2 = float(np.interp(nivel, h[i:][::-1], f[i:][::-1]))
    return f[i], h[i], nivel, f1, f2

ESTILO_COLOR = {'med': 'tab:blue', 'modelo': 'tab:orange', 'nivel': 'tab:green',
                'corte': 'tab:red', 'aux': 'tab:gray', 'f0': 'gray'}
ESTILO_BN = {'med': 'black', 'modelo': '0.45', 'nivel': 'black',
             'corte': 'black', 'aux': '0.55', 'f0': '0.6'}

def main(bn=False):
    c = ESTILO_BN if bn else ESTILO_COLOR
    salida = os.path.join('figuras_informe', 'bn') if bn else 'figuras_informe'
    os.makedirs(salida, exist_ok=True)
    plt.rcParams.update({'font.size': 9, 'font.family': 'serif'})

    f, h = leer_fino('datos_fino_placa_nueva.csv')
    p, cov = curve_fit(modelo, f, h, p0=[20e3, 3, 1])
    err = np.sqrt(np.diag(cov))
    f0_aj, q_aj, k_aj = p
    d = 1 / (2 * q_aj)
    f1_aj = f0_aj * (np.sqrt(1 + d * d) - d)
    f2_aj = f0_aj * (np.sqrt(1 + d * d) + d)

    fpk, hpk, nivel, f1, f2 = cruces_3db(f, h)
    q_int = fpk / (f2 - f1)

    print(f"Interpolación: f0={fpk/1e3:.2f} kHz  max={hpk:.3f}  nivel={nivel:.3f}  "
          f"f1={f1/1e3:.2f}  f2={f2/1e3:.2f}  BW={(f2-f1)/1e3:.2f} kHz  Q={q_int:.2f}")
    print(f"Ajuste:        f0={f0_aj/1e3:.2f}±{err[0]/1e3:.2f} kHz  Q={q_aj:.2f}±{err[1]:.2f}  k={k_aj:.3f}  "
          f"f1={f1_aj/1e3:.2f}  f2={f2_aj/1e3:.2f}  BW={(f2_aj-f1_aj)/1e3:.2f} kHz")
    c_eq = 1 / ((2 * np.pi * f0_aj)**2 * L_NOM)
    print(f"C equivalente (L nominal): {c_eq*1e9:.1f} nF   R total: {np.sqrt(L_NOM/c_eq)/q_aj:.0f} ohm")

    # --- Barrido fino ---
    ff = np.linspace(f.min(), f.max(), 600)
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    ax.plot(f / 1e3, h, 'o-', color=c['med'], ms=3, lw=1, label='Medición (interp. lineal)')
    ax.plot(ff / 1e3, modelo(ff, *p), '--', color=c['modelo'], lw=1.2, label='Modelo RLC ajustado')
    ax.axhline(nivel, color=c['nivel'], ls=':', lw=1, label=r'Nivel $-3$ dB')
    ax.plot([f1 / 1e3, f2 / 1e3], [nivel, nivel], 's', color=c['corte'], mfc='white' if bn else c['corte'], ms=4)
    ax.annotate(f'$f_1$={f1/1e3:.2f} kHz', (f1 / 1e3, nivel), xytext=(-6, -16),
                textcoords='offset points', ha='center', fontsize=7)
    ax.annotate(f'$f_2$={f2/1e3:.2f} kHz', (f2 / 1e3, nivel), xytext=(16, 6),
                textcoords='offset points', ha='left', fontsize=7)
    ax.axvline(fpk / 1e3, color=c['f0'], ls=':', lw=0.8)
    ax.set_xlabel('Frecuencia [kHz]')
    ax.set_ylabel(r'$V_C / V_{in}$')
    ax.grid(True, ls='--', alpha=0.5)
    ax.legend(fontsize=6.5, loc='upper right')
    fig.tight_layout()
    fig.savefig(os.path.join(salida, 'fig_fino.pdf'))

    # --- Barrido grueso ---
    fg, hg = leer_grueso('datos_barrido_grueso.csv')
    fl = np.logspace(3, 5, 600)
    fig, ax = plt.subplots(figsize=(3.5, 2.4))
    ax.semilogx(fg / 1e3, hg, 'o', color=c['med'], mfc='white' if bn else c['med'], ms=4, label='Barrido grueso')
    ax.semilogx(f / 1e3, h, '.', color=c['aux'], ms=3, label='Barrido fino')
    ax.semilogx(fl / 1e3, modelo(fl, *p), '--', color=c['modelo'], lw=1.2, label='Modelo RLC ajustado')
    ax.set_xlabel('Frecuencia [kHz]')
    ax.set_ylabel(r'$V_C / V_{in}$')
    ax.grid(True, which='both', ls='--', alpha=0.4)
    ax.legend(fontsize=6.5)
    fig.tight_layout()
    fig.savefig(os.path.join(salida, 'fig_grueso.pdf'))
    print("[OK] Figuras en", os.path.abspath(salida))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main(bn='--bn' in sys.argv[1:])
