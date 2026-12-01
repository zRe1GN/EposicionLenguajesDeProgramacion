"""Lógica del dominio: Pregunta, Partida y validación del alias.

Este módulo NO importa tkinter ni toca archivos, así que se puede probar
sin abrir ventanas (requisito de las pruebas unitarias U1 a U3).
"""

from dataclasses import dataclass, field

ALIAS_MIN = 2
ALIAS_MAX = 20
PUNTOS_POR_ACIERTO = 10
OPCIONES_POR_PREGUNTA = 4


def validar_alias(texto):
    """RF1: devuelve el alias limpio o lanza ValueError con un mensaje claro."""
    alias = texto.strip()
    if not alias:
        raise ValueError("Escribe un alias para iniciar la partida.")
    if not ALIAS_MIN <= len(alias) <= ALIAS_MAX:
        raise ValueError(
            f"El alias debe tener entre {ALIAS_MIN} y {ALIAS_MAX} caracteres."
        )
    return alias


@dataclass(frozen=True)
class Pregunta:
    """Una pregunta con cuatro opciones y una única respuesta correcta."""

    id: int
    enunciado: str
    opciones: tuple
    indice_correcto: int

    def __post_init__(self):
        if len(self.opciones) != OPCIONES_POR_PREGUNTA:
            raise ValueError(f"La pregunta {self.id} debe tener 4 opciones.")
        if not 0 <= self.indice_correcto < OPCIONES_POR_PREGUNTA:
            raise ValueError(f"La pregunta {self.id} tiene un índice correcto inválido.")

    def es_correcta(self, indice_opcion):
        return indice_opcion == self.indice_correcto

    @property
    def texto_correcto(self):
        return self.opciones[self.indice_correcto]


@dataclass
class Partida:
    """Una partida de un jugador. El puntaje se calcula desde las respuestas."""

    alias: str
    preguntas: list
    _indice: int = 0
    # id de pregunta -> True/False. Al ser un diccionario, cada pregunta se
    # evalúa una sola vez aunque se repita el clic en Confirmar (RF3 / P2 / U3).
    _resultados: dict = field(default_factory=dict)

    # ---- estado de avance ----
    @property
    def total(self):
        return len(self.preguntas)

    @property
    def numero_actual(self):
        """Número de pregunta para mostrar 'Pregunta N de 10' (empieza en 1)."""
        return self._indice + 1

    @property
    def pregunta_actual(self):
        return self.preguntas[self._indice] if self._indice < self.total else None

    @property
    def ya_respondida(self):
        actual = self.pregunta_actual
        return actual is not None and actual.id in self._resultados

    @property
    def es_ultima(self):
        return self._indice == self.total - 1

    @property
    def terminada(self):
        """True cuando las 10 preguntas fueron respondidas y se avanzó del final."""
        return self._indice >= self.total and len(self._resultados) == self.total

    # ---- acciones ----
    def responder(self, indice_opcion):
        """Evalúa la pregunta actual UNA sola vez y devuelve True si acertó.

        Si ya estaba respondida, devuelve el resultado guardado sin cambiar nada.
        """
        actual = self.pregunta_actual
        if actual is None:
            raise ValueError("La partida ya terminó.")
        if actual.id in self._resultados:
            return self._resultados[actual.id]
        if not 0 <= indice_opcion < OPCIONES_POR_PREGUNTA:
            raise ValueError("Selecciona una de las cuatro opciones.")
        self._resultados[actual.id] = actual.es_correcta(indice_opcion)
        return self._resultados[actual.id]

    def avanzar(self):
        """Pasa a la siguiente pregunta; exige haber respondido la actual."""
        if not self.ya_respondida:
            raise ValueError("Responde la pregunta antes de continuar.")
        self._indice += 1

    # ---- resultado (RF4) ----
    @property
    def aciertos(self):
        return sum(1 for acerto in self._resultados.values() if acerto)

    @property
    def errores(self):
        return len(self._resultados) - self.aciertos

    @property
    def puntaje(self):
        return self.aciertos * PUNTOS_POR_ACIERTO
