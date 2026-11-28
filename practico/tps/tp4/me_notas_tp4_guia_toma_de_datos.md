# Resumen y Guía de Toma de Datos - TP4: Medidas Electrónicas I

**Tema:** Medición de señales de baja frecuencia. Factor de Potencia y uso de Voltímetros TRUE RMS.
**Objetivo principal:** Diferenciar potencias, experimentar con figuras de Lissajous (X-Y), y comparar lecturas de voltímetros (RMS vs Valor Medio) en formas de onda no sinusoidales.

---

## 👥 Asignación de Roles

| Apellido y Nombres | Coordinador (ECG) | Operador (EO) | Documentación (ED) |
| :--- | :---: | :---: | :---: |
| Pedro Ernst | [ ] | [ ] | [ ] |
| Valentino Rao | [ ] | [ ] | [ ] |

---

## 🛠 Modelos e Instrumentos Utilizados

* **Osciloscopio:** Rigol DS1052E
* **Voltímetro TRUE RMS:** UNI-T UT61E (TRUE RMS)
* **Voltímetro Vmedio:** UNI-T (respuesta al valor medio)
* **Generador de Funciones:** (utilizado en Exp. 3)
* **Transformador de aislación de línea:** UTN (para protección del osciloscopio)
* **Resistor serie R₁:** 10Ω (para medir corriente indirectamente)

---

## 🔌 Experimento 1: Medición de Factor de Potencia (Modo X-Y - Lissajous)
**Método:** Uso del osciloscopio en modo X-Y (Lissajous) y mediciones de tensión/corriente para determinar potencia activa (P), reactiva (Q), aparente (S) y factor de potencia (cos φ) de una carga inductiva (tubo fluorescente).

* **R₁ utilizado:** 10Ω

### 📊 Tabla 1 - Valores Medidos

|  | Sens. (V/div) | V (PaP) | V eficaz (Osciloscopio) | V eficaz (Multímetro TRUE RMS) | Incertidumbre multímetro |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Canal 1 (Tensión)** | 20 V | 64,80 V | V = 23,65 V | V = 23,45 V | --- |
| **Canal 2 (Corriente)** | 5 V | 11 V | V = 3,56 V | V = 3,56 V | --- |

### Cálculos del Modo X-Y (Lissajous)
* **Medición en la elipse:** B ≈ 5,5 ; A ≈ 5,2
* **sen φ = A/B:** 13/14
* **cos φ:** 3√3/14
* **tan φ:** 13√3/9

### 📊 Cálculo de Potencias

| Parámetro | Valor Calculado |
| :--- | :--- |
| **Potencia Activa (P = V·I·cos φ)** | 29,803 W |
| **Potencia Reactiva (Q = V·I·sen φ)** | 34,564 VAr |
| **Potencia Aparente (S = V·I)** | 893 VA → *Nota: 220 × I₂ × 3√3/14* |

---

## 🔄 Experimento 2: Corrección del Factor de Potencia

### Cálculo del Capacitor de Compensación
Fórmula: $C = \frac{P \cdot \tan\varphi}{V^2 \cdot \omega}$

* **V de línea:** 226 V
* **Capacitor calculado (ecuación III):** 4,64 μF
* **Capacitor utilizado (comercial):** 3,87 μF (aprox.)

### 📊 Nuevos Valores (Con capacitor conectado)

| Parámetro | Valor Medido |
| :--- | :--- |
| **Tensión (V)** | 226 V (línea) |
| **Corriente (I)** | 138 mA → 0,138 A |
| **Potencia Aparente (S = V·I)** | 31,18 W |
| **I (rms)** | 1,38 rms → *Nota: 226 × 0,138* |

---

## 🎛 Experimento 3: Comparación de Voltímetros (RMS vs Medio)
**Método:** Medir ondas cuadradas y triangulares con voltímetro RMS verdadero y voltímetro de valor medio (rectificado), para evaluar el error de lectura. Rango: 4V C.A.

**Circuito:** Generador de funciones → R = 50Ω → Osciloscopio + RMS + Vmedio
**Nota:** Vr2 = Vi (50Ω / (50+150Ω)) → Vr2 = Vc/2

### 📊 Tabla 2 - Valores de Error Obtenidos

| Generador (50 Hz, 5 Vpap) | RMS (Lectura) | Vmedio (Lectura) | e% |
| :--- | :---: | :---: | :---: |
| **Onda Cuadrada** ⊓⊔ | 2,308 V | 2,31 V | --- |
| **Onda Triangular** ∧∨ | 1,408 V | 1,478 V | --- |

---

## 💡 Experimento 4: Medición con Circuito Triac (Dimmer)
**Método:** Control de ángulo de conducción con Triac. Se mide la tensión de salida Vo variando el ángulo y se comparan las lecturas del voltímetro TRUE RMS vs Valor Medio.
* **Tensión de entrada Vi:** 241 V
* **Circuito con Triac TIC 226 + Diac (30V) + 0,22μF + 10K + 250K**
* **Puntas X10 en el osciloscopio**

### 📊 Tabla 3 - Tensión según Ángulo de Conducción

| Fase (α) | Vo(1) [TRUE RMS] | Vo(2) [Vmedio] | Vo/Vi (1) | Vo/Vi (2) | Incertidumbre Vo1 | Incertidumbre Vo2 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0°** | 0,0 V | 0,029 V | 0 | 0 | --- | --- |
| **30°** | 47 V | 47,9 V | 0,148 | 0,197 | --- | --- |
| **60°** | 107,3 V | 107,9 V | 0,445 | --- | --- | --- |
| **90°** | 149,3 V | 150,2 V | --- | --- | --- | --- |
| **120°** | 205,2 V | 204,3 V | --- | --- | --- | --- |
| **150°** | 212,6 V | 214 V | --- | --- | --- | --- |
| **180°** | --- | --- | --- | --- | --- | --- |

*Nota marginal: 150 → S, 60 → Y*

---

## ⚡ Experimento 5: Factor de potencia con Triac
**Método:** Con el mismo montaje del Exp. 4, ajustar ángulo de conducción hasta Vo ≈ 110 V. Conectar medidor digital y medir factor de potencia.

* **Factor de potencia medido:** (pendiente de anotar)

---

## 📝 Cuestionario / Conclusiones

1. Si varió el factor de potencia al aplicar carga mecánica al motor, ¿cuáles son las implicancias?
   *Respuesta:*

2. Deducir el origen de las ecuaciones I y II (sen φ = A/B y cos φ = √(1-(A/B)²)).
   *Respuesta:*

3. Deducir el origen de la ecuación III (C = P·tan φ / V²·ω).
   *Respuesta:*

4. Las cotas de corrección calculadas analíticamente para ondas triangulares/cuadradas vs la práctica.
   *Respuesta:*

5. La lámpara usada como carga final es resistiva, pero se puede haber medido un factor de potencia menor a 1. ¿Por qué ocurre esto en el circuito del Triac?
   *Respuesta:*

---

## 📸 Bitácora y Registro Fotográfico

* [x] Foto: Montaje circuito Triac con lámpara, osciloscopio Rigol DS1052E, dos multímetros UNI-T (216 V y 214.8 V) y transformador de aislación UTN.
