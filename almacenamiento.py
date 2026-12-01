"""Persistencia del historial  ->  PARTE DEL COMPAÑERO (RF5 y RF6).

Todo lo de este archivo está SIN IMPLEMENTAR a propósito. La interfaz ya
llama a estas funciones y muestra un aviso mientras lancen NotImplementedError.

CONTRATO (lo que la interfaz espera):

* Un registro del historial es un diccionario:
      {"numero": 3, "alias": "Luna", "aciertos": 7, "puntaje": 70}
  "numero" es el consecutivo: continúa después del último guardado.

* guardar_partida(partida): recibe una Partida TERMINADA (usa partida.alias,
  partida.aciertos y partida.puntaje), agrega UN registro y lo escribe en disco.

* cargar_historial(): devuelve la lista de registros. Si el archivo no existe,
  devuelve []. Si existe pero no se puede leer, debe LANZAR una excepción
  (no devolver []), para no sobrescribir el historial con datos vacíos (P7).

* mejores_cinco(historial): 5 mejores por puntaje descendente; en empate va
  primero el de menor "numero" (el registrado antes) (RF6 / P5).
"""

ARCHIVO_HISTORIAL = "datos/historial.json"  # sugerido: JSON; pueden cambiarlo


def cargar_historial():
    # TODO (compañero): leer ARCHIVO_HISTORIAL. Ver contrato arriba.
    raise NotImplementedError("cargar_historial pendiente (RF5)")


def guardar_partida(partida):
    # TODO (compañero): numero = último + 1; agregar registro; escribir archivo.
    raise NotImplementedError("guardar_partida pendiente (RF5)")


def mejores_cinco(historial):
    # TODO (compañero): ordenar por (-puntaje, numero) y tomar 5. Ver contrato.
    raise NotImplementedError("mejores_cinco pendiente (RF6)")
