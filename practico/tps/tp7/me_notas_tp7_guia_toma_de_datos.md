# Resumen y Guía de Toma de Datos - TP7: Medidas Electrónicas I

**Tema:** Medición y Análisis de Señales con Osciloscopio de Almacenamiento Digital (DSO) - Módulo Matemático / Transformada Rápida de Fourier (FFT).  
**Objetivos:**
- Dominar el análisis espectral en el dominio de la frecuencia mediante el módulo matemático FFT integrado en el osciloscopio digital.
- Comparar las funciones ventana (Hanning, Flattop, Rectangular, Blackman) analizando la relación de compromiso entre resolución en frecuencia y precisión de amplitud.
- Experimentar el fenómeno de submuestreo y frecuencias falsas (Alias) verificando el Teorema de Muestreo de Nyquist.
- Analizar en frecuencia señales moduladas en amplitud (AM) y frecuencia (FM).
- Medir los productos de intermodulación de tercer orden (IMD3) en dispositivos alineales.
- Evaluar la Distorsión Armónica Total (THD %) en un amplificador transistorizado comparando las condiciones de lazo abierto y lazo cerrado.
- **Entregable Oficial:** PDF compilado en LaTeX: [[me_tp7.pdf]]

---

## 👥 Asignación de Roles del Grupo

| Integrante | Coordinador (ECG) | Operador 1 (EO1) | Operador 2 (EO2) | Documentación (ED) |
| :--- | :---: | :---: | :---: | :---: |
| Pedro Ernst (400624) | [ ] | [x] | [ ] | [x] |
| Valentino Rao (402308) | [ ] | [ ] | [x] | [x] |

---

## 🧰 Materiales e Instrumental General del Práctico

* **Osciloscopio Digital de Almacenamiento (DSO):** Rigol DS1052E (ID O-192, 50 MHz, 1 GSa/s, módulo matemático FFT, filtro limitador a 20 MHz).
* **Generadores de Señales (2 unidades):**
  * **G1:** Gw Instek GFG-3015 ($0{,}01\,\text{Hz} - 15\,\text{MHz}$, VCF, atenuador).
  * **G2:** Gw Instek GFG-3015 ($0{,}01\,\text{Hz} - 15\,\text{MHz}$, modulante senoidal, cuadrada, triangular).
* **Multímetro Digital True RMS:** UNI-T UT89X (6000 cuentas, medición de CC y tensiones eficaces).
* **Módulos de Circuito de la Cátedra:**
  * Circuito modulador de amplitud a diodo (1N4148) con tanque sintonizado LC ($L = 1\,\text{mH}, C = 10\,\text{nF}$, resonante a $\approx 50-51{,}5\,\text{kHz}$).
  * Placa didáctica de "Amplificador transistorizado de dos etapas" (Clase A, alimentación $+12\,\text{V}$ con jumpers de lazo abierto/cerrado).
* **Accesorios:** Puntas de prueba pasivas Rigol PVP2150 $\times 10$ compensadas ($10\,\text{M}\Omega \parallel 15\,\text{pF}$), cables BNC-BNC, adaptadores T-BNC, conectores cocodrilo.

---

## 🔲 Actividad 1: Análisis de una Forma de Onda Cuadrada (FFT y Funciones Ventana)

### 🎯 Parámetros en el Tiempo
* Onda cuadrada: $f = 1{,}000\,\text{kHz}$
* Tensión pico a pico: $V_{pp} = 10{,}4\,\text{V}$
* Tensión eficaz temporal: $V_{rms} = 4{,}94\,\text{V}$
* Captura temporal: `NewFile0.bmp` / `NewFile0.png`

### 📊 Tabla de Toma de Datos: Componentes Armónicas (Ventana Blackman en Rigol DS1052E)

| Armónica | Orden ($n$) | Frecuencia Medida | Amplitud en FFT [dBV] | Tensión Eficaz ($V_n = 10^{\frac{\text{dBV}}{20}}$) [$V_{\text{rms}}$] | $V_n^2$ [$V^2$] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Fundamental ($V_1$)** | 1 | 1,00 kHz | $+10{,}0\,\text{dBV}$ | $3{,}162\,\text{V}$ | $10{,}000$ |
| **3ra Armónica ($V_3$)** | 3 | 3,00 kHz | $0{,}0\,\text{dBV}$ | $1{,}000\,\text{V}$ | $1{,}000$ |
| **5ta Armónica ($V_5$)** | 5 | 5,00 kHz | $-3{,}0\,\text{dBV}$ | $0{,}708\,\text{V}$ | $0{,}501$ |
| **7ma Armónica ($V_7$)** | 7 | 7,00 kHz | $-6{,}0\,\text{dBV}$ | $0{,}501\,\text{V}$ | $0{,}251$ |
| **9na Armónica ($V_9$)** | 9 | 9,00 kHz | $-8{,}0\,\text{dBV}$ | $0{,}398\,\text{V}$ | $0{,}158$ |
| **11va Armónica ($V_{11}$)** | 11 | 11,00 kHz | $-10{,}0\,\text{dBV}$ | $0{,}316\,\text{V}$ | $0{,}100$ |
| **13va Armónica ($V_{13}$)** | 13 | 13,00 kHz | $-11{,}0\,\text{dBV}$ | $0{,}282\,\text{V}$ | $0{,}080$ |

