# Reto Quiz: Lenguajes de Programación (Python + Tkinter)

Proyecto final de Lenguajes de Programación. Trivia de escritorio de 10 preguntas
con puntaje, historial guardado y clasificación de las 5 mejores partidas. Los
códigos RF1–RF7, P1–P7 y U1–U3 vienen de la guía del proyecto.

## Integrantes y aportes
| Integrante | Aporte |
|---|---|
| Juan Manuel Hurtado Mejia (zRe1GN) | Primera mitad: `modelos.py` (Pregunta, Partida, validar_alias), `preguntas.py`, `interfaz.py` (inicio, juego, resultado, teclado), `main.py`. RF1–RF4 y RF7. |
| David Narvaez Loaiza (SOLFAZZER) | Segunda mitad: `almacenamiento.py` (historial JSON, consecutivo, escritura segura, errores), pantalla de clasificación en `interfaz.py`, pruebas `tests/` (U1–U3 y extra), pruebas P1–P7, mejora de usabilidad y este README. RF5, RF6 y P7. |

**Repositorio:** https://github.com/zRe1GN/EposicionLenguajesDeProgramacion (rama `Primera-Parte`, que contiene ambas mitades).

**Tema:** lenguajes de programación. **Lenguaje:** Python 3 con Tkinter (biblioteca estándar, sin dependencias externas).

## Instalación y ejecución
1. Instalar Python 3.10 o superior con Tkinter (en Windows y macOS viene incluido; en Ubuntu: `sudo apt install python3-tk`).
2. Desde la carpeta del proyecto:

```
python main.py           # abre la aplicación
python -m unittest -v    # ejecuta las pruebas (no abre ventanas)
```

**Teclado:** Tab para moverse, Espacio para pulsar o elegir, teclas **1–4** para elegir opción,
**Enter** para Iniciar, Confirmar, Siguiente o Volver, y **Escape** para volver desde la clasificación.

## Estructura (interfaz, lógica y datos separados)
| Archivo | Parte | Responsabilidad |
|---|---|---|
| `modelos.py` | Lógica | `Pregunta`, `Partida`, `validar_alias`. No usa Tkinter ni archivos. |
| `preguntas.py` | Datos | Banco de 10 preguntas (lista de `Pregunta`). |
| `almacenamiento.py` | Datos | `cargar_historial`, `guardar_partida`, `mejores_cinco`, `ErrorHistorial`. |
| `interfaz.py` | Interfaz | Pantallas de inicio, pregunta, resultado y clasificación en una ventana. |
| `main.py` | — | Punto de entrada. |
| `tests/` | Pruebas | `test_logica.py` (U1–U3 y casos extra) y `test_almacenamiento.py` (RF5, RF6, P5–P7). |
| `evidencias/` | — | Capturas de las pruebas manuales P1–P7 y de la mejora de usabilidad. |

## Ubicación de los datos
El historial se guarda en **`datos/historial.json`**, dentro de la carpeta del proyecto
(la ruta se calcula desde `almacenamiento.py`, así funciona aunque se ejecute desde otra carpeta).
Si no existe, la aplicación empieza con el historial vacío y lo crea al terminar la primera partida.
Ejemplo de contenido:

```json
[{"numero": 1, "alias": "Luna", "aciertos": 7, "puntaje": 70}]
```

Para empezar desde cero, basta con borrar `datos/historial.json`. Esa carpeta está en `.gitignore`.

## Pruebas unitarias (U1–U3)
`python -m unittest -v` → **14 pruebas, todas OK**:
- U1 `test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos`
- U2 `test_u2_respuesta_incorrecta_no_suma`
- U3 `test_u3_repetir_la_misma_respuesta_no_duplica_puntos`
- Extra: 0 y 100 puntos, ejemplo 7/3/70, no avanzar sin responder, consecutivo,
  partida incompleta no se guarda, orden y empate de la clasificación (P5),
  historial nuevo (P6) y archivo dañado que no se sobrescribe (P7).
  Las pruebas de almacenamiento usan una carpeta temporal y no tocan el historial real.

## Pruebas manuales P1–P7
Realizadas en Windows con la aplicación real. Las capturas están en la carpeta `evidencias/`.

