# Resumen y Guía de Toma de Datos - TP6: Medidas Electrónicas I

**Tema:** Diseño de Sistemas de Instrumentación. Medición y Mitigación de Interferencias (EMI).  
**Objetivos:**
- Diseñar sistemas de instrumentación a partir del relevamiento de sensores en aplicaciones industriales reales (máquina de tracción-compresión y banco de ensayo de motores).
- Determinar mediante experimentación el efecto de las perturbaciones e interferencias electromagnéticas (EMI) en circuitos electrónicos.
- Ensayar técnicas de mitigación: amplificación diferencial con alto CMRR (INA122), uso de cables mallados con derivación de masa a tierra y blindajes.

---

## 👥 Asignación de Roles del Grupo

| Integrante    | Coordinador (ECG) | Operador 1 (EO1) | Operador 2 (EO2) | Documentación (ED) |
| :------------ | :---------------: | :--------------: | :--------------: | :----------------: |
| Pedro Ernst   |        [ ]        |       [ ]        |       [ ]        |        [ ]         |
| Valentino Rao |        [ ]        |       [ ]        |       [ ]        |        [ ]         |


---

## 🧰 Materiales e Instrumental General del Práctico

* **Osciloscopio Digital de Almacenamiento (DSO):** Rigol DS1052E o similar con puerto USB para capturas.
* **Multímetro Digital:** UNI-T UT61E (TRUE RMS) o similar.
* **Fuente de Alimentación Regulada:** +9 V CC / +12 V CC.
* **Banco de Ensayo de la Cátedra:** Celda de carga resistiva con conector DB15 y placa de acondicionamiento con INA122.
* **Generador de Perturbaciones:** Mini-torno / Taladro tipo Dremel (motor universal con escobillas generador de EMI).
* **Accesorios:** Juego de pesas patrón, cable auxiliar para celda sin placa, puntas 1X/10X, cables banana-cocodrilo, destornillador plano de 2-3 mm.

---

## 🏗 Actividad 1: Sistema de Instrumentación para Máquina de Tracción-Compresión

### 🎯 Objetivo y Magnitudes a Relevar
Relevar en el Laboratorio de Ensayos Mecánicos la máquina de tracción-compresión, identificando los transductores de fuerza y deformación/desplazamiento, definiendo la cadena de acondicionamiento y digitalización para lograr una resolución requerida de **0,1 mm** y **15 kg**.

### 🛠 Dispositivos e Instrumental Requerido
* Máquina de ensayo de tracción-compresión (Laboratorio de Mecánica).
* Sensor de deformación/desplazamiento (LVDT o encoder óptico/regla digital).
* Celda de carga de tracción/compresión (capacidad nominal industrial en toneladas o kN).
* Cámara de fotos o smartphone para registro de placas y sensores.
* Cuaderno de campo y catálogo/hojas de datos del fabricante.

### 🔌 Esquema Circuital / Diagrama de Conexión (Circuito a replicar por AGY)

```mermaid
graph LR
    subgraph "Cadena de Instrumentación - Tracción/Compresión"
        SensorF["Celda de Carga (Fuerza)"] --> AcondF["Acondicionador Diferencial (INA)"]
        SensorD["Transductor Desplazamiento (LVDT)"] --> AcondD["Demodulador / Acondicionador"]
        AcondF --> FiltroF["Filtro Pasa-Bajos Anti-Aliasing"]
        AcondD --> FiltroD["Filtro Pasa-Bajos Anti-Aliasing"]
        FiltroF --> ADC["ADC / Microcontrolador (MCU)"]
        FiltroD --> ADC
        ADC --> PC["PC (Adquisición USB / UART / Ethernet)"]
    end
```

> [!IMPORTANT] Circuito a replicar por AGY en LaTeX (CircuiTikZ / TikZ):
> **Tipo de diagrama:** Diagrama en bloques funcional de dos canales (Canal 1: Fuerza con Celda + INA + Filtro Sallen-Key Butterworth 2do orden; Canal 2: Desplazamiento con LVDT + acondicionador AD698 o equivalente).
> - **Parámetros del ADC:** Resolución mínima requerida en bits calculada para 15 kg en el fondo de escala y 0,1 mm de carrera.
> - **Tensión de referencia:** $V_{ref} = 3,3\,\text{V}$ o $5,0\,\text{V}$.
> - **Frecuencia de muestreo:** $f_s \approx 100\,\text{Hz} - 1\,\text{kHz}$ (proceso cuasi-estático).

