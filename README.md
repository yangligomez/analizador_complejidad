# 🧠 Analizador de Complejidad Asintótica

[![Pruebas](https://github.com/yangligomez/analizador_complejidad/actions/workflows/tests.yml/badge.svg)](https://github.com/yangligomez/analizador_complejidad/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![Dependencias](https://img.shields.io/badge/dependencias-solo%20librer%C3%ADa%20est%C3%A1ndar-brightgreen)

Aplicación de escritorio en Python que analiza código **JavaScript** y estima su complejidad temporal: **O(1), O(log n), O(n), O(n log n), O(n²), O(n³) y O(2ⁿ)**.

Proyecto del curso de Análisis y Diseño de Algoritmos (Universidad del Valle).

## ¿Cómo funciona?

1. **Extracción de características:** el código se convierte en un vector de 20 rasgos: bucles `for` y `while`, profundidad de anidamiento, llamadas recursivas, operaciones de arreglos (`slice`, `push`…), condicionales, funciones, entre otros.
2. **Clasificación:** un conjunto de reglas sobre esas características identifica patrones típicos de cada clase, como bucles anidados para O(n²), divide y vencerás con recursión y `slice` para O(n log n), o variables de rango con punto medio para la búsqueda binaria.
3. **Red neuronal desde cero:** el proyecto incluye una red neuronal implementada sin librerías externas (3 capas ocultas de 128, 64 y 32 neuronas, ReLU, sigmoide y backpropagation), entrenada con ejemplos sintéticos durante 500 épocas.

> **Estado actual:** la clasificación la deciden las reglas. La red neuronal todavía no converge (su pérdida se estanca), así que mejorar su entrenamiento para que participe en la decisión es el siguiente paso del proyecto.

## Resultados

Las pruebas automáticas verifican un algoritmo de referencia por cada clase:

| Algoritmo | Complejidad esperada | Resultado |
|---|---|---|
| Suma de dos números | O(1) | ✅ |
| Búsqueda binaria | O(log n) | ✅ |
| Búsqueda lineal | O(n) | ✅ |
| Merge sort | O(n log n) | ✅ |
| Bubble sort | O(n²) | ✅ |
| Triple bucle anidado | O(n³) | ✅ |
| Fibonacci recursivo | O(2ⁿ) | ✅ |

## Requisitos

- Python 3.7 o superior
- `tkinter` (viene incluido con Python en Windows y macOS; en Linux: `sudo apt install python3-tk`)
- No necesita librerías externas

## Instalación y uso

```bash
git clone https://github.com/yangligomez/analizador_complejidad.git
cd analizador_complejidad
```

**Abrir la interfaz gráfica:**

```bash
python "Modulos Analizadores de complejidad/main.py"
```

Pega tu código JavaScript, haz clic en **Analizar Complejidad** y verás la complejidad estimada, la confianza y el detalle del análisis.

**Entrenar la red neuronal (tarda unos 3 minutos):**

```bash
python "Modulos Analizadores de complejidad/train_500_epochs.py"
```

**Ejecutar las pruebas:**

```bash
python -m unittest discover -s tests -v
```

## Estructura

```
analizador_complejidad/
├── Modulos Analizadores de complejidad/
│   ├── main.py                 # Punto de entrada de la interfaz
│   ├── train_500_epochs.py     # Entrenamiento de la red neuronal
│   ├── Backend/backend.py      # Extracción de características, reglas y red neuronal
│   ├── interface/interfaz.py   # Interfaz gráfica en Tkinter
│   ├── Documentacion/          # Guía de uso
│   └── Presentacion/           # Material de presentación del proyecto
├── tests/                      # Pruebas automáticas
└── .github/workflows/          # Ejecución de las pruebas en cada cambio
```

## Próximos pasos

- Mejorar el entrenamiento de la red neuronal (normalizar características y ampliar el conjunto de datos) para que participe en la clasificación.
- Ampliar las pruebas con más variantes de cada algoritmo.
- Analizar también código en Python.

## Autor

**Yang Li Gómez Uribe**, Tecnología en Desarrollo de Software, Universidad del Valle.

## Licencia

[MIT](LICENSE)
