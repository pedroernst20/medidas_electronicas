# Resumen y Guía de Toma de Datos - TP5: Medidas Electrónicas I

**Tema:** Mediciones sobre inductores y capacitores - Medida de la impedancia.
**Objetivo principal:** Experimentar diversos métodos de medición de inductancia y capacidad usando un osciloscopio y un generador de funciones, determinando la incertidumbre.

---

## 👥 Asignación de Roles
*Completar con los integrantes del grupo.*

| Apellido y Nombres | Coordinador (ECG) | Operador (EO) | Documentación (ED) |
| :--- | :---: | :---: | :---: |
| Estudiante 1 | [ ] | [ ] | [ ] |
| Estudiante 2 | [ ] | [ ] | [ ] |
| Estudiante 3 | [ ] | [ ] | [ ] |
| Estudiante 4 | [ ] | [ ] | [ ] |

---

## ⚡ Experimento 1: Impedancia de un inductor con onda triangular
**Método:** Hacer circular una onda triangular (sucesión de rampas). La tensión en la bobina será una onda cuadrada (escalones). Se asume un modelo serie RL.

* **R (nominal):** ____________________
* **L (nominal):** ____________________

### 📊 Tabla de Mediciones (Exp. 1)

| Parámetro      | f1 = 50 Hz | f2 = 100 Hz | f3 = 200 Hz |
| :------------- | :--------: | :---------: | :---------: |
| **r**          |   100 kΩ   |   100 kΩ    |   100 kΩ    |
| **I (mA)**     |   200uA    |    204uA    |    204uA    |
| **epp = 2.eL** |   178mV    |    348mV    |    696mV    |
| **eR**         |    46mV    |    60mV     |    112mV    |
| **L**          |            |             |             |
| **R**          |            |             |             |

*Nota: Calcular L, con $L = \frac{epp}{4 \cdot I \cdot f}$.*

**L (medido) [mediana de L]:** ____________________

---

## 🪫 Experimento 2: Resistencia Serie Equivalente (RSE) de capacitores
**Método:** Se emplea un circuito integrador aplicando una onda cuadrada, y se evalúa la tensión para determinar la Resistencia Serie Equivalente en capacitores electrolíticos.

### 📊 Tabla de Mediciones (Exp. 2)

| Parámetro         |   Condensador 1   |   Condensador 2   |   Condensador 3   |
| :---------------- | :---------------: | :---------------: | :---------------: |
| **f**             |      10 KHz       |      10 KHz       |      10 KHz       |
| **C (Nominal)**   |       1 μF        |      2,2 μF       |      4,7 μF       |
| **r**             |       1 kΩ        |       1 kΩ        |       1 kΩ        |
| **epp (Canal 2)** |       9.6v        |       9.6v        |       9.6v        |
| **I = epp/r**     | (9.6v/1000)=9.6mA | (9.6v/1000)=9.6mA | (9.6v/1000)=9.6mA |
| **eR**            |       36mV        |      12.8mV       |      33.6mV       |
| **RSE = eR/I**    |  36/9.6=3.75ohm   | 12.8/9.6=1.33ohm  |  33.6/9.6=3.6ohm  |

---

## 📻 Experimento 3: Inductancia por el método de resonancia
**Método:** Formar un circuito resonante RLC serie (con un C conocido y una bobina con núcleo de aire). Buscar la frecuencia de resonancia $f_0$ donde la tensión en el capacitor es máxima.

* **C (nominal):** 27nF
* **L (calculado):** 3,7mHy

### 📊 Tabla de Mediciones (Exp. 3)

| Condición               |   f   | eC (C1) | etotal (C2) | Q = eC / etotal |
| :---------------------- | :---: | :-----: | :---------: | :-------------: |
| **f1** (0.707 * eC máx) | 1.06  |  13.8   |    2.04     |                 |
| **f0** (eC máximo)      | 15918 |  19.8v  |    800mv    |                 |
| **f2** (0.707 * eC máx) | 20418 |  13.8v  |    1.12v    |      13,8       |

### Cálculos Anexos
* **Ancho de banda (B):** f2 - f1 = 20416.94
* **Cálculo de Q:** f0 / B = 0.779

---

## 📝 Cuestionario / Conclusiones
*Espacio para tomar nota sobre los temas a discutir en las conclusiones:*
1. ¿Está bien tomar la mediana en el experimento 1 o sería mejor el valor medio?
   *Respuesta:*

2. Justificación del uso de la tensión (epp) por "condiciones iniciales no nulas" (Ecuación 1).
   *Respuesta:*

3. ¿Qué importancia tiene la RSE en fuentes conmutadas (Preguntar al profesor)?
   *Respuesta:*

4. Justificación del aspecto "ruidoso" de la forma de onda en el Exp. 1 a bornes de la bobina.
   *Respuesta:*

5. ¿Cuáles son los límites prácticos de estos métodos?
   *Respuesta:*

6. ¿Realmente se determinó la impedancia?
   *Respuesta:*

---

## 📸 Bitácora y Registro Fotográfico
*(Pegar aquí o anotar qué fotos se tomaron)*

* [x] Foto 1: Montaje Experimento 1
* [ ] Foto 2: Pantalla Osciloscopio - Exp 1 (50 Hz)
* [ ] Foto 3: Pantalla Osciloscopio - Exp 1 (100 Hz)
* [ ] Foto 4: Pantalla Osciloscopio - Exp 1 (200 Hz)
* [ ] Foto 5: Montaje Experimento 2
* [ ] Foto 6: Pantalla Osciloscopio - Exp 2 (1 μF)
* [ ] Foto 7: Pantalla Osciloscopio - Exp 2 (2,2 μF)
* [ ] Foto 8: Pantalla Osciloscopio - Exp 2 (4,7 μF)
* [ ] Foto 9: Montaje Experimento 3
* [ ] Foto 10: Pantalla Osciloscopio - Resonancia (f0)
* [ ] Foto 11: Pantalla Osciloscopio - Corte f1
* [ ] Foto 12: Pantalla Osciloscopio - Corte f2

> **Espacio para añadir imágenes directamente al documento final**
> (Reemplazar este texto con la imagen: `![descripción](ruta/a/la/imagen.jpg)`)

![[mediciones/me_tp5_medicion_01.png]]

![[mediciones/me_tp5_medicion_02.png|406]]

![[mediciones/me_tp5_medicion_03.png|452]]

![[mediciones/me_tp5_medicion_04.png|448]]

![[mediciones/me_tp5_medicion_05.png|451]]

![[mediciones/me_tp5_medicion_05.png]]

![[mediciones/me_tp5_medicion_06.png]]![[mediciones/me_tp5_medicion_07.png]]
![[mediciones/me_tp5_medicion_08.png]]