### 📊 Tabla de Toma de Datos y Especificaciones (Actividad 1)

| Parámetro Relevado | Sensor de Fuerza (Carga) | Sensor de Desplazamiento |
| :--- | :--- | :--- |
| **Marca y Modelo del Sensor** | Transmisor Industrial Piezo-resistivo | **Gefran PY-2-C-100** |
| **Principio de Funcionamiento** | Presión hidráulica en pistón ($F = p \cdot A_{\text{cil}}$) | Potenciométrico lineal de cursor de precisión |
| **Rango / Fondo de Escala (FS)** | $0 \dots 250\,\text{bar}$ ($\approx 20.000\,\text{kg} = 20\,\text{tn}$) | $100\,\text{mm}$ ($5\,\text{k}\Omega$) |
| **Sensibilidad Nominal** | $40\,\text{mV/bar}$ ($0-10\,\text{V}$ analógico) | $50\,\text{mV/mm}$ (con $V_{\text{exc}} = 5\,\text{V}$) |
| **Tensión de Excitación** | $12 - 32\,\text{V}_{\text{CC}}$ industrial | $5{,}00\,\text{V}_{\text{CC}}$ estabilizada |
| **Tensión de Salida a Fondo de Escala** | $10{,}0\,\text{V}$ (adaptada a $0-3{,}3\,\text{V}$ con divisor/buffer) | $5{,}0\,\text{V}$ (escalada a rango ADC) |
| **Ganancia Necesaria ($G$)** | Divisor $1/3$ + Buffer | Buffer seguidor unitario |
| **Resolución Deseada** | 15 kg | 0,1 mm |
| **Resolución Mínima del ADC** | $N \ge \log_2(20.000/15) = 10{,}38 \implies \mathbf{11\,\text{bits}}$ | $N \ge \log_2(100/0{,}1) = 9{,}97 \implies \mathbf{10\,\text{bits}}$ |
| **Resolución Implementada (12 bits)** | $\Delta F_{\text{cuant}} = 20.000\,\text{kg}/4096 = \mathbf{4{,}88\,\text{kg}} \ll 15\,\text{kg}$ | $\Delta x_{\text{cuant}} = 100\,\text{mm}/4096 = \mathbf{0{,}0244\,\text{mm}} \ll 0{,}1\,\text{mm}$ |
| **Filtro Anti-Aliasing Propuesto** | Sallen-Key 2° orden ($f_c \approx 20\,\text{Hz}$) | Sallen-Key 2° orden ($f_c \approx 20\,\text{Hz}$) |

### 🔬 Desarrollo del Ensayo Destructivo de Tracción y Datos Obtenidos
- **Probeta ensayada:** Barra cilíndrica de acero al carbono de sección circular calibrada.
- **Sistema de anclaje:** Mordazas de accionamiento por cuña auto-apretantes con insertos semicilíndricos estriados templados, asegurando apriete radial autocentrante sin deslizamiento ni concentración de esfuerzos.
- **Duración del ensayo:** Aprox. **17 minutos** ($\approx 1020\,\text{s}$). Confirma un régimen estrictamente cuasi-estático ($\dot{\varepsilon} \sim 10^{-4}-10^{-3}\,\text{s}^{-1}$), validando la frecuencia de corte a $20\,\text{Hz}$ del filtro anti-aliasing frente a armónicos de 50 Hz y transitorios de la bomba hidráulica.
- **Curva obtenida (*XYmax 2024* / Ibertest):**
  - Fuerza máxima: $F_{\max} \approx 4240{,}1\,\text{kg}$ ($\approx 41{,}58\,\text{kN}$).
  - Alargamiento a la rotura: $S_{\text{rot}} \approx 13{,}05\,\text{mm}$ ($\Delta L_{\text{plástico}} \approx 11{,}90\,\text{mm}$).
  - Fases mecánicas: Tramo elástico lineal (Hooke), fluencia plástica, endurecimiento por deformación hasta $F_{\max}$, y estricción localizada (*necking*) con reducción de sección transversal portante.
- **Dinámica temporal y ancho de banda cuasi-estático:** La reducida tasa de deformación a lo largo de los 17 minutos confirma que el contenido espectral útil de las magnitudes mecánicas está confinado estrictamente por debajo de $1\,\text{Hz}$ ($f_{\text{sig}} \ll 1\,\text{Hz}$), validando plenamente el diseño del filtro pasa-bajos activo Sallen-Key a $20\,\text{Hz}$ para suprimir ruido de red ($50\,\text{Hz}$) e interferencias de conmutación de la central hidráulica sin distorsionar la medición.