$$V_{\text{ef (calculado)}} = \sqrt{\sum_{k=1}^7 V_k^2} = \sqrt{12{,}090} = \mathbf{3{,}48\,\text{V}}$$

*Contraste con tiempo:* El valor calculado representa el $70{,}4\%$ de los $4{,}94\,\text{V}$ temporales debido al truncamiento de los infinitos armónicos superiores de la onda cuadrada y a la atenuación de la ventana.

### 📸 Registro Fotográfico y Capturas DSO
* `NewFile0.bmp` / `NewFile0.png`: Señal cuadrada en el dominio del tiempo.
* `NewFile1.bmp` / `NewFile1.png`: Espectro FFT con ventana Blackman general.
* `NewFile2.bmp` / `NewFile2.png`: Medición de componentes armónicas con cursores.
* `NewFile5.bmp` / `NewFile5.png`: Comparación con ventana Rectangular (fuerte spectral leakage).

---

## 📶 Actividad 2: Análisis de un Tren de Pulsos con Simetría Variable

### 🎯 Parámetros Ajustados
* Período nominal: $T = 1\,\text{ms}$ ($f = 1\,\text{kHz}$)
* Ancho de pulso: $\tau = 250\,\mu\text{s}$
* Ciclo de trabajo: $D = \frac{\tau}{T} = 25\%$
* Tensión medida en tiempo: $V_{pp} = 10{,}4\,\text{V}$, $V_{rms} = 5{,}11\,\text{V}$ (`NewFile7.bmp`)

### 📊 Determinación del Período $T$ (Separación de Picos)
* Frecuencias de picos medidos: $f_1 = 1\,\text{kHz}, f_2 = 2\,\text{kHz}, f_3 = 3\,\text{kHz}, f_4 = 5\,\text{kHz}, f_5 = 6\,\text{kHz}$ (en $4\,\text{kHz}$ la 4ta armónica es nula).
* $\Delta f_n$: $1\,\text{kHz}, 1\,\text{kHz}, 1\,\text{kHz}, 2\,\text{kHz}, 1\,\text{kHz} \implies \Delta f_n(\text{promedio}) = 1{,}2\,\text{kHz}$.
* $T_{\text{calc}} = \frac{1}{1{,}2\,\text{kHz}} = 0{,}83\,\text{ms}$ (concordante con $1\,\text{ms}$ nominal).

### 📊 Determinación del Ancho de Pulso $\tau$ (Valles de la Envolvente Sinc)
* Frecuencias de ceros con ventana Blackman (`NewFile9.bmp`):
  * $f_a = 4\,\text{kHz} \implies \Delta f_{\min 1} = 4\,\text{kHz}$
  * $f_b = 8\,\text{kHz} \implies \Delta f_{\min 2} = 4\,\text{kHz}$
  * $f_c = 12\,\text{kHz} \implies \Delta f_{\min 3} = 4\,\text{kHz}$
* $\Delta f_{\min}(\text{promedio}) = 4\,\text{kHz}$
* $\tau_{\text{calc}} = \frac{1}{\Delta f_{\min}} = \frac{1}{4\,\text{kHz}} = 0{,}25\,\text{ms} = \mathbf{250\,\mu\text{s}}$ (**Coincidencia exacta con el ajuste del generador**).

### 📊 Componente Continua (DC a 0 Hz)
* Medida con cursor FFT (`NewFile11.bmp`): $8\,\text{dBV}_{rms} \implies 10^{8/20} = \mathbf{2{,}51\,\text{V}}$.
* Medida con multímetro digital en CC: $\mathbf{2{,}50\,\text{V}}$ (Error $<0{,}4\%$).

---

## 🌀 Actividad 3: Observación de Frecuencias "Alias" (Submuestreo)

