"""Pruebas unitarias U1 a U3  ->  PARTE DEL COMPAÑERO.

Ejecutar desde la carpeta del proyecto:  python -m unittest -v
Quiten cada self.skipTest(...) cuando escriban la prueba correspondiente.
"""

import unittest

from modelos import Partida
from preguntas import BANCO_PREGUNTAS


def partida_nueva():
    return Partida("Luna", list(BANCO_PREGUNTAS))


class PruebasLogica(unittest.TestCase):
    def test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos(self):
        # TODO: partida nueva -> responder con el índice correcto de la
        # primera pregunta -> comprobar aciertos == 1 y puntaje == 10.
        self.skipTest("U1 pendiente")

    def test_u2_respuesta_incorrecta_no_suma(self):
        # TODO: responder con un índice incorrecto -> aciertos == 0 y puntaje == 0.
        self.skipTest("U2 pendiente")

    def test_u3_repetir_la_misma_respuesta_no_duplica_puntos(self):
        # TODO: llamar a responder(...) dos veces con la respuesta correcta
        # -> aciertos == 1 y puntaje == 10.
        self.skipTest("U3 pendiente")


if __name__ == "__main__":
    unittest.main()