| ID | Acción | Esperado | Obtenido | ¿Coincide? |
|---|---|---|---|---|
| P1 | Iniciar con alias vacío o solo espacios | No inicia y pide un alias válido | No inicia; muestra "Escribe un alias para iniciar la partida." ([P1](evidencias/P1.png)) | Sí |
| P2 | Confirmar sin elegir; luego acertar y confirmar varias veces | No avanza; suma solo 10 | Muestra "Selecciona una opción antes de confirmar." Tras acertar: "¡Correcto! +10 puntos", opciones y Confirmar bloqueados ([P2a](evidencias/P2a.png), [P2b](evidencias/P2b.png)) | Sí |
| P3 | 7 correctas y 3 incorrectas | 7 aciertos, 3 errores, 70; un registro | 7 / 3 / 70 / 100 y "Partida guardada (partida n.º 3)" ([P3](evidencias/P3.png)) | Sí |
| P4 | Jugar de nuevo y fallar todo | Empieza de cero, termina en 0 y se conserva la anterior | 0 aciertos, 10 errores, 0 / 100 (partida n.º 4). La clasificación conserva las partidas anteriores ([P4a](evidencias/P4a.png), [P4b](evidencias/P4b.png)) | Sí |
| P5 | Historial vacío; registrar 50, 90, 90, 20, 80 y 100; reiniciar | Solo 5: 100, 90, 90, 80, 50; empate por orden | 100 (n.º 6), 90 (n.º 2), 90 (n.º 3), 80 (n.º 5), 50 (n.º 1); el 20 no aparece ([P5](evidencias/P5.png)) | Sí |
| P6 | Proyecto sin historial previo | Abre sin error y guarda la primera | "Aún no hay partidas registradas"; luego la primera partida queda como n.º 1 ([P6a](evidencias/P6a.png), [P6b](evidencias/P6b.png)) | Sí |
| P7 | Escribir `{roto` en `datos/historial.json` y terminar una partida | Mensaje claro, sin anunciar éxito ni vaciar el historial | "No se pudo guardar la partida. El archivo de historial está dañado… El historial anterior no se modificó." El archivo conserva `{roto` ([P7a](evidencias/P7a.png), [P7b](evidencias/P7b.png)) | Sí |

Además, las pruebas automáticas de `tests/test_almacenamiento.py` repiten P5, P6 y P7 con un archivo temporal.

## Prueba con un compañero
Un compañero jugó una partida y consultó la clasificación sin recibir instrucciones.

- **Dificultad observada:** después de elegir una opción, pulsaba *Siguiente* antes de *Confirmar*. El botón estaba visible aunque desactivado, así que no pasaba nada y no quedaba claro qué faltaba. Fue una dificultad menor.
- **Mejora realizada:** *Siguiente* ya no aparece hasta confirmar la respuesta. Debajo de las opciones hay una indicación ("Elige una opción y pulsa Confirmar (o Enter) para ver si acertaste") y, al elegir una opción, el foco pasa solo a *Confirmar* ([antes y después de confirmar](evidencias/mejora_usabilidad.png)).
- **Teclado:** el recorrido completo se puede hacer sin ratón con Tab, Espacio, teclas 1–4, Enter y Escape.

## Paradigma y estructuras
- **Programación orientada a objetos:** `Pregunta` (dataclass inmutable, `frozen=True`) y `Partida`
  combinan datos y comportamiento (`responder`, `avanzar`, `aciertos`, `puntaje`). `AplicacionQuiz` hereda de `tk.Tk`.
- **Programación dirigida por eventos:** Tkinter llama a nuestros métodos cuando se pulsa un botón o una tecla
  (`command=…` y `bind("<Return>")`).
- **Estructuras:**
  - **Lista** de `Pregunta` para el banco, porque se recorre en orden fijo.
  - **Tupla** para las 4 opciones, porque no deben cambiar.
  - **Diccionario** `id → acierto` en `Partida`: evalúa cada pregunta una sola vez, aunque se repita el clic (RF3/U3).
  - **Lista de diccionarios** para el historial: guarda el orden de registro y se pasa a JSON directamente.
- **Clasificación:** `sorted(historial, key=lambda r: (-r["puntaje"], r["numero"]))[:5]`. Ordena por puntaje
  descendente y, en empate, por el consecutivo menor, que es la partida registrada antes.
- **Guardado seguro:** antes de guardar se lee el historial. Si está dañado, se lanza `ErrorHistorial` y no se escribe nada.
  La escritura va primero a un archivo temporal, que después reemplaza al original (`os.replace`), para no dejar archivos a medias.