### 🎯 Parámetros y Procedimiento
* Tasa de muestreo configurada: $f_s = 25{,}0\,\text{kSa/s} \implies f_{\text{Nyquist}} = \frac{f_s}{2} = 12{,}5\,\text{kHz}$.
* **Señal Senoidal:** Al inyectar $f_{in} \le 12{,}5\,\text{kHz}$, el pico avanza a la derecha. Al superar los $12{,}5\,\text{kHz}$, el pico no sale por la derecha sino que "rebota" y retrocede hacia el origen como un alias: $f_{\text{alias}} = |25\,\text{kHz} - f_{in}|$.
  * Fotos: `foto1.jpg`, `foto2.jpg`.
* **Onda Cuadrada:** Como contiene armónicos impares teóricamente infinitos, todas las componentes que superan $12{,}5\,\text{kHz}$ se pliegan de manera múltiple y caótica, generando un espectro con abundantes rayas fantasmas.
  * Fotos: `foto3.jpg`, `foto4.jpg`, `foto5.jpg`.

---

## 📻 Actividad 4: Análisis de una Señal Modulada en Amplitud (AM)

### 🎯 Circuito y Mediciones
* Circuito modulador a diodo 1N4148 con tanque paralelo $L = 1\,\text{mH}, C = 10\,\text{nF}$ ($f_0 \approx 50{,}3\,\text{kHz}$).
* Envolvente en tiempo: $1\,\text{ms/div}$, $500\,\text{mV/div}$ (`NewFile12.bmp`).
* Espectro en FFT con ventana Hanning y Zoom $\times 10$ (`foto8.jpg`):
  * Frecuencia portadora: $f_c = 50\,\text{kHz}$, Amplitud: $V_{c} = -5{,}0\,\text{dBV}$.
  * Frecuencias laterales: $f_{LSB} = 49\,\text{kHz}$, $f_{USB} = 51\,\text{kHz}$, Amplitud: $V_{BL} = -19{,}5\,\text{dBV}$.
  * Frecuencia modulante diferencial: $\Delta f = 1\,\text{kHz}$.

### 📊 Cálculo del Índice de Modulación $m$
$$m_{\text{dB}} = V_{BL(\text{dBV})} - V_{c(\text{dBV})} + 6\,\text{dB} = -19{,}5 - (-5{,}0) + 6 = -8{,}5\,\text{dB}$$
$$m = 10^{\frac{-8{,}5}{20}} = 0{,}376 \implies \mathbf{m = 37{,}6\%}$$

* Variantes modulantes: Cuadrada (`foto6.jpg`), Triangular (`foto7.jpg`).
* Comparación de ventanas: Blackman (`foto9.jpg`), Rectangular (`foto10.jpg`).

---

## 🔀 Actividad 5: Productos de Intermodulación de 3er Orden (IMD3)

### 🎯 Parámetros y Mediciones
* Frecuencia de resonancia del tanque: $f_0 = 51{,}5\,\text{kHz}$.
* Excitación con dos tonos senoidales: $f_1 = 49\,\text{kHz}$ y $f_2 = 51\,\text{kHz}$ ($\Delta f = 2\,\text{kHz}$).
* Productos de intermodulación de 3er orden medidos:
  * $2f_1 - f_2 = 2(49) - 51 = \mathbf{47\,\text{kHz}}$
  * $2f_2 - f_1 = 2(51) - 49 = \mathbf{53\,\text{kHz}}$
* **Rechazo de IMD3:** $\mathbf{\Delta(\text{dB}) = 35{,}2\,\text{dB}}$
* Fotos: Montaje en protoboard (`foto11.jpg`), espectro de 4 tonos (`foto12.jpg`).

---

## 📻 Actividad 6: Análisis de una Señal Modulada en Frecuencia (FM)

### 🎯 Circuito y Mediciones
* Modulante $G_2$ ($1\,\text{kHz}$) conectado a través de potenciómetro de $1\,\text{k}\Omega$ a entrada VCF de $G_1$ (portadora $50\,\text{kHz}$).
* Frecuencias registradas: Portadora $49{,}7\,\text{kHz}$, laterales en $48{,}7\,\text{kHz}$ y $50{,}7\,\text{kHz}$ ($\Delta f = 1\,\text{kHz}$).
* **Anulación de portadora:** Al variar la modulación hasta alcanzar la primera raíz de Bessel ($J_0(\beta_1) = 0 \implies \beta \approx 2{,}405$), la portadora central se suprime por completo (`foto13.jpg`).
* Modulante cuadrada / FSK: `foto14.jpg`. Modulante triangular: `foto15.jpg`.
* Ventanas: Flattop (`foto16.jpg`), Rectangular (`foto17.jpg`).

---

## 🔊 Actividad 7: Medición de Distorsión Armónica Total (THD %) en Amplificador

