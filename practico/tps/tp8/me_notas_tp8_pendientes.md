# TP8 — Estado y pendientes

## Placa y montaje

Placa nueva: **L = 2,4 mH, C = 22 nF, R = 56 Ω**. f0 teórica = 21,9 kHz.
- 19/10: CH1 sobre el capacitor, CH2 sobre la salida del generador.
- 22/10: **canales invertidos** (CH2 sobre el capacitor, CH1 sobre el generador). CH1 leyó la mitad que el 19/10 con el capacitor igual, así que el Vin de esos puntos se cargó ×2 para mantener la misma escala. La relación Vc/Vin no depende de cuál canal estuvo mal escalado.

## Estado (22/10/2026)

| Parte | Estado | Archivos |
|---|---|---|
| Barrido grueso (1–100 kHz) | ✅ | `datos_barrido_grueso.csv`, `imagenes/osciloscopio_v2/grueso/a–g` (+ `e_repetida`) |
| Barrido fino (12–32 kHz) | ✅ 22 puntos | `datos_fino_placa_nueva.csv` (crudo del programa: `datos_barrido_fino.csv`), `imagenes/osciloscopio_v2/fino/` |
| 20,5 kHz y 30 kHz | ✅ agregados 22/10 | `fino/20k5`, `fino/30k_repetido` |
| Análisis de Q | ✅ | `curva_resonancia_q.png` |
| FFT | ⚠️ sacada sin zoom X10 | `imagenes/osciloscopio_v2/fft/f0, f1, f2` |
| Fotos de f1/f2 en tiempo | ❌ no se sacaron | — |

## Resultados

| Método | f0 | f1 | f2 | BW | Q |
|---|---|---|---|---|---|
| Interpolación lineal (−3 dB de Vc/Vin) | 19,00 kHz | 14,96 kHz | 21,57 kHz | 6,60 kHz | 2,88 |
| Ajuste del modelo RLC serie | 19,22 ± 0,05 kHz | 16,40 kHz | 22,52 kHz | 6,12 kHz | 3,14 ± 0,06 |

- La interpolación usa la tensión del **capacitor**, cuyo pico cae un poco antes de f0 y da un Q aparente menor.
- El ajuste estima el f0 y el Q reales del circuito (residuo RMS 0,05).
- Con L = 2,4 mH, f0 = 19,2 kHz implica C ≈ 28,6 nF, y Q = 3,1 implica R total ≈ 92 Ω (56 Ω + pérdidas de la bobina).

## Si se vuelve al lab (opcional)

1. **FFT con zoom X10**, ventana Hamming, en 19,2 kHz. Leer el nivel del pico en dBV con cursor vertical, y repetir en f1 y f2 (deberían estar 3 dB abajo).
2. **Fotos en tiempo en f1 y f2** (≈ 15,0 y 21,6 kHz), con CH1, CH2 y frecuencia visibles.
3. Revisar la atenuación de la punta de CH1 en el menú del Rigol.

## Informe (22/10)

- ✅ Rehecho desde cero: `me_tp8.pdf` (16 págs.). Fuente completa en `informe_latex/` (`tp8.tex`, `tp8_bn.tex`, `img/`, `img_bn/`, `codigo/`); para compilar se copia a `/home/valen/facultad/tp8_latex` y después se borra. El borrador viejo quedó en `previo/me_tp8_borrador_10oct.pdf`.
- ✅ `me_tp8.zip` (29/10): todo lo usado para el informe (PDFs, consigna, scripts, CSV, capturas originales y en B/N, fuente LaTeX y README), para pasarle a otro grupo. Probado: compila y los scripts corren desde el zip.
- Figuras a una columna, cada una después del párrafo que la cita. Instrumental en la sección final "Instrumental y guías de ensayo" (como TP3, TP4 y TP7). Grilla de evaluación en el Apéndice B (última página).
- Versión para imprimir en blanco y negro: `me_tp8_bn.pdf` (compilar `tp8_bn.tex`). Usa las capturas de `capturas_bn.py` (fondo blanco, CH1 negro, CH2 gris) y los gráficos de `python graficos_informe.py --bn`.
- Gráficos: `python graficos_informe.py` regenera `figuras_informe/fig_grueso.pdf` y `fig_fino.pdf`.
