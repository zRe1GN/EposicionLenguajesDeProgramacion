"""Persistencia del historial en un archivo JSON (RF5 y RF6).

CONTRATO (lo que la interfaz espera):

* Un registro del historial es un diccionario:
      {"numero": 3, "alias": "Luna", "aciertos": 7, "puntaje": 70}
  "numero" es el consecutivo: continúa después del último guardado.

* guardar_partida(partida): recibe una Partida TERMINADA (usa partida.alias,
  partida.aciertos y partida.puntaje), agrega UN registro y lo escribe en disco.

* cargar_historial(): devuelve la lista de registros. Si el archivo no existe,
  devuelve []. Si existe pero no se puede leer, LANZA ErrorHistorial
  (no devuelve []), para no sobrescribir el historial con datos vacíos (P7).

* mejores_cinco(historial): 5 mejores por puntaje descendente; en empate va
  primero el de menor "numero" (el registrado antes) (RF6 / P5).

Decisiones:
* Se usa una LISTA de diccionarios porque el historial es una secuencia en
  orden de registro y cada registro tiene campos con nombre (fácil de pasar a JSON).
* La ruta se calcula desde la carpeta de este archivo, así el historial queda en
  <proyecto>/datos/historial.json sin importar desde dónde se ejecute main.py.
* La escritura es "atómica": se escribe primero un archivo temporal y luego se
  reemplaza el original. Si algo falla a mitad, el historial anterior queda intacto.
* Todas las funciones aceptan un parámetro opcional `ruta` para que las pruebas
  usen un archivo temporal y no toquen el historial real.
"""

import json
import os
import tempfile

CARPETA_PROYECTO = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_HISTORIAL = os.path.join(CARPETA_PROYECTO, "datos", "historial.json")
CANTIDAD_CLASIFICACION = 5
CAMPOS = ("numero", "alias", "aciertos", "puntaje")


class ErrorHistorial(Exception):
    """El historial existe pero no se pudo leer o escribir."""


# --------------------------------------------------------------------- lectura
def _validar_registro(registro, posicion):
    """Comprueba que un registro leído del archivo tenga la forma esperada."""
    if not isinstance(registro, dict) or any(campo not in registro for campo in CAMPOS):
        raise ErrorHistorial(f"El registro {posicion} del historial está incompleto.")
    for campo in ("numero", "aciertos", "puntaje"):
        valor = registro[campo]
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ErrorHistorial(f"El registro {posicion} tiene un '{campo}' inválido.")
    if not isinstance(registro["alias"], str):
        raise ErrorHistorial(f"El registro {posicion} tiene un alias inválido.")


def cargar_historial(ruta=None):
    """RF5: devuelve la lista de registros guardados ([] si aún no hay archivo)."""
    ruta = ruta or ARCHIVO_HISTORIAL
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except json.JSONDecodeError as error:
        raise ErrorHistorial(
            f"El archivo de historial está dañado y no se puede leer ({ruta})."
        ) from error
    except OSError as error:
        raise ErrorHistorial(f"No se pudo abrir el historial: {error.strerror}.") from error

    if not isinstance(datos, list):
        raise ErrorHistorial("El archivo de historial no tiene el formato esperado.")
    for posicion, registro in enumerate(datos, start=1):
        _validar_registro(registro, posicion)
    return datos


# ------------------------------------------------------------------- escritura
def _escribir_historial(historial, ruta):
    """Escribe en un temporal y luego reemplaza el archivo (no deja archivos a medias)."""
    carpeta = os.path.dirname(ruta)
    try:
        os.makedirs(carpeta, exist_ok=True)
        descriptor, ruta_temporal = tempfile.mkstemp(dir=carpeta, suffix=".tmp")
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as archivo:
                json.dump(historial, archivo, ensure_ascii=False, indent=2)
            os.replace(ruta_temporal, ruta)
        except BaseException:
            if os.path.exists(ruta_temporal):
                os.remove(ruta_temporal)
            raise
    except OSError as error:
        raise ErrorHistorial(
            f"No se pudo guardar el historial: {error.strerror or error}."
        ) from error


def crear_registro(numero, partida):
    return {
        "numero": numero,
        "alias": partida.alias,
        "aciertos": partida.aciertos,
        "puntaje": partida.puntaje,
    }


def guardar_partida(partida, ruta=None):
    """RF5: agrega UN registro de una partida terminada y lo guarda en disco.

    Primero lee el historial actual: si está dañado, lanza ErrorHistorial y
    NO escribe nada (así no se reemplazan los datos existentes por una lista vacía).
    Devuelve el registro guardado.
    """
    if not partida.terminada:
        raise ValueError("Solo se guardan partidas terminadas.")
    ruta = ruta or ARCHIVO_HISTORIAL
    historial = cargar_historial(ruta)
    ultimo_numero = max((registro["numero"] for registro in historial), default=0)
    registro = crear_registro(ultimo_numero + 1, partida)
    historial.append(registro)
    _escribir_historial(historial, ruta)
    return registro


# --------------------------------------------------------------- clasificación
def mejores_cinco(historial):
    """RF6: hasta 5 registros, de mayor a menor puntaje; en empate, el más antiguo."""
    ordenados = sorted(historial, key=lambda r: (-r["puntaje"], r["numero"]))
    return ordenados[:CANTIDAD_CLASIFICACION]