### 📸 Registro Fotográfico Relevado (Actividad 1)
- [x] Transductor lineal Gefran PY-2-C-100 y montaje: `act1_gefran_montaje.jpg` / `act1_gefran_placa.jpg`
- [x] Transmisor de presión hidráulico 250 bar: `act1_sensor_presion_placa.jpg` / `act1_sensor_presion_montaje.jpg`
- [x] Central hidráulica y electroválvulas Parker: `act1_bomba_hidraulica.jpg` / `act1_valvulas_parker.jpg`
- [x] Probeta cilíndrica previa al ensayo: `act1_probeta_previa.jpg`
- [x] Mordaza de cuña con inserto estriado semicilíndrico: `act1_mordaza_sujecion.jpg`
- [x] Registro gráfico en software *XYmax 2024* (Ibertest): `act1_curva_traccion_crop.jpg`
- [x] Enfoque exclusivo en instrumentación electrónica de ME1: se omitieron fotos y análisis macrográfico de rotura mecánica (Mohr/Tresca) por corresponder a Ciencia de los Materiales.

### 📝 Notas y Cuestionario de Diseño (Actividad 1)
* *¿Qué sistema embebido se seleccionó (STM32, ESP32, Arduino, Raspberry Pi, etc.) y por qué?*  
  **Respuesta:** STM32 con ADC integrado de 12 bits o convertidor Sigma-Delta dedicado de 24 bits (ADS1232 / HX711) por su ENOB y estabilidad de referencia tensional.
* *¿Qué tipo de filtro analógico se requiere antes del ADC para evitar aliasing y ruido mecánico?*  
  **Respuesta:** Filtro activo pasa-bajos Sallen-Key de 2° orden con frecuencia de corte $f_c \approx 20\,\text{Hz}$ y atenuación de $-40\,\text{dB/década}$, óptimo para el régimen cuasi-estático de 17 min verificado en el ensayo. 

---

## 🚗 Actividad 2: Sistema de Instrumentación para Banco de Ensayo de Motores

### 🎯 Objetivo y Magnitudes a Relevar
Relevar en el Laboratorio de Motores de Combustión Interna el banco de pruebas dinamométrico, deduciendo el método de medición de torque ($\tau = F \cdot b$) y velocidad de rotación (RPM), especificando transductores, acondicionadores y digitalización.

### 🛠 Dispositivos e Instrumental Requerido
* Banco de prueba de motores (freno hidráulico o de corrientes parásitas de Foucault).
* Celda de carga de torque (montada sobre brazo de reacción).
* Sensor de velocidad angular (captor inductivo, magnético Hall o encoder óptico sobre el volante).
* Hojas de datos de sensores y regla/cinta métrica para medir longitud del brazo de palanca ($b$).

### 🔌 Esquema Circuital / Diagrama de Conexión (Circuito a replicar por AGY)

```mermaid
graph LR
    subgraph "Canal de Torque (Fuerza de Reacción)"
        CeldaT["Celda de Carga (Brazo b)"] --> INA_T["Amp. Instrumentación"]
        INA_T --> FiltroT["Filtro Pasa-Bajos"]
        FiltroT --> ADC_CH1["ADC Canal 1"]
    end
    subgraph "Canal de Velocidad (RPM)"
        SensorRPM["Sensor Inductivo / Hall"] --> Schmitt["Comparador con Histéresis (Trigger)"]
        Schmitt --> Timer["Entrada Timer / Capture MCU"]
    end
    ADC_CH1 --> MCU["Sistema Embebido"]
    Timer --> MCU
    MCU --> Telemetria["Interfaz PC / LabVIEW / Monitor"]
```

> [!IMPORTANT] Circuito a replicar por AGY en LaTeX (CircuiTikZ / TikZ):
> **Tipo de diagrama:** Diagrama esquemático en bloques del banco de motores.
> - **Transductor de torque:** Puente de Wheatstone sobre brazo de longitud $b$.
> - **Acondicionamiento analógico:** Amplificador de instrumentación + filtro anti-vibración del motor.
> - **Transductor de RPM:** Rueda fónica con captor magnético y acondicionamiento por disparador Schmitt trigger (LM393 o similar) para generar pulsos cuadrados TTL/CMOS hacia el microcontrolador.

### 📊 Tabla de Toma de Datos y Especificaciones (Actividad 2)

