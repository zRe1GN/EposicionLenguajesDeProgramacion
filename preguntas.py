"""Banco de preguntas del Reto Quiz.

NOTA PARA EL EQUIPO: estas 10 preguntas son un EJEMPLO sobre el tema
"Lenguajes de programación" para que la aplicación funcione desde ya.
Cambien el tema y las preguntas por las de su equipo (verifiquen cada dato
antes de entregar). Mientras cada pregunta tenga 4 opciones y un único
índice correcto (0 a 3), el resto del programa no necesita cambios.
"""

from modelos import Pregunta

NOMBRE_TRIVIA = "Reto Quiz: Lenguajes de Programación"

BANCO_PREGUNTAS = [
    Pregunta(1, "¿Quién creó el lenguaje Python?",
             ("Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"), 0),
    Pregunta(2, "¿Qué empresa desarrolló el lenguaje C#?",
             ("Apple", "Microsoft", "Google", "Oracle"), 1),
    Pregunta(3, "¿Qué extensión usan normalmente los archivos de código Python?",
             (".pt", ".pyt", ".py", ".python"), 2),
    Pregunta(4, "¿Qué lenguaje se usa para dar estructura al contenido de una página web?",
             ("SQL", "CSS", "Python", "HTML"), 3),
    Pregunta(5, "¿Qué herramienta de control de versiones se usa en este proyecto?",
             ("Git", "Excel", "Photoshop", "Paint"), 0),
    Pregunta(6, "¿Qué lenguaje se usa para consultar bases de datos relacionales?",
             ("HTML", "SQL", "CSS", "Markdown"), 1),
    Pregunta(7, "¿Qué significan las siglas CSS?",
             ("Computer Style System", "Creative Software Suite",
              "Cascading Style Sheets", "Central Server Syntax"), 2),
    Pregunta(8, "¿Qué símbolo inicia un comentario de una línea en Python?",
             ("//", "--", "/*", "#"), 3),
    Pregunta(9, "¿Qué estructura de Python guarda pares clave-valor?",
             ("Diccionario (dict)", "Lista (list)", "Tupla (tuple)", "Cadena (str)"), 0),
    Pregunta(10, "¿Qué paradigma organiza el código en clases y objetos?",
              ("Programación funcional", "Programación orientada a objetos",
               "Programación lógica", "Ensamblador"), 1),
]
