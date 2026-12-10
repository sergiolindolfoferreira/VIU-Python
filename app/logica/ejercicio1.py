"""
Lógica del Ejercicio 1 (sin Streamlit): las llamadas de prueba del enunciado
y los pasos intermedios de la volatilidad, usando el finanzas_utils.py de entrega/.
"""

import re

import pandas as pd

from logica.entrega import fu

# Las llamadas que pide el enunciado: (texto de la llamada, función, argumentos)
LLAMADAS_ENUNCIADO = [
    ("calcular_retorno(110, 100)", fu.calcular_retorno, (110, 100)),
    ("calcular_retorno(45.5, 52)", fu.calcular_retorno, (45.5, 52)),
    ("calcular_retorno(7.35, 6.30)", fu.calcular_retorno, (7.35, 6.30)),
    ("calcular_retorno(10, 0)", fu.calcular_retorno, (10, 0)),
    ("calcular_volatilidad([100, 102, 99, 103, 101])", fu.calcular_volatilidad, ([100, 102, 99, 103, 101],)),
    ("calcular_volatilidad([50, 50, 50, 50])", fu.calcular_volatilidad, ([50, 50, 50, 50],)),
    ("categorizar_volatilidad(0.99)", fu.categorizar_volatilidad, (0.99,)),
    ("categorizar_volatilidad(1.0)", fu.categorizar_volatilidad, (1.0,)),
    ("categorizar_volatilidad(2.0)", fu.categorizar_volatilidad, (2.0,)),
    ("categorizar_volatilidad(2.01)", fu.categorizar_volatilidad, (2.01,)),
]


def ejecutar_llamadas_enunciado():
    """
    Ejecuta cada llamada del enunciado y devuelve una tabla con el resultado.

    Si la llamada lanza un ValueError (por ejemplo, precio inicial 0), el
    resultado es el texto del error, igual que se muestra en el notebook.
    """
    filas = []
    for texto, funcion, argumentos in LLAMADAS_ENUNCIADO:
        try:
            valor = funcion(*argumentos)
            resultado = round(valor, 4) if isinstance(valor, float) else valor
            filas.append({"Llamada": texto, "Resultado": str(resultado), "Error": False})
        except ValueError as error:
            filas.append({"Llamada": texto, "Resultado": f"ValueError: {error}", "Error": True})
    return pd.DataFrame(filas)


def leer_precios(texto):
    """
    Convierte un texto como "100, 102, 99" en una lista de números.

    Acepta comas, punto y coma o espacios como separadores y el punto como
    separador decimal. Lanza ValueError si algún valor no es un número.
    """
    trozos = [t for t in re.split(r"[,;\s]+", texto.strip()) if t]
    precios = []
    for trozo in trozos:
        try:
            precios.append(float(trozo))
        except ValueError:
            raise ValueError(f"«{trozo}» no es un número. Usa el punto para los decimales, por ejemplo 99.5.")
    return precios


def pasos_volatilidad(precios):
    """
    Tabla con los pasos de calcular_volatilidad para cada día:
    precio, precio anterior, retorno en % y desviación al cuadrado respecto a la media.
    """
    tabla = pd.DataFrame({"Precio": pd.Series(precios, dtype="float64")})
    tabla["Precio anterior"] = tabla["Precio"].shift(1)
    tabla["Retorno (%)"] = (tabla["Precio"] - tabla["Precio anterior"]) / tabla["Precio anterior"] * 100
    media = tabla["Retorno (%)"].mean()  # mean() ignora el NaN del primer día
    tabla["(Retorno − media)²"] = (tabla["Retorno (%)"] - media) ** 2
    tabla.index = [f"Día {i}" for i in range(1, len(tabla) + 1)]
    return tabla


def resumen_volatilidad(precios):
    """Los números intermedios de la fórmula: n, media, suma de cuadrados, varianza y desviación."""
    tabla = pasos_volatilidad(precios)
    n = int(tabla["Retorno (%)"].notna().sum())
    suma_cuadrados = float(tabla["(Retorno − media)²"].sum())
    varianza = suma_cuadrados / (n - 1)
    return {
        "n": n,
        "media": float(tabla["Retorno (%)"].mean()),
        "suma_cuadrados": suma_cuadrados,
        "varianza": varianza,
        "desviacion": varianza ** 0.5,
        # Para comparar: dividiendo entre n (lo que hace np.std por defecto) sale otro número
        "desviacion_entre_n": (suma_cuadrados / n) ** 0.5,
    }
