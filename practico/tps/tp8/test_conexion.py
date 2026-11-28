#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Medidas Electrónicas I - UTN FRC (2026)
TP8: Test de Conexión Serie (RS-232 / USB) e Instrumental VISA
Autores: Valentino Rao (402308) - Pedro Ernst (400624)
"""

import sys

def test_puertos_serie():
    print("=" * 60)
    print("1. ESCANEO DE PUERTOS COM (RS-232 / USB-Serial)")
    print("=" * 60)
    try:
        import serial
        import serial.tools.list_ports
        
        puertos = list(serial.tools.list_ports.comports())
        if not puertos:
            print("[AVISO] No se detectaron puertos COM conectados.")
            print("        Verificá que el cable USB-RS232 esté enchufado.")
        else:
            print(f"[OK] Se encontraron {len(puertos)} puerto(s) serie:")
            for p in puertos:
                print(f"  -> Puerto: {p.device:<8} | Descripción: {p.description}")
                
            # Filtrar puertos Bluetooth que suelen ser virtuales y dar error
            puertos_utiles = [p for p in puertos if "bluetooth" not in p.description.lower()]
            if not puertos_utiles:
                puertos_utiles = puertos

            for p in puertos_utiles:
                print(f"\nProbando comunicación con {p.device} ({p.description})...")
                for baud in [9600, 19200, 115200]:
                    try:
                        with serial.Serial(p.device, baud, timeout=1.0, write_timeout=1.0) as s:
                            s.reset_input_buffer()
                            s.reset_output_buffer()
                            # Probar *IDN?
                            s.write(b"*IDN?\r\n")
                            import time
                            time.sleep(0.15)
                            resp = s.readline().decode('ascii', errors='ignore').strip()
                            if resp:
                                print(f"  [OK {baud} bps] [RESPUESTA *IDN?]: {resp}")
                                break
                            
                            # Probar ID?
                            s.write(b"ID?\r\n")
                            time.sleep(0.15)
                            resp2 = s.readline().decode('ascii', errors='ignore').strip()
                            if resp2:
                                print(f"  [OK {baud} bps] [RESPUESTA ID?]: {resp2}")
                                break
                            else:
                                print(f"  [INFO] Conectó a {baud} bps pero no hubo eco/respuesta (¿generador encendido y en modo remoto?).")
                    except Exception as ex:
                        print(f"  [ERROR] Falla al abrir {p.device} a {baud} bps: {ex}")
                        break
    except ImportError:
        print("[ERROR] Falta instalar 'pyserial'. Ejecutá: pip install pyserial")

def test_instrumental_visa():
    print("\n" + "=" * 60)
    print("2. ESCANEO DE INSTRUMENTOS VISA / USBTMC (Osciloscopio)")
    print("=" * 60)
    try:
        import pyvisa
        rm = pyvisa.ResourceManager()
        # Filtrar recursos ASRL (puertos serie) para que VISA no choque con PySerial ni corrompa el CH340
        recursos_usbtmc = [r for r in rm.list_resources() if not r.startswith("ASRL")]
        if not recursos_usbtmc:
            print("[INFO] No se detectaron instrumentos USBTMC nativos (osciloscopios USB directos).")
            print("       (El generador se controla por PySerial en la sección 1, lo cual es correcto).")
        else:
            print(f"[OK] Se encontraron {len(recursos_usbtmc)} instrumento(s) USBTMC/VISA:")
            for r in recursos_usbtmc:
                print(f"  -> Recurso: {r}")
                try:
                    inst = rm.open_resource(r)
                    inst.timeout = 2000
                    idn = inst.query("*IDN?").strip()
                    print(f"     Identificación: {idn}")
                    inst.close()
                except Exception as e:
                    print(f"     (No respondió a *IDN?: {e})")
    except ImportError:
        print("[ERROR] Falta instalar 'pyvisa' o 'pyvisa-py'. Ejecutá: pip install pyvisa pyvisa-py")
    except Exception as e:
        print(f"[INFO] Error al inicializar VISA: {e}")

if __name__ == "__main__":
    test_puertos_serie()
    test_instrumental_visa()
    print("\n" + "=" * 60)
    print("Fin del diagnóstico.")
    print("=" * 60)
