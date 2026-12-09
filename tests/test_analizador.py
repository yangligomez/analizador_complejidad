"""
Pruebas automáticas del Analizador de Complejidad.

Verifican que el analizador clasifique correctamente siete algoritmos
de referencia, uno por cada clase de complejidad que soporta.

Ejecutar desde la raíz del repositorio:
    python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "Modulos Analizadores de complejidad"))

from Backend.backend import CodeFeatureExtractor, NeuralNetworkComplexityAnalyzer  # noqa: E402


CASOS = {
    "O(1)": """function sumar(a, b) {
  return a + b;
}""",
    "O(log n)": """function busquedaBinaria(arr, objetivo) {
  let inicio = 0;
  let fin = arr.length - 1;
  while (inicio <= fin) {
    let medio = Math.floor((inicio + fin) / 2);
    if (arr[medio] === objetivo) return true;
    else if (arr[medio] < objetivo) inicio = medio + 1;
    else fin = medio - 1;
  }
  return false;
}""",
    "O(n)": """function busquedaLineal(arr, objetivo) {
  for (let i = 0; i < arr.length; i++) {
    if (arr[i] === objetivo) return i;
  }
  return -1;
}""",
    "O(n log n)": """function mergeSort(arr) {
  if (arr.length <= 1) return arr;
  let mid = Math.floor(arr.length / 2);
  let left = mergeSort(arr.slice(0, mid));
  let right = mergeSort(arr.slice(mid));
  return merge(left, right);
}""",
    "O(n²)": """function bubbleSort(arr) {
  for (let i = 0; i < arr.length; i++) {
    for (let j = 0; j < arr.length - i - 1; j++) {
      if (arr[j] > arr[j + 1]) {
        let t = arr[j]; arr[j] = arr[j + 1]; arr[j + 1] = t;
      }
    }
  }
  return arr;
}""",
    "O(n³)": """function triple(n) {
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      for (let k = 0; k < n; k++) {
        console.log(i, j, k);
      }
    }
  }
}""",
    "O(2ⁿ)": """function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}""",
}


class TestExtraccionDeCaracteristicas(unittest.TestCase):
    def test_extrae_20_caracteristicas(self):
        caracteristicas = CodeFeatureExtractor.extract_features(CASOS["O(n)"])
        self.assertEqual(len(caracteristicas), 20)

    def test_detecta_bucles_anidados(self):
        self.assertEqual(CodeFeatureExtractor.count_nested_loops(CASOS["O(n³)"]), 3)

    def test_detecta_recursion(self):
        self.assertGreaterEqual(CodeFeatureExtractor.count_recursion_calls(CASOS["O(2ⁿ)"]), 1)


class TestClasificacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # La clasificación no depende del entrenamiento (tarda ~3 min),
        # así que las pruebas marcan el modelo como listo para ir rápido.
        cls.analizador = NeuralNetworkComplexityAnalyzer()
        cls.analizador.is_trained = True

    def test_clasifica_cada_complejidad(self):
        for esperado, codigo in CASOS.items():
            with self.subTest(complejidad=esperado):
                obtenido, confianza = self.analizador.predict(codigo)
                self.assertEqual(obtenido, esperado)
                self.assertTrue(0.0 <= confianza <= 1.0)

    def test_resultado_determinista(self):
        primero = self.analizador.predict(CASOS["O(n log n)"])
        segundo = self.analizador.predict(CASOS["O(n log n)"])
        self.assertEqual(primero, segundo)


if __name__ == "__main__":
    unittest.main()
