#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Medidas Electrónicas I - UTN FRC (2026)
TP8: Barrido Automatizado de Frecuencia con Generador GW-Instek vía SCPI (RS-232 / USB)
Autores: Valentino Rao (402308) - Pedro Ernst (400624)
"""

import serial
import serial.tools.list_ports
import time
import sys
import csv
import os

class GeneradorGWInstek:
    def __init__(self, port=None, baudrate=9600, timeout=1.5):
        """Inicializa la comunicación serie con el generador."""
        if port is None:
            puertos = list(serial.tools.list_ports.comports())
            if not puertos:
                print("[ERROR] No se detectaron puertos serie COM. Conectá el cable USB-RS232.")
                sys.exit(1)
            
            # Priorizar dispositivos USB-Serial / CH340 / FTDI / CP210 y descartar Bluetooth
            candidatos = [p for p in puertos if "bluetooth" not in p.description.lower()]
            if not candidatos:
                candidatos = puertos
            
            # Buscar preferentemente CH340 o USB-SERIAL
            preferidos = [p for p in candidatos if any(x in p.description.lower() for x in ["usb", "ch340", "ftdi", "cp210", "serial"])]
            elegido = preferidos[0] if preferidos else candidatos[0]

            port = elegido.device
            print(f"[INFO] Seleccionado puerto serie: {port} ({elegido.description})")

        self.port = port
        self.baudrate = baudrate
        try:
            self.ser = serial.Serial(
                self.port,
                self.baudrate,
                timeout=timeout,
                write_timeout=1.0
            )
            self.ser.reset_input_buffer()
            self.ser.reset_output_buffer()
            time.sleep(0.3)
            print(f"[OK] Conectado exitosamente en {self.port} a {self.baudrate} bps.")
        except Exception as e:
            print(f"[ERROR] No se pudo abrir {self.port}: {e}")
            print("\n[SOLUCIÓN RÁPIDA]:")
            print("  El chip CH340 quedó en estado de fallo en Windows (Error 31).")
            print("  Desconectá el cable USB de la PC, esperá 2 segundos, volvelo a conectar y corré de nuevo el script.")
            sys.exit(1)

    def enviar_comando(self, cmd):
        """Envía un comando SCPI terminando en CRLF."""
        trama = (cmd.strip() + '\r\n').encode('ascii')
        self.ser.write(trama)
        time.sleep(0.06)

    def consultar(self, cmd):
        """Envía una consulta y lee la respuesta."""
        self.enviar_comando(cmd)
        return self.ser.readline().decode('ascii', errors='ignore').strip()

    def test_id(self):
        resp = self.consultar("*IDN?")
        if not resp:
            resp = self.consultar("ID?")
        return resp

    def configurar_salida(self, forma='SIN', amplitud_vpp=5.0, offset_v=0.0):
        print(f"[*] Configurando: Onda={forma}, Amplitud={amplitud_vpp} Vpp, Offset={offset_v} V...")
        self.enviar_comando(f"FUNC {forma}")
        self.enviar_comando(f"AMPL {amplitud_vpp:.2f}VPP")
        self.enviar_comando(f"OFFS {offset_v:.2f}V")
        time.sleep(0.2)

    def fijar_frecuencia(self, freq_hz):
        self.enviar_comando(f"FREQ {freq_hz:.1f}HZ")

    def cerrar(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
            print("[INFO] Puerto serie cerrado.")

def guardar_csv(nombre_archivo, datos, con_vin=False):
    with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        encabezado = ['Frecuencia_Hz', 'Frecuencia_kHz', 'Vout_Vpp', 'Observaciones']
        if con_vin:
            encabezado.append('Vin_Vpp')
        writer.writerow(encabezado)
        for fila in datos:
            writer.writerow(fila)
    print(f"\n[OK] Datos guardados exitosamente en: {os.path.abspath(nombre_archivo)}")

def barrido_grueso(gen):
    frecuencias = [1000, 2000, 5000, 10000, 20000, 50000, 100000]
    print("\n" + "="*60)
    print("--- EXPERIMENTO 1: BARRIDO GRUESO (1 kHz - 100 kHz) ---")
    print("="*60)
    print("Seleccione modalidad:")
    print("  [A] Automático continuo (salto cada 1 s)")
    print("  [B] Asistido / Manual (ingresar Vpp medido en osciloscopio)")
    modo = input("Opción (A/B) [default B]: ").strip().upper()
    modo_manual = (modo != 'A')

    datos = []
    for idx, f in enumerate(frecuencias, start=1):
        gen.fijar_frecuencia(f)
        f_khz = f / 1000.0
        print(f"\n[{idx}/{len(frecuencias)}] Frecuencia: {f_khz:.1f} kHz ({f} Hz)")
        
        vpp_medido = 0.0
        if modo_manual:
            entrada = input("  >> Ingrese Vpp leído en DSO (o Enter para saltear): ").strip().replace(',', '.')
            try:
                vpp_medido = float(entrada) if entrada else 0.0
            except ValueError:
                vpp_medido = 0.0
        else:
            time.sleep(1.0)
        datos.append([f, f_khz, vpp_medido, 'Barrido grueso'])
        
    guardar_csv('datos_barrido_grueso.csv', datos)

def barrido_fino(gen):
    print("\n" + "="*60)
    print("--- EXPERIMENTO 2: BARRIDO FINO ALREDEDOR DE RESONANCIA ---")
    print("="*60)
    try:
        entrada_f0 = input("Frecuencia de resonancia aproximada [kHz] [default 22]: ").strip().replace(',', '.')
        f0_est = float(entrada_f0) * 1000.0 if entrada_f0 else 22000.0

        entrada_span = input("Ancho total de barrido / Span [kHz] [default 20]: ").strip().replace(',', '.')
        span = float(entrada_span) * 1000.0 if entrada_span else 20000.0

        print("\n¿Cuántas mediciones querés hacer para guardar en el Rigol?")
        print("  [Recomendado: 21 puntos (paso 1 kHz; Q bajo ~2.8 => flancos -3dB en ~17 y ~25 kHz)]")
        entrada_puntos = input("Cantidad de puntos (ej: 15, 21, 25) [default 21]: ").strip()
        num_puntos = int(entrada_puntos) if entrada_puntos else 21
        if num_puntos < 3:
            num_puntos = 7
    except ValueError:
        print("[AVISO] Valores no válidos. Usando valores recomendados: f0=22kHz, Span=20kHz, 21 puntos.")
        f0_est = 22000.0
        span = 20000.0
        num_puntos = 21

    f_inicio = max(100.0, f0_est - span / 2.0)
    f_fin = f0_est + span / 2.0
    paso = (f_fin - f_inicio) / (num_puntos - 1)

    print(f"\n[OK] Barrido configurado: de {f_inicio/1000:.2f} kHz a {f_fin/1000:.2f} kHz")
    print(f"     Total: {num_puntos} puntos (paso de {paso/1000:.2f} kHz = {paso:.0f} Hz entre puntos).")
    print("-" * 60)
    print("INSTRUCCIÓN:")
    print("  En cada paso el generador cambiará de frecuencia automáticamente.")
    print("  1. Guardá la captura en el Rigol (botón 'Print' o menú Storage).")
    print("  2. (Opcional) Ingresá el Vpp en la PC para calcular Q automático (o Enter para continuar).")
    print("-" * 60)
    input("Presioná [Enter] cuando estés listo para empezar...")

    datos = []
    vpp_max = 0.0
    f_vpp_max = f0_est

    for i in range(num_puntos):
        f = f_inicio + i * paso
        gen.fijar_frecuencia(f)
        f_khz = f / 1000.0
        
        # Etiqueta visual para ubicar el centro
        marca = " <-- PICO CENTRAL APROX" if abs(f - f0_est) < (paso / 2.0) else ""
        print(f"\n>> [{i+1}/{num_puntos}] Frecuencia: {f_khz:.2f} kHz{marca}")
        print("   -> [Pendrive]: Guardá captura en Rigol (botón Print)")
        
        entrada = input("   -> [PC]: Ingresá Vpp CH1 (placa) [V] (o Enter para saltear): ").strip().replace(',', '.')
        entrada_vin = input("   -> [PC]: Ingresá Vpp CH2 (generador) [V] (o Enter para saltear): ").strip().replace(',', '.')
        vpp = 0.0
        vin = 0.0
        try:
            vpp = float(entrada) if entrada else 0.0
        except ValueError:
            vpp = 0.0
        try:
            vin = float(entrada_vin) if entrada_vin else 0.0
        except ValueError:
            vin = 0.0

        # CH2 cae cerca de resonancia por la Rout de 50 ohm del GF: se compara la relación CH1/CH2
        nivel = vpp / vin if (vpp > 0 and vin > 0) else vpp
        if nivel > vpp_max:
            vpp_max = nivel
            f_vpp_max = f

        datos.append([f, f_khz, vpp, f'Punto {i+1} de {num_puntos}', vin])

    guardar_csv('datos_barrido_fino.csv', datos, con_vin=True)

    # Resumen rápido si ingresó tensiones
    puntos_con_vpp = [d for d in datos if d[2] > 0]
    if len(puntos_con_vpp) >= 3:
        usa_ratio = all(d[4] > 0 for d in puntos_con_vpp)
        unidad = "(CH1/CH2)" if usa_ratio else "Vpp"
        v_3db = vpp_max / 1.4142
        print("\n" + "="*60)
        print("RESUMEN PRELIMINAR DE MEDICIÓN:")
        print(f"  Frecuencia de pico f0:     {f_vpp_max/1000:.2f} kHz")
        print(f"  Máximo:                    {vpp_max:.3f} {unidad}")
        print(f"  Nivel a -3 dB (máx / √2):  {v_3db:.3f} {unidad}")
        print("="*60)
        print("[LISTO] Ejecutá 'python analisis_resonancia_q.py' para obtener el gráfico y Q exacto.")
    else:
        print("\n[LISTO] Se completaron las frecuencias y se guardaron las capturas.")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    print("=" * 60)
    print("CONTROL DE GENERADOR DE FUNCIONES GW-INSTEK (TP8)")
    print("=" * 60)
    
    # Puerto COM: ingresar número o dejar vacío para detección automática
    pto = input("Ingrese puerto COM (ej: COM3, o Enter para detectar): ").strip().upper()
    pto_sel = pto if pto else None

    gen = GeneradorGWInstek(port=pto_sel, baudrate=9600)
    
    # Test de identificación
    ident = gen.test_id()
    print(f"[TEST ID]: {ident}")

    # Configuración de señal senoidal 5 Vpp
    gen.configurar_salida(forma='SIN', amplitud_vpp=5.0, offset_v=0.0)

    while True:
        print("\nMENÚ DE ACCIONES:")
        print("  1. Ejecutar Experimento 1 (Barrido Grueso: 1k - 100k)")
        print("  2. Ejecutar Experimento 2 (Barrido Fino en Resonancia)")
        print("  3. Fijar frecuencia puntual manual")
        print("  4. Salir")
        sel = input("Seleccione (1-4): ").strip()
        
        if sel == '1':
            barrido_grueso(gen)
        elif sel == '2':
            barrido_fino(gen)
        elif sel == '3':
            try:
                f_man = float(input("Frecuencia en kHz: ").replace(',', '.')) * 1000.0
                gen.fijar_frecuencia(f_man)
                print(f"[OK] Frecuencia fijada en {f_man/1000:.3f} kHz.")
            except ValueError:
                print("[ERROR] Valor no válido.")
        elif sel == '4':
            break
        else:
            print("[OPCION INVALIDA]")

    gen.cerrar()
