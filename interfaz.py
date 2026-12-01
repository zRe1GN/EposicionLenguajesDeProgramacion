"""Interfaz gráfica (Tkinter): inicio, juego y resultado en una sola ventana.

Cubre RF1, RF2, RF3, RF4 y RF7. La clasificación (RF6) y el guardado (RF5)
están pendientes: ver los comentarios TODO y almacenamiento.py.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import almacenamiento
from modelos import Partida, validar_alias, PUNTOS_POR_ACIERTO
from preguntas import NOMBRE_TRIVIA

COLOR_OK = "#1a7f37"
COLOR_ERROR = "#b42318"


class AplicacionQuiz(tk.Tk):
    def __init__(self, banco_preguntas):
        super().__init__()
        self.title(NOMBRE_TRIVIA)
        self.minsize(520, 420)
        self.banco = banco_preguntas
        self.partida = None
        self.ultimo_alias = ""
        self._accion_enter = None  # función que ejecuta la tecla Enter en la pantalla actual

        self.contenedor = ttk.Frame(self, padding=20)
        self.contenedor.pack(fill="both", expand=True)
        self.bind("<Return>", self._al_pulsar_enter)
        for numero in range(1, 5):  # teclas 1-4 eligen opción (solo en pantalla de pregunta)
            self.bind(str(numero), lambda _e, i=numero - 1: self._elegir_con_tecla(i))
        self._variable_opcion = None

        self.mostrar_inicio()

    # ------------------------------------------------------------ utilidades
    def _limpiar(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()
        self._accion_enter = None
        self._variable_opcion = None

    def _al_pulsar_enter(self, _evento):
        if self._accion_enter:
            self._accion_enter()

    def _elegir_con_tecla(self, indice):
        if self._variable_opcion is not None and not self.partida.ya_respondida:
            self._variable_opcion.set(indice)

    # ---------------------------------------------------------------- inicio
    def mostrar_inicio(self):
        """RF1 y RF7: pide el alias (se rellena con el anterior al jugar de nuevo)."""
        self._limpiar()
        self.partida = None
        ttk.Label(self.contenedor, text=NOMBRE_TRIVIA,
                  font=("TkDefaultFont", 16, "bold"), wraplength=460).pack(pady=(0, 15))
        ttk.Label(self.contenedor, text="Alias (2 a 20 caracteres):").pack(anchor="w")

        self.var_alias = tk.StringVar(value=self.ultimo_alias)
        entrada = ttk.Entry(self.contenedor, textvariable=self.var_alias, width=30)
        entrada.pack(anchor="w", pady=5)
        entrada.focus_set()

        self.etiqueta_error = ttk.Label(self.contenedor, text="",
                                        foreground=COLOR_ERROR, wraplength=460)
        self.etiqueta_error.pack(anchor="w")

        ttk.Button(self.contenedor, text="Iniciar partida",
                   command=self._iniciar_partida).pack(anchor="w", pady=10)
        ttk.Button(self.contenedor, text="Ver clasificación",
                   command=self.mostrar_clasificacion).pack(anchor="w")
        self._accion_enter = self._iniciar_partida

    def _iniciar_partida(self):
        try:
            alias = validar_alias(self.var_alias.get())
        except ValueError as error:
            self.etiqueta_error.config(text=str(error))
            return
        self.ultimo_alias = alias
        self.partida = Partida(alias, list(self.banco))
        self.mostrar_pregunta()

    # -------------------------------------------------------------- pregunta
    def mostrar_pregunta(self):
        """RF2 y RF3: muestra la pregunta actual con su avance y 4 opciones."""
        self._limpiar()
        pregunta = self.partida.pregunta_actual
        ttk.Label(self.contenedor,
                  text=f"Pregunta {self.partida.numero_actual} de {self.partida.total}",
                  font=("TkDefaultFont", 10, "bold")).pack(anchor="w")
        ttk.Label(self.contenedor, text=pregunta.enunciado,
                  font=("TkDefaultFont", 13), wraplength=460).pack(anchor="w", pady=(5, 12))

        self._variable_opcion = tk.IntVar(value=-1)  # -1 = nada seleccionado
        self._radios = []
        for indice, texto in enumerate(pregunta.opciones):
            radio = ttk.Radiobutton(self.contenedor, text=f"{indice + 1}. {texto}",
                                    variable=self._variable_opcion, value=indice)
            radio.pack(anchor="w", pady=2)
            self._radios.append(radio)

        self.etiqueta_feedback = ttk.Label(self.contenedor, text="", wraplength=460)
        self.etiqueta_feedback.pack(anchor="w", pady=10)

        botones = ttk.Frame(self.contenedor)
        botones.pack(anchor="w")
        self.boton_confirmar = ttk.Button(botones, text="Confirmar",
                                          command=self._confirmar)
        self.boton_confirmar.pack(side="left", padx=(0, 8))
        texto_siguiente = "Ver resultado" if self.partida.es_ultima else "Siguiente"
        self.boton_siguiente = ttk.Button(botones, text=texto_siguiente,
                                          command=self._siguiente, state="disabled")
        self.boton_siguiente.pack(side="left")
        self._accion_enter = self._enter_en_pregunta

    def _enter_en_pregunta(self):
        if self.partida.ya_respondida:
            self._siguiente()
        else:
            self._confirmar()

    def _confirmar(self):
        seleccion = self._variable_opcion.get()
        if seleccion < 0:
            self.etiqueta_feedback.config(text="Selecciona una opción antes de confirmar.",
                                          foreground=COLOR_ERROR)
            return
        pregunta = self.partida.pregunta_actual
        acerto = self.partida.responder(seleccion)  # la lógica evalúa una sola vez
        for radio in self._radios:  # bloquear cambios tras confirmar
            radio.state(["disabled"])
        self.boton_confirmar.state(["disabled"])
        if acerto:
            self.etiqueta_feedback.config(text="¡Correcto! +10 puntos", foreground=COLOR_OK)
        else:
            self.etiqueta_feedback.config(
                text=f"Incorrecto. La respuesta correcta era: {pregunta.texto_correcto}",
                foreground=COLOR_ERROR)
        self.boton_siguiente.state(["!disabled"])
        self.boton_siguiente.focus_set()

    def _siguiente(self):
        if not self.partida.ya_respondida:
            return
        self.partida.avanzar()
        if self.partida.terminada:
            self.mostrar_resultado()
        else:
            self.mostrar_pregunta()

    # ------------------------------------------------------------- resultado
    def mostrar_resultado(self):
        """RF4: aciertos, errores y puntaje; intenta guardar UNA vez (RF5)."""
        self._limpiar()
        p = self.partida
        ttk.Label(self.contenedor, text="Fin de la partida",
                  font=("TkDefaultFont", 16, "bold")).pack(anchor="w", pady=(0, 10))
        ttk.Label(self.contenedor, text=f"Jugador: {p.alias}").pack(anchor="w")
        ttk.Label(self.contenedor, text=f"Aciertos: {p.aciertos}").pack(anchor="w")
        ttk.Label(self.contenedor, text=f"Errores: {p.errores}").pack(anchor="w")
        ttk.Label(self.contenedor,
                  text=f"Puntaje: {p.puntaje} / {p.total * PUNTOS_POR_ACIERTO}",
                  font=("TkDefaultFont", 13, "bold")).pack(anchor="w", pady=8)

        estado = self._guardar_una_vez()
        ttk.Label(self.contenedor, text=estado[0], foreground=estado[1],
                  wraplength=460).pack(anchor="w", pady=8)

        ttk.Button(self.contenedor, text="Ver clasificación",
                   command=self.mostrar_clasificacion).pack(anchor="w", pady=(5, 0))
        boton_jugar = ttk.Button(self.contenedor, text="Jugar de nuevo",
                                 command=self.mostrar_inicio)
        boton_jugar.pack(anchor="w", pady=5)
        boton_jugar.focus_set()
        self._accion_enter = self.mostrar_inicio

    def _guardar_una_vez(self):
        """Se llama una sola vez por partida (al mostrar el resultado).

        Devuelve (texto, color). Nunca anuncia éxito si el guardado falló (P7).
        """
        try:
            almacenamiento.guardar_partida(self.partida)
        except NotImplementedError:
            return ("Aviso: el guardado aún no está implementado (RF5 pendiente).",
                    COLOR_ERROR)
        except Exception as error:  # fallo real de lectura/escritura
            return (f"No se pudo guardar la partida: {error}", COLOR_ERROR)
        return ("Partida guardada.", COLOR_OK)

    # ---------------------------------------------------------- clasificación
    def mostrar_clasificacion(self):
        # TODO (compañero) RF6: cargar el historial con almacenamiento.cargar_historial(),
        # obtener almacenamiento.mejores_cinco(...) y dibujar una pantalla con
        # posición, alias y puntaje, más un botón "Volver" (a mostrar_inicio).
        # Si la carga falla, mostrar el error sin inventar un historial vacío.
        messagebox.showinfo("Clasificación", "Pendiente de implementar (RF6).")
