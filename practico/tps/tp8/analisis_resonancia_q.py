#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Medidas Electrónicas I - UTN FRC (2026)
TP8: Procesamiento de Datos de Resonancia LC y Determinación del Factor de Calidad (Q)
Autores: Valentino Rao (402308) - Pedro Ernst (400624)

Lee los datos guardados en CSV (ej. datos_barrido_fino.csv) generados por barrido_gf.py,
determina f0, Vmax, las frecuencias a -3 dB (f1 y f2), el ancho de banda BW y el factor Q.
Genera además el gráfico de la curva de resonancia con visualización profesional.
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import csv

USA_RATIO = False

def cargar_datos(archivo_csv):
    """Carga los datos de frecuencia y tensión desde un archivo CSV."""
    if not os.path.exists(archivo_csv):
        print(f"[ERROR] No se encontró el archivo: {archivo_csv}")
        return None, None

    freqs = []
    vpp = []
    vin = []
    with open(archivo_csv, mode='r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for fila in reader:
            if not fila or len(fila) < 3:
                continue
            try:
                f_val = float(fila[0])
                v_val = float(fila[2])
                vin_val = float(fila[4]) if len(fila) >= 5 and fila[4] else 0.0
                if v_val > 0:  # Filtrar puntos donde no se cargó medición
                    freqs.append(f_val)
                    vpp.append(v_val)
                    vin.append(vin_val)
            except ValueError:
                continue

    if len(freqs) < 3:
        print("[AVISO] Se requieren al menos 3 puntos de medición válidos para procesar la curva.")
        return None, None

    # Si hay Vpp del generador (CH2) en todos los puntos, se usa la relación CH1/CH2:
    # cerca de resonancia la salida del GF cae por su Rout de 50 ohm.
    global USA_RATIO
    USA_RATIO = all(v > 0 for v in vin)
    if USA_RATIO:
        vpp = [v / vi for v, vi in zip(vpp, vin)]
        print("[INFO] Se usa la relación CH1/CH2 (Vout/Vin) en lugar de Vpp absoluto.")

    # Ordenar por frecuencia por seguridad
    puntos = sorted(zip(freqs, vpp), key=lambda x: x[0])
    freqs_arr = np.array([p[0] for p in puntos])
    vpp_arr = np.array([p[1] for p in puntos])
    return freqs_arr, vpp_arr

def interpolar_corte(freqs, vpp, v_corte):
    """Halla f1 y f2 interpolando linealmente los cruces por v_corte."""
    idx_max = np.argmax(vpp)
    f0 = freqs[idx_max]

    # Rama izquierda (f < f0)
    rama_izq_f = freqs[:idx_max+1]
    rama_izq_v = vpp[:idx_max+1]
    f1 = None
    if len(rama_izq_f) >= 2 and np.min(rama_izq_v) <= v_corte <= np.max(rama_izq_v):
        f1 = float(np.interp(v_corte, rama_izq_v, rama_izq_f))

    # Rama derecha (f > f0)
    rama_der_f = freqs[idx_max:]
    rama_der_v = vpp[idx_max:]
    f2 = None
    if len(rama_der_f) >= 2 and np.min(rama_der_v) <= v_corte <= np.max(rama_der_v):
        # Invertir para interpolar con x monótona creciente en np.interp
        f2 = float(np.interp(v_corte, rama_der_v[::-1], rama_der_f[::-1]))

    return f0, f1, f2

def procesar_curva(archivo_csv='datos_barrido_fino.csv'):
    print("=" * 65)
    print("  ANÁLISIS DE RESONANCIA Y FACTOR DE CALIDAD (Q) - TP8")
    print("=" * 65)

    if not os.path.exists(archivo_csv):
        # Buscar alternativas
        if os.path.exists('datos_barrido_grueso.csv'):
            print(f"[INFO] '{archivo_csv}' no encontrado. Usando 'datos_barrido_grueso.csv'.")
            archivo_csv = 'datos_barrido_grueso.csv'
        else:
            archivo_csv = input("Ingrese el nombre del archivo CSV con los datos: ").strip()

    freqs, vpp = cargar_datos(archivo_csv)
    if freqs is None:
        return

    idx_max = np.argmax(vpp)
    v_max = vpp[idx_max]
    v_3db = v_max / np.sqrt(2.0)

    f0, f1, f2 = interpolar_corte(freqs, vpp, v_3db)

    print("\n--- RESULTADOS EXPERIMENTALES ---")
    print(f"  Archivo analizado:         {os.path.basename(archivo_csv)}")
    print(f"  Puntos medidos válidos:    {len(freqs)}")
    unidad = "(CH1/CH2)" if USA_RATIO else "Vpp"
    print(f"  Máximo (Vmax):             {v_max:.4f} {unidad}")
    print(f"  Frecuencia resonancia f0:  {f0 / 1000.0:.3f} kHz ({f0:.1f} Hz)")
    print(f"  Nivel a -3 dB (Vmax / √2): {v_3db:.4f} {unidad}")

    q_calc = None
    bw = None
    if f1 is not None and f2 is not None:
        bw = f2 - f1
        q_calc = f0 / bw
        print(f"  Frecuencia de corte f1:    {f1 / 1000.0:.3f} kHz")
        print(f"  Frecuencia de corte f2:    {f2 / 1000.0:.3f} kHz")
        print(f"  Ancho de banda (BW):       {bw / 1000.0:.3f} kHz ({bw:.1f} Hz)")
        print(f"  >> FACTOR DE CALIDAD (Q):  {q_calc:.2f}")
    else:
        print("  [AVISO] Los datos medidos no cruzan el nivel de -3 dB en ambos flancos.")
        print("          Asegúrese de haber tomado puntos con caída de tensión a ambos lados de f0.")

    # Graficación con Matplotlib
    plt.figure(figsize=(10, 6), dpi=120)
    plt.plot(freqs / 1000.0, vpp, 'bo-', label='Mediciones experimentales', linewidth=1.5, markersize=5)

    # Curva suave por interpolación spline si hay suficientes puntos
    try:
        from scipy.interpolate import make_interp_spline
        if len(freqs) >= 4:
            f_smooth = np.linspace(freqs.min(), freqs.max(), 300)
            spline = make_interp_spline(freqs, vpp, k=3)
            v_smooth = spline(f_smooth)
            plt.plot(f_smooth / 1000.0, v_smooth, 'b--', alpha=0.5, label='Ajuste suave (Spline)')
    except Exception:
        pass

    # Marcar resonancia
    plt.axvline(f0 / 1000.0, color='red', linestyle=':', label=f'f0 = {f0/1000.0:.3f} kHz')
    plt.axhline(v_3db, color='green', linestyle='--', label=f'Nivel -3 dB ({v_3db:.3f} {unidad})')

    # Marcar puntos f1 y f2
    if f1 and f2:
        plt.plot([f1 / 1000.0, f2 / 1000.0], [v_3db, v_3db], 'ro', markersize=7)
        plt.annotate(f'f1 = {f1/1000.0:.2f} kHz', (f1 / 1000.0, v_3db),
                     textcoords="offset points", xytext=(-20, 10), ha='center', color='darkred')
        plt.annotate(f'f2 = {f2/1000.0:.2f} kHz', (f2 / 1000.0, v_3db),
                     textcoords="offset points", xytext=(20, 10), ha='center', color='darkred')

        # Cuadro de texto resumen
        texto_resumen = (
            f"f0 = {f0/1000.0:.3f} kHz\n"
            f"Máx = {v_max:.3f} {unidad}\n"
            f"BW = {bw/1000.0:.3f} kHz\n"
            f"Q = {q_calc:.2f}"
        )
        plt.gca().text(0.78, 0.65, texto_resumen, transform=plt.gca().transAxes,
                       fontsize=11, bbox=dict(boxstyle="round,pad=0.5", facecolor="wheat", alpha=0.8),
                       verticalalignment='top')

    plt.title('Curva de Resonancia Circuito RLC Serie - TP8', fontsize=14, fontweight='bold')
    plt.xlabel('Frecuencia [kHz]', fontsize=12)
    plt.ylabel('Vout / Vin (CH1/CH2)' if USA_RATIO else 'Tensión de Salida [Vpp]', fontsize=12)
    plt.grid(True, which='both', linestyle='--', alpha=0.7)
    plt.legend(loc='upper right')
    plt.tight_layout()

    nombre_fig = 'curva_resonancia_q.png'
    plt.savefig(nombre_fig, dpi=300)
    print(f"\n[OK] Gráfico exportado en: {os.path.abspath(nombre_fig)}")
    print("[INFO] Mostrando gráfico en pantalla...")
    plt.show()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    archivo = sys.argv[1] if len(sys.argv) > 1 else 'datos_barrido_fino.csv'
    procesar_curva(archivo)