| Parámetro Relevado | Canal de Torque | Canal de RPM / Velocidad |
| :--- | :--- | :--- |
| **Tipo de Sensor Utilizado** | Celda de carga PRECISION (viga en S, $350\,\Omega$, $3\,\text{mV/V}$) | Captor magnético de reluctancia variable frente a rueda fónica ($Z=60$) |
| **Brazo de Palanca ($b$)** | $b = 0{,}25\,\text{m}$ | --- |
| **Rango de Medición Máximo** | $FS_\tau = 100\,\text{N}\cdot\text{m}$ ($F_{\max} = 400\,\text{N} \approx 40{,}8\,\text{kg}$) | $9000\,\text{RPM}$ ($f_{\text{pulsos},\max} = 9\,\text{kHz}$) |
| **Tensión de Salida del Sensor** | $V_{\text{sig},\max} = 5\,\text{V} \cdot 3\,\text{mV/V} = 15\,\text{mV}$ | Variable según RPM (desde cientos de mV hasta decenas de V) |
| **Ganancia y Acondicionamiento** | INA122 con $G = 200$ ($R_G = 1{,}02\,\text{k}\Omega$) $\implies V_{\text{out},\max} = 3{,}0\,\text{V}$ | Disparador de Schmitt LM393 con histéresis ($0-3{,}3\,\text{V}$ TTL/CMOS) |
| **Filtro Anti-Vibración / Frecuencia** | Pasa-bajos activo $f_c = 10\,\text{Hz}$ (mitiga vibración de combustión) | Filtro pasivo RC limitador con diodos de clampeo |
| **Tasa de Muestreo / Adquisición** | $f_s = 200\,\text{Hz}$ ($T_s = 5\,\text{ms}$, sobremuestreo $10\times$ + media móvil) | Timer Input Capture a $f_{\text{timer}} = 1\,\text{MHz}$ ($1\,\mu\text{s}$ por tick) |
| **Resolución del ADC / Temporizador** | $\Delta\tau_{\text{req}} = 0{,}05\,\text{N}\cdot\text{m} \implies \ge \mathbf{11\,\text{bits}}$. ADC 12 bits STM32 con $V_{\text{ref}} = 3{,}3\,\text{V} \implies \mathbf{0{,}0244\,\text{N}\cdot\text{m}}$ | $\Delta\text{RPM} \approx 0{,}8\,\text{RPM}$ a $9000\,\text{RPM}$ ($< 0{,}01\,\text{RPM}$ en ralentí) |
| **Potencia Calculada ($P = \tau \cdot \omega$)** | Expresión: $P [\text{HP}] = \frac{\tau [\text{N}\cdot\text{m}] \cdot \text{RPM}}{7127}$ | --- |

### 📸 Registro Fotográfico (Actividad 2)

- [ ] Foto del banco dinamométrico y motor de ensayo: `![[attachments/tp6_act2_banco_motor.png]]`
- [ ] Foto de la celda de carga de torque y brazo de palanca: `![[attachments/tp6_act2_celda_torque.png]]`
- [ ] Foto del sensor de RPM (rueda fónica / captor): `![[attachments/tp6_act2_sensor_rpm.png]]`
- [ ] Foto de la consola de control original del banco: `![[attachments/tp6_act2_consola_banco.png]]`

### 📝 Notas y Cuestionario de Diseño (Actividad 2)
* *¿Cómo afecta la vibración mecánica del motor a la celda de carga y qué solución de filtrado se adopta?*  
  **Respuesta:** 

---

## ⚡ Actividad 3: Perturbaciones en la Red Eléctrica (Acoplamiento de 50 Hz)

### 🎯 Objetivo y Magnitudes a Medir
Comprobar el efecto de antena y acoplamiento inductivo/capacitivo de las líneas de distribución eléctrica domiciliaria (220 VAC @ 50 Hz) sobre conductores abiertos no blindados utilizando el osciloscopio en alta sensibilidad.

### 🛠 Dispositivos e Instrumental Requerido
* Osciloscopio Digital (DSO) Rigol DS1052E.
* Punta de prueba BNC-cables abiertos (par de cables de $\approx 10\,\text{cm}$ en circuito abierto).
* Terminal de tierra de protección del instrumento conectada a toma de corriente.

### 🔌 Esquema Circuital / Diagrama de Conexión (Circuito a replicar por AGY)