### 🎯 Circuito y Condiciones
* Amplificador de audio didáctico de dos etapas Clase A, alimentación $+12\,\text{V}$.
* Máxima excursión simétrica sin recorte: $6-7\,\text{V}_{pp}$ (`foto18.jpg`).
* Filtro limitador de ancho de banda del DSO a $20\,\text{MHz}$ activado. Ventana Flattop.

### 📊 Tabla Comparativa de Resultados: Lazo Abierto vs Lazo Cerrado

| Parámetro | Lazo Abierto (Sin Feedback) | Lazo Cerrado (Con Feedback Negativo) |
| :--- | :---: | :---: |
| **Fundamental $V_1$ ($1\,\text{kHz}$)** | $+7{,}85\,\text{dBV}$ ($2{,}469\,\text{V}_{\text{rms}}$) | $-16{,}9\,\text{dBV}$ ($0{,}143\,\text{V}_{\text{rms}}$) |
| **2da Armónica $V_2$ ($2\,\text{kHz}$)** | $-13{,}7\,\text{dBV}$ ($0{,}207\,\text{V}_{\text{rms}}$) | $-43{,}9\,\text{dBV}$ ($0{,}0064\,\text{V}_{\text{rms}}$) |
| **3ra Armónica $V_3$ ($3\,\text{kHz}$)** | $-22{,}9\,\text{dBV}$ ($0{,}072\,\text{V}_{\text{rms}}$) | $-44{,}9\,\text{dBV}$ ($0{,}0057\,\text{V}_{\text{rms}}$) |
| **Tensión Armónica Total ($V_{\text{Arm}} = \sqrt{V_2^2 + V_3^2}$)** | $0{,}2186\,\text{V}_{\text{rms}}$ | $0{,}00855\,\text{V}_{\text{rms}}$ |
| **Distorsión Armónica Total (THD %)** | $\mathbf{8{,}85\%}$ | $\mathbf{5{,}98\%}$ |
| **Foto Espectro DSO** | `foto19.jpg` | `foto20.jpg` |

*Acción de la realimentación:* La tensión de armónicos espurios disminuyó de $218{,}6\,\text{mV}$ a $8{,}55\,\text{mV}$ (una reducción de más de 25 veces).

---

## 📝 Conclusiones Finales y Respuestas a la Guía

1. **Error de 6 dB en Continua:** La FFT bilateral reparte la energía entre $\pm f$. El display unilateral multiplica por 2 ($+6\,\text{dB}$) para compensar el semieje negativo descartado. Como la continua $f=0$ no tiene contraparte negativa, si no se corrige individualmente aparece duplicada. En el DSO Rigol DS1052E la medición por cursor coincidió directamente con el voltímetro ($2{,}51\,\text{V}$ vs $2{,}50\,\text{V}$), demostrando que el firmware aplica la corrección adecuada para DC.
2. **Dominio del Tiempo vs Frecuencia:** En frecuencia se detectan armónicos y espurias $60-80\,\text{dB}$ por debajo de la fundamental (invisibles en tiempo) y se mide THD directamente. Como desventaja, se pierde información de fase instantánea y existe susceptibilidad al aliasing.
3. **Funciones de Ventana:**
   - *Rectangular:* Máxima resolución frecuencial, peor atenuación de lóbulos secundarios ($-13\,\text{dB}$).
   - *Hanning:* Compromiso óptimo para señales periódicas generales ($-32\,\text{dB}$).
   - *Blackman:* Excelente rechazo de lóbulo lateral ($-58\,\text{dB}$), ideal para armónicos débiles.
   - *Flattop:* Cúspide plana, anula error de festoneado ($<0{,}1\,\text{dB}$), mandatoria para medir tensiones eficaces y THD.
4. **Aliasing:** Al violar $f_s \ge 2 f_{\max}$, las frecuencias superiores se reflejan sobre la banda base ($f_{\text{alias}} = |k f_s \pm f_{in}|$), demostrando la necesidad de filtros analógicos antialiasing pasabajos antes del conversor A/D.
5. **Modos de Adquisición:** *Normal* para señales periódicas limpias, *Peak Detect* para capturar glitches rápidos y *Promedio* para cancelar ruido Gaussiano aleatorio mejorando el piso de ruido en FFT.
6. **Modulador a Diodo:** La no linealidad cuadrática del diodo semiconductor ($i_D \propto v^2$) produce el producto cruzado $v_1(t) \cdot v_2(t)$ que genera las bandas laterales de batido ($f_c \pm f_m$), y el circuito tanque LC paralelo resonante sintonizado filtra y selecciona la portadora y bandas laterales deseadas.
