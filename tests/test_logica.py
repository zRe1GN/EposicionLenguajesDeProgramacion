"""Pruebas unitarias U1 a U3 de la lógica del juego.

Ejecutar desde la carpeta del proyecto:  python -m unittest -v
No abren ventanas: solo usan modelos.py.
"""

import unittest

from modelos import Partida
from preguntas import BANCO_PREGUNTAS


def partida_nueva():
    return Partida("Luna", list(BANCO_PREGUNTAS))


def indice_incorrecto(pregunta):
    return (pregunta.indice_correcto + 1) % 4


class PruebasLogica(unittest.TestCase):
    def test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos(self):
        partida = partida_nueva()
        primera = partida.pregunta_actual
        self.assertTrue(partida.responder(primera.indice_correcto))
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)

    def test_u2_respuesta_incorrecta_no_suma(self):
        partida = partida_nueva()
        primera = partida.pregunta_actual
        self.assertFalse(partida.responder(indice_incorrecto(primera)))
        self.assertEqual(partida.aciertos, 0)
        self.assertEqual(partida.puntaje, 0)
        self.assertEqual(partida.errores, 1)

    def test_u3_repetir_la_misma_respuesta_no_duplica_puntos(self):
        partida = partida_nueva()
        correcta = partida.pregunta_actual.indice_correcto
        partida.responder(correcta)
        partida.responder(correcta)  # segundo clic en Confirmar
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)


class PruebasAdicionales(unittest.TestCase):
    """Casos extra que la guía sugiere: 0 y 100 puntos, y el ejemplo 7/3."""

    def jugar(self, aciertos_deseados):
        partida = partida_nueva()
        for numero in range(partida.total):
            pregunta = partida.pregunta_actual
            indice = (pregunta.indice_correcto if numero < aciertos_deseados
                      else indice_incorrecto(pregunta))
            partida.responder(indice)
            partida.avanzar()
        return partida

    def test_partida_perfecta_da_100(self):
        partida = self.jugar(10)
        self.assertTrue(partida.terminada)
        self.assertEqual(partida.puntaje, 100)

    def test_todo_incorrecto_da_0(self):
        partida = self.jugar(0)
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (0, 10, 0))

    def test_ejemplo_luna_7_aciertos_3_errores_70_puntos(self):
        partida = self.jugar(7)
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (7, 3, 70))

    def test_no_se_puede_avanzar_sin_responder(self):
        partida = partida_nueva()
        with self.assertRaises(ValueError):
            partida.avanzar()


if __name__ == "__main__":
    unittest.main()