```
        Red 220 VAC @ 50 Hz (Línea viva en la pared / banco)
                | | | | | | | |  (Acoplamiento de campo eléctrico / C_parásita)
                v v v v v v v v
    Cable abierto (~10 cm) ───[ + ]─────── Centro BNC (CH1 DSO)
                                         Ri = 1 MΩ || Ci = 15 pF
    Cable abierto (GND)    ───[ GND ]───── Malla BNC (Tierra DSO)
                                         (Acoplamiento a Tierra de protección PE)
```

> [!IMPORTANT] Circuito a replicar por AGY en LaTeX (CircuiTikZ):
> **Componentes a dibujar:**
> - Fuente de perturbación de CA $V_{linea} = 220\,\text{V}$, $50\,\text{Hz}$.
> - Capacidad de acoplamiento parásita $C_p$ conectada al nodo de entrada del cable no blindado.
> - Impedancia de entrada del osciloscopio: $R_{in} = 1\,\text{M}\Omega$ en paralelo con $C_{in} = 15\,\text{pF}$ referida a masa.
> - Terminal de cable abierto como antena receptora.

### 📊 Tabla de Mediciones (Actividad 3)

| Parámetro Medido                       | Escala / Base de Tiempo | Valor Obtenido |               Unidades                |
| :------------------------------------- | :---------------------: | :------------: | :-----------------------------------: |
| **Sensibilidad Vertical (CH1)**        |       ___ mV/div        |      ---       |                 V/div                 |
| **Base de Tiempos (SEC/DIV)**          |       ___ ms/div        |      ---       |                 s/div                 |
| **Tensión Pico a Pico ($V_{pp}$)**     |     Auto / Cursors      |                |                mV o V                 |
| **Tensión Eficaz ($V_{rms}$)**         |      Medición DSO       |   __________   |                mV o V                 |
| **Período ($T$)**                      |      Medición DSO       |   __________   |                  ms                   |
| **Frecuencia ($f = 1/T$)**             |   Frecuencímetro DSO    |   __________   | Hz (esperado $\approx 50\,\text{Hz}$) |
| **Efecto al acercar la mano al cable** |   Tacto / proximidad    |   __________   |     $V_{pp}$ aumenta / disminuye      |

### 📸 Registro Fotográfico y Capturas DSO (Actividad 3)

- [ ] Captura del osciloscopio con la forma de onda de 50 Hz acoplada: `![[attachments/tp6_act3_dso_ruido_50hz.png]]`
- [ ] Foto del montaje de cables abiertos conectados a la entrada del osciloscopio: `![[attachments/tp6_act3_montaje_cables_abiertos.png]]`

### 📝 Conclusiones Parciales (Actividad 3)
* *¿Por qué al acercar el cuerpo humano a los cables la amplitud de la señal de 50 Hz varía drásticamente?*  
  **Respuesta:** 

---

## ⚖️ Actividad 4: Medición en Celda de Carga sin Acondicionamiento

### 🎯 Objetivo y Magnitudes a Medir
Medir la tensión de salida diferencial directamente en los bornes de la celda de carga de galgas extensométricas mediante el conector auxiliar (sin etapa de amplificación), evaluando la pequeñez de la señal en milivoltios frente al nivel de ruido ambiente.

### 🛠 Dispositivos e Instrumental Requerido
* Celda de carga resistiva del banco de laboratorio (puente de Wheatstone).
* Conector auxiliar de 4 terminales (Excitación $+E, -E$ y Señal $+S, -S$).
* Fuente de alimentación CC regulada para excitación del puente ($V_{exc} = 5\,\text{V}$ o $10\,\text{V}$).
* Osciloscopio DSO (puntas en CH1 y CH2 para resta matemática CH1 - CH2 o voltímetro digital de alta resolución).
* Pesas patrón calibradas.

### 🔌 Esquema Circuital / Diagrama de Conexión (Circuito a replicar por AGY)

```
              +V_exc (+5V / +10V)
                     o
                    / \
             R1    /   \   R2 (Strain Gauges)
                  /     \
    (-S) V_out- o--------o V_out+ (+S) ────> A entrada diferencial de medición
                  \     /
             R4    \   /   R3 (Strain Gauges)
                    \ /
                     o
                    GND (0V excitación)
```

> [!IMPORTANT] Circuito a replicar por AGY en LaTeX (CircuiTikZ):
> **Topología:** Puente de Wheatstone clásico de 4 galgas extensométricas.
> - Nodos de excitación superior ($+V_{exc}$) e inferior ($-V_{exc} / \text{GND}$).
> - Nodos de señal intermedia $+S$ y $-S$ saliendo directamente hacia los terminales de prueba auxiliares sin pasar por la placa amplificadora.
> - Especificar resistencia nominal del puente ($R \approx 350\,\Omega$ o $1\,\text{k}\Omega$).

