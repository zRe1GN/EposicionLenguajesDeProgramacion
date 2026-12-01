# Reto Quiz (Python + Tkinter): ESTADO: PRIMERA MITAD

Proyecto final de Lenguajes de Programación. Los códigos RF1–RF7, P1–P7 y U1–U3
vienen de la guía "Proyecto_Final_Lenguajes_Reto_Quiz.docx".

## Cómo ejecutar
    python main.py          # requiere Python 3 con Tkinter instalado
    python -m unittest -v   # pruebas (hoy: 3 pendientes, se muestran como "skipped")

## Estructura
| Archivo | Rol (según la sección 3 de la guía) | Estado |
|---|---|---|
| `modelos.py` | Lógica: `Pregunta`, `Partida`, `validar_alias` | Hecho |
| `preguntas.py` | Banco de 10 preguntas (EJEMPLO, cambiar por el tema del equipo) | Hecho (reemplazable) |
| `interfaz.py` | Interfaz Tkinter: inicio, juego, resultado | Hecho, salvo clasificación |
| `main.py` | Punto de entrada | Hecho |
| `almacenamiento.py` | Datos: cargar/guardar historial | **PENDIENTE (compañero)** |
| `tests/test_logica.py` | Pruebas U1–U3 | **PENDIENTE (compañero)**, esqueleto listo |

## Hecho (primera mitad: hito "versión jugable" del día 7)
- RF1 alias de 2 a 20 caracteres, con espacios recortados y mensaje de error.
- RF2 diez preguntas, cuatro opciones, "Pregunta N de 10".
- RF3 exige selección, evalúa cada pregunta una sola vez, bloquea cambios y muestra acierto/error.
- RF4 aciertos, errores y puntaje sobre 100, calculados desde las respuestas.
- RF7 "Jugar de nuevo" reinicia preguntas y puntaje (alias prellenado, editable).
- Teclado: Tab/Espacio, Enter (confirmar/siguiente) y teclas 1–4 para elegir opción.

## Pendiente para el compañero
- [ ] **RF5** `almacenamiento.py`: `cargar_historial`, `guardar_partida` (ver el contrato en el docstring). La interfaz ya llama a `guardar_partida` una vez al terminar y avisa si falla.
- [ ] **RF6** `interfaz.py` → `mostrar_clasificacion`: pantalla con los 5 mejores (`mejores_cinco`) y botón Volver.
- [ ] **P7** manejo de fallos de lectura/escritura sin sobrescribir el historial con datos vacíos.
- [ ] **U1–U3** completar `tests/test_logica.py`.
- [ ] Pruebas manuales **P1–P7** (tabla en el README final) y prueba con un compañero.
- [ ] Reemplazar/verificar las preguntas de ejemplo por el tema del equipo.
- [ ] README final (integrantes y aportes, resultados P1–P7, paradigma y estructuras) y ZIP.

## Git
Este ZIP no incluye historial de Git. Hagan `git init` y commits propios con los avances reales de cada quien (la guía pide al menos seis y aportes identificables).

## Qué NO se verificó
La interfaz Tkinter no se pudo ejecutar en el entorno donde se escribió (no tenía Tkinter). Se comprobó que compila y que la lógica de `modelos.py` funciona con un script aparte. Pruébenla en su computador y corrijan lo que haga falta.
