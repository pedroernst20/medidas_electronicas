#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Medidas Electrónicas I - UTN FRC (2026)
TP8: Capturas del Rigol DS1052E aptas para impresión en blanco y negro
Autores: Valentino Rao (402308) - Pedro Ernst (400624)

Remapea la paleta del osciloscopio: fondo negro -> blanco, CH1 (amarillo) -> negro,
CH2 (celeste) -> gris oscuro, traza FFT (violeta) -> negro y retícula -> gris claro.
Sólo cambia colores: la forma y la posición de las señales sobre la retícula no se modifican.
Genera los PNG en imagenes/osciloscopio_v2_bn/ con los mismos nombres que usa el informe.
"""

import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ORIGEN = os.path.join('imagenes', 'osciloscopio_v2')
DESTINO = os.path.join('imagenes', 'osciloscopio_v2_bn')
ESCALA = 3  # ampliación sin interpolar, para que el texto de pantalla no se degrade

# Color RGB del Rigol -> nivel de gris (0 = negro, 255 = blanco)
PALETA = {
    (0, 0, 0): 255,          # fondo
    (32, 32, 32): 228,       # retícula / paneles
    (49, 49, 49): 215,
    (57, 57, 57): 205,
    (65, 65, 65): 175,       # puntos de la retícula
    (90, 90, 90): 175,
    (123, 123, 123): 90,
    (139, 139, 139): 90,
    (255, 255, 0): 0,        # CH1 (amarillo)
    (0, 255, 255): 100,      # CH2 (celeste)
    (255, 255, 255): 0,      # texto blanco
    (255, 131, 0): 60,       # marcadores de disparo (naranja)
    (0, 255, 0): 60,
    (131, 0, 255): 0,        # traza FFT (violeta)
    (49, 0, 98): 70,         # traza FFT (persistencia)
    (213, 164, 90): 80,
}

# nombre en el informe -> archivo de origen, ¿lleva franja de canales invertidos?
CAPTURAS = {
    'grueso_a': ('grueso/a.bmp', False), 'grueso_b': ('grueso/b.bmp', False),
    'grueso_c': ('grueso/c.bmp', False), 'grueso_d': ('grueso/d.bmp', False),
    'grueso_e': ('grueso/e.bmp', False), 'grueso_f': ('grueso/f.bmp', False),
    'grueso_g': ('grueso/g.bmp', False), 'grueso_e_repetida': ('grueso/e_repetida.bmp', True),
    'fino_1': ('fino/1.bmp', False), 'fino_2': ('fino/2.bmp', False),
    'fino_3': ('fino/3.bmp', False), 'fino_4': ('fino/4.bmp', False),
    'fino_20k5': ('fino/20k5.bmp', True), 'fino_30k': ('fino/30k_repetido.bmp', True),
    'tiempo_f0': ('fino/f0_tiempo.bmp', False), 'tiempo_f1': ('fino/f1_tiempo.bmp', False),
    'tiempo_f2': ('fino/f2_tiempo.bmp', False), 'fft_f0': ('fft/fft_f0_final.bmp', False),
}

def a_grises(im):
    rgb = np.asarray(im.convert('RGB')).astype(int)
    # por defecto: luminancia invertida (cubre los íconos de la barra de estado)
    lum = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]
    gris = 255 - lum
    for color, nivel in PALETA.items():
        mascara = np.all(rgb == color, axis=-1)
        gris[mascara] = nivel
    return Image.fromarray(gris.clip(0, 255).astype(np.uint8), 'L')

def franja_canales(im):
    """Agrega debajo la aclaración del montaje del 22/10 (canales invertidos)."""
    try:
        fuente = ImageFont.truetype('arialbd.ttf', 11 * ESCALA)
    except OSError:
        fuente = ImageFont.load_default()
    w, h = im.size
    salida = Image.new('L', (w, h + 34 * ESCALA), 255)
    salida.paste(im, (0, 0))
    d = ImageDraw.Draw(salida)
    d.text((6 * ESCALA, h + 4 * ESCALA), 'Montaje 22/10 (canales invertidos):', fill=0, font=fuente)
    d.text((6 * ESCALA, h + 18 * ESCALA), 'CH1 (negro) = generador', fill=0, font=fuente)
    d.text((170 * ESCALA, h + 18 * ESCALA), 'CH2 (gris) = capacitor', fill=100, font=fuente)
    return salida

def main():
    os.makedirs(DESTINO, exist_ok=True)
    for nombre, (origen, franja) in CAPTURAS.items():
        im = Image.open(os.path.join(ORIGEN, origen))
        bn = a_grises(im)
        bn = bn.resize((bn.width * ESCALA, bn.height * ESCALA), Image.NEAREST)
        if franja:
            bn = franja_canales(bn)
        bn.save(os.path.join(DESTINO, nombre + '.png'), optimize=True)
        print(f'[OK] {nombre}.png  <- {origen}')

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main()