### 📊 Tabla de Toma de Datos (Actividad 4)

| Condición de Carga | Carga Aplicada [kg] | $V_{out}$ Teórica calculada [mV] | $V_{out}$ Medida [mV] | Nivel de Ruido Observado | ¿Se distingue la señal? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Sin Carga (Offset inicial)** | 0 g | 0,00 mV | 6,2 mV | $\approx 5-10\,\text{mV}_{pp}$ (50 Hz) | [x] Sí (offset estático) |
| **Pesa Patrón $P_1$** (Batería 12V) | 1,5 kg | 3,00 mV | Inapreciable | Ruido domina la señal | [ ] Sí  [x] No |
| **Pesa Patrón $P_2$** (Pesa patrón) | 2,5 kg | 5,00 mV | 6 a 13 mV inestable | $\text{SNR} < 1$, deriva severa | [ ] Sí  [x] No |

*Nota de cálculo:* $\Delta V = V_{exc} \cdot S \cdot \frac{m}{FS}$, con $V_{exc} = 5\,\text{V}$, $S = 2\,\text{mV/V}$ y $FS = 5\,\text{kg}$.

### 📸 Registro Fotográfico y Capturas DSO (Actividad 4)

- [x] Foto del montaje de la celda de carga con el conector auxiliar: `act4_celda_conector_auxiliar.jpg`

### 📝 Conclusiones Parciales (Actividad 4)
* *¿Por qué es inviable conectar la celda de carga directamente al convertidor analógico-digital sin una etapa previa?*  
  **Respuesta:** Porque para fondos de escala de 5 kg la excursión diferencial útil es de apenas 3 a 10 mV. Con un ADC estándar de 12 bits ($V_{ref} = 3,3\,\text{V}$, $LSB \approx 0,8\,\text{mV}$), el rango útil ocuparía menos de 10 cuentas de cuantización, quedando la señal completamente sumergida en el ruido electromagnético de modo común y de red de 50 Hz acoplado en las líneas auxiliares sin blindaje ($\text{SNR} < 1$). Se requiere obligatoriamente una etapa previa de amplificación de instrumentación diferencial (INA122 / AD620) con alto rechazo de modo común ($\text{CMRR} > 100\,\text{dB}$) y filtrado pasa-bajos.

---

## 🛡 Actividad 5: Acondicionamiento con INA122, Cables Mallados y Mitigación de EMI

### 🎯 Objetivo y Magnitudes a Medir
Analizar el comportamiento del amplificador de instrumentación INA122 acoplado a la celda de carga mediante conector DB15. Evaluar la inmunidad electromagnética comparando el efecto de derivar el blindaje (malla) a masa vs dejar la malla flotante, tanto en reposo como bajo la presencia de radiación electromagnética severa generada por un motor universal (Dremel).

### 🛠 Dispositivos e Instrumental Requerido
* Banco de ensayos de la cátedra con placa INA122 y conector DB15.
* Fuente de alimentación de +9 V CC para el módulo amplificador.
* Multímetro digital (medición de tensión media continua de salida).
* Osciloscopio DSO con acoplamiento CA, cursores activados y **persistencia infinita**.
* Mini-torno Dremel funcionando en cercanías del banco (generador de chispas y transitorios EMI).
* Cargas patrón.

### 🔌 Esquema Circuital / Diagrama de Conexión (Circuito a replicar por AGY)

```
        Celda de Carga (DB15)               Amplificador de Instrumentación INA122
       ┌─────────────────────┐             ┌────────────────────────────────────┐
       │ (+E) Excitación ────┼─────────────┼─ Pin 7 (+Vs = +9V)                 │
       │ (-E) GND Puente ────┼─────────────┼─ Pin 4 (-Vs = GND)                 │
       │ (+S) Señal +   ─────┼─────────────┼─ Pin 3 (Vin+)                      │
       │ (-S) Señal -   ─────┼─────────────┼─ Pin 2 (Vin-)         Pin 6 (Vout) ├───> Voltímetro / CH1 DSO
       │                     │             │                     Pin 5 (Ref)    ├───> GND Placa
       │ [ MALLA BLINDAJE ] ─┼───[SW]──────┼─ Pin GND / Carcasa DB15            │
       └─────────────────────┘   (Switch)  │   Pin 1 ──[ Rg ]── Pin 8           │
                                           └────────────────────────────────────┘
                                                            ^
                                                            | (Campos EMI radiados)
                                                    [ MOTOR DREMEL ]
```

