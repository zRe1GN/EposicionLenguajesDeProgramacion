"""Pruebas del historial (RF5, RF6, P5, P6 y P7).

Usan una carpeta temporal, así que nunca tocan datos/historial.json real.
Ejecutar desde la carpeta del proyecto:  python -m unittest -v
"""

import json
import os
import tempfile
import unittest

import almacenamiento
from modelos import Partida
from preguntas import BANCO_PREGUNTAS


def partida_terminada(alias, aciertos):
    partida = Partida(alias, list(BANCO_PREGUNTAS))
    for numero in range(partida.total):
        pregunta = partida.pregunta_actual
        if numero < aciertos:
            partida.responder(pregunta.indice_correcto)
        else:
            partida.responder((pregunta.indice_correcto + 1) % 4)
        partida.avanzar()
    return partida


class PruebasAlmacenamiento(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = os.path.join(self.carpeta.name, "datos", "historial.json")

    def tearDown(self):
        self.carpeta.cleanup()

    def test_p6_sin_historial_empieza_vacio_y_guarda_la_primera(self):
        self.assertEqual(almacenamiento.cargar_historial(self.ruta), [])
        registro = almacenamiento.guardar_partida(partida_terminada("Luna", 7), self.ruta)
        self.assertEqual(registro, {"numero": 1, "alias": "Luna", "aciertos": 7, "puntaje": 70})
        self.assertEqual(almacenamiento.cargar_historial(self.ruta), [registro])

    def test_consecutivo_continua_despues_del_ultimo(self):
        almacenamiento.guardar_partida(partida_terminada("Ana", 5), self.ruta)
        almacenamiento.guardar_partida(partida_terminada("Ana", 6), self.ruta)
        historial = almacenamiento.cargar_historial(self.ruta)
        self.assertEqual([r["numero"] for r in historial], [1, 2])

    def test_partida_incompleta_no_se_guarda(self):
        incompleta = Partida("Luna", list(BANCO_PREGUNTAS))
        with self.assertRaises(ValueError):
            almacenamiento.guardar_partida(incompleta, self.ruta)
        self.assertFalse(os.path.exists(self.ruta))

    def test_p5_clasificacion_cinco_mejores_y_empate(self):
        for aciertos in (5, 9, 9, 2, 8, 10):  # 50, 90, 90, 20, 80, 100 puntos
            almacenamiento.guardar_partida(partida_terminada("J", aciertos), self.ruta)
        # "reiniciar": se vuelve a leer desde el archivo
        mejores = almacenamiento.mejores_cinco(almacenamiento.cargar_historial(self.ruta))
        self.assertEqual([r["puntaje"] for r in mejores], [100, 90, 90, 80, 50])
        self.assertEqual([r["numero"] for r in mejores], [6, 2, 3, 5, 1])

    def test_clasificacion_con_menos_de_cinco_muestra_todas(self):
        almacenamiento.guardar_partida(partida_terminada("A", 3), self.ruta)
        almacenamiento.guardar_partida(partida_terminada("B", 4), self.ruta)
        mejores = almacenamiento.mejores_cinco(almacenamiento.cargar_historial(self.ruta))
        self.assertEqual([r["alias"] for r in mejores], ["B", "A"])

    def test_p7_historial_danado_no_se_sobrescribe(self):
        os.makedirs(os.path.dirname(self.ruta))
        contenido_danado = '[{"numero": 1, "alias": "Luna", "aciert'
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            archivo.write(contenido_danado)

        with self.assertRaises(almacenamiento.ErrorHistorial):
            almacenamiento.cargar_historial(self.ruta)
        with self.assertRaises(almacenamiento.ErrorHistorial):
            almacenamiento.guardar_partida(partida_terminada("Sol", 4), self.ruta)

        with open(self.ruta, encoding="utf-8") as archivo:
            self.assertEqual(archivo.read(), contenido_danado)  # intacto

    def test_p7_formato_inesperado_se_rechaza(self):
        os.makedirs(os.path.dirname(self.ruta))
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            json.dump({"no": "es una lista"}, archivo)
        with self.assertRaises(almacenamiento.ErrorHistorial):
            almacenamiento.cargar_historial(self.ruta)


if __name__ == "__main__":
    unittest.main()
