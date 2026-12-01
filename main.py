"""Punto de entrada. Ejecutar con:  python main.py"""

from interfaz import AplicacionQuiz
from preguntas import BANCO_PREGUNTAS

if __name__ == "__main__":
    AplicacionQuiz(BANCO_PREGUNTAS).mainloop()