> [!IMPORTANT] Circuito a replicar por AGY en LaTeX (CircuiTikZ):
> **Componentes y conexionado del INA122:**
> - **Pines:** Pin 1 y Pin 8 con resistencia de ganancia $R_G$; Pin 2 ($V_{in-}$); Pin 3 ($V_{in+}$); Pin 4 ($-V_s = \text{GND}$); Pin 5 ($\text{Ref} = \text{GND}$); Pin 6 ($V_{out}$ hacia DSO y multímetro); Pin 7 ($+V_s = +9\,\text{V}$).
> - **Línea de blindaje del cable:** Mostrar el mallado envolviendo los 4 conductores de la celda de carga con un puente/switch hacia GND (etiquetar: *Malla conectada a GND vs Malla flotante*).
> - **Símbolo de perturbación:** Dremel / motor con chispas de conmutación acoplado inductiva y capacitivamente al circuito.

### 📊 Tabla Comparativa de Mediciones de Ruido e Inmunidad (Tabla 2 Cátedra)

*Configuración DSO:* Acoplamiento CA ($20-50\,\text{mV/div}$), persistencia infinita activada durante $5\,\text{segundos}$.

| N° | Ubicación de la Placa | Malla del Cable | Motor Dremel | $V_{\text{out}}$ (DC) | $V_{\text{pk},\max}$ | Ruido $\Delta V_{pp}$ | Observaciones del Trazo (Persistencia Infinita) |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **1** | En gabinete metálico | Unida a GND | APAGADO | $6{,}2\,\text{mV}$ / $3{,}352\,\text{V}$ | $21{,}6\,\text{mV}$ | $22{,}4\,\text{mV}$ | Ruido térmico basal; trazo fino y estable ($V_{pp}=27{,}2\,\text{mV}$, Captura `4_a.png`). |
| **2** | En gabinete metálico | Unida a GND | ENCENDIDO | $17\,\text{mV}$ / $3{,}40\,\text{V}$ | $110\,\text{mV}$ | $\approx 120-338\,\text{mV}$ | Espigas rápidas; chasis y malla drenan parásitos a tierra (`4_b.png`). |
| **3** | En gabinete metálico | Desacoplada (flotante) | APAGADO | $6{,}3\,\text{mV}$ / $3{,}35\,\text{V}$ | $8{,}0\,\text{mV}$ | $18-30\,\text{mV}$ | Ensanchamiento del trazo basal por acople de red de 50 Hz. |
| **4** | En gabinete metálico | Desacoplada (flotante) | ENCENDIDO | $19\,\text{mV}$ / $3{,}50\,\text{V}$ | $> 140\,\text{mV}$ | $> 280\,\text{mV}$ | Blindaje flotante capta y re-irradia ruido de modo común (`4_d.png`). |
| **5** | **Fuera de gabinete** | Unida a GND | ENCENDIDO | $3{,}38\,\text{V}$ | $148\,\text{mV}$ | $\mathbf{338\,\text{mV}}$ | **Espigas RF directas** captadas por pistas y pines del INA122 (`4_c.png`). |
| **6** | **Fuera de gabinete** | Desacoplada (flotante) | APAGADO | $6{,}5\,\text{mV}$ / $3{,}35\,\text{V}$ | $15\,\text{mV}$ | $45\,\text{mV}$ | Zumbido de 50 Hz irradiado sobre nodo de alta impedancia $R_G$. |
| **7** | **Fuera de gabinete** | Desacoplada (flotante) | ENCENDIDO | Inestable / Deriva | $> 3{,}5\,\text{V}$ | $\mathbf{> 7\,\text{V}_{pp}}$ | **Colapso crítico**: sin jaula de Faraday y con antena parásita; saturación. |

### 📸 Registro Fotográfico y Capturas DSO (Actividad 5)

- [x] Placa interna INA122PA con jumper de masa: `act5_placa_ina122_interna.jpg`
- [x] Chasis metálico blindado con DB15: `act5_chasis_ina122_db15.jpg`
- [x] Montaje experimental banco celda, carga P1 y osciloscopio: `act5_banco_celda_pesa_dso.jpg`
- [x] Lectura de multímetro digital en continua ($3{,}352\,\text{V}$): `act5_multimetro_3v352.jpg`
- [x] Capturas DSO con persistencia infinita: `4_a.png` (Gabinete + Malla GND, Dremel OFF), `4_b.png` (Gabinete + Malla GND, Dremel ON), `4_c.png` (Fuera de gabinete + Malla GND, Dremel ON), `4_d.png` (Gabinete + Malla flotante, Dremel ON), `4_5.png` (Con P1, Dremel OFF), `4_6.png` (Con P1, Dremel ON).

---

## 📝 Conclusiones Finales y Cuestionario General de la Cátedra (TP6)

1. **¿Qué tan común es la presencia de interferencias provenientes de la red eléctrica (220 VAC @ 50 Hz)?**  
   *Respuesta:* Es la interferencia más ubicua en cualquier entorno de laboratorio o industrial. Todo cable conductor energizado actúa como generador de campo eléctrico alterno radial y campo magnético concéntrico. En circuitos con alta impedancia de entrada ($Z_{\text{in}} > 10^9\,\Omega$, como el INA122 o entradas de osciloscopio), diminutas capacidades parásitas de acoplamiento mutuo ($C_p \sim 1-3\,\text{pF}$) son suficientes para inyectar corrientes que desarrollan caídas de tensión parásitas de cientos de milivoltios.

2. **¿Qué otros tipos de interferencia pudo identificar en sus mediciones (armónicos, conmutación de escobillas del Dremel, ruido térmico)?**  
   *Respuesta:* Se identificaron tres categorías: (a) *Interferencia de línea de baja frecuencia (50 Hz y armónicos impares a 150 Hz y 250 Hz)* generada por cargas no lineales y fuentes conmutadas; (b) *Interferencias de conmutación radiada de banda ultra-ancha (Dremel)* por trenes de micro-arcos voltaicos en las escobillas del colector ($L \frac{di}{dt}$); y (c) *Ruido estocástico basal* compuesto por ruido térmico Johnson-Nyquist del puente de $350\,\Omega$ y ruido $1/f$ del amplificador.

3. **Sobre el diseño implementado: ¿Qué mejoras propone para mitigar interferencias a nivel componentes, diseño de PCB (planos de masa, pistas diferenciales simétricas, ferritas) y armado de cables (par trenzado apantallado)?**  
   *Respuesta:*  
   - *A nivel componentes:* Incorporación de choques de modo común (CMC) y perlas de ferrita en las líneas $+S$ y $-S$; capacitores cerámicos X7R ($100\,\text{nF}$) de desacople pegados a los pines de alimentación; filtro pasivo RC diferencial y de modo común con capacitores de precisión C0G/NP0.  
   - *A nivel PCB:* Plano de masa continuo e ininterrumpido en la capa inferior; ruteo en par diferencial estrictamente simétrico de longitud y geometría idéntica; estrella de masa separando masa analógica (AGND) de masas ruidosas.  
   - *A nivel cables y chasis:* Cable de par trenzado apantallado (STP) con malla $\ge 90\%$; puesta a tierra de la malla en un único extremo (lado receptor) para evitar lazos de masa (*ground loops*); blindaje integral en gabinete metálico de aluminio con continuidad perimetral al conector DB15.

4. **Nota de aplicación relevante sobre mitigación de ruido en celdas de carga (ej. Tacuna Systems / Texas Instruments):**  
   *Respuesta:* Tacuna Systems y TI (SLOA035 / SBAA160) destacan la necesidad obligatoria de la conexión a **6 hilos** (*6-wire sense*) en celdas de carga distantes: dos hilos de censado miden la tensión exacta sobre el puente para compensar en lazo cerrado caídas óhmicas y derivas térmicas del cable. Asimismo prescriben cables de doble apantallamiento en ambientes con variadores de frecuencia (VFD) y motores, garantizando ruidos inferiores a $1\,\mu\text{V}$.

5. **¿Qué factor del sistema embebido tiene mayor peso en la elección del sistema de adquisición (resolución del ADC, ENOB, tasa de muestreo, interfaces de comunicación, costo)?**  
   *Respuesta:* El factor crítico es el **número efectivo de bits (ENOB)** y la **estabilidad térmica de la tensión de referencia ($V_{\text{ref}}$)**, por encima de la velocidad de muestreo bruta. Al ser magnitudes cuasi-estáticas ($f_{\text{sig}} \ll 1\,\text{Hz}$), tasas de $100-500\,\text{Hz}$ son plenamente suficientes; en cambio, la linealidad integral (INL) y arquitecturas Sigma-Delta ($\Sigma\Delta$) de 24 bits (ADS1232 o HX711) resultan determinantes para lograr resoluciones de clase industrial sin degradación por ruido de cuantización.
