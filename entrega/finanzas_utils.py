"""
finanzas_utils.py
=================

Módulo con funciones financieras básicas para el Trabajo Final de
Introducción a Python (VIU).

Funciones (nombres y firmas tal y como aparecen en el enunciado):

- calcular_retorno(precio_final, precio_inicial)
- calcular_volatilidad(precios)
- categorizar_volatilidad(volatilidad)

Uso desde un notebook o desde otro script:

    import finanzas_utils as fu
    fu.calcular_retorno(110, 100)   # 10.0
"""

import pandas as pd


def calcular_retorno(precio_final, precio_inicial):
    """
    Devuelve el porcentaje de cambio entre dos precios:

        ((precio_final - precio_inicial) / precio_inicial) * 100

    Parámetros
    ----------
    precio_final : float
        Precio al final del periodo.
    precio_inicial : float
        Precio al inicio del periodo. Debe ser mayor que 0.

    Devuelve
    --------
    float
        Variación en %. Por ejemplo, de 100 a 110 devuelve 10.0.

    Lanza
    -----
    ValueError
        Si precio_inicial es menor o igual que 0 (no se puede dividir entre 0
        y un precio negativo no tiene sentido).
    """
    if precio_inicial <= 0:
        raise ValueError(
            f"El precio inicial debe ser mayor que 0 (se recibió {precio_inicial})."
        )
    return (precio_final - precio_inicial) / precio_inicial * 100


def calcular_volatilidad(precios):
    """
    Devuelve la volatilidad de una serie de precios de cierre: la desviación
    estándar muestral (dividiendo entre n - 1) de los retornos diarios en %.

    Pasos:
    1. Retorno diario en % de cada día respecto al anterior:
           r_t = (P_t - P_{t-1}) / P_{t-1} * 100
       El precio del día anterior se obtiene con shift(1). El primer día no
       tiene día anterior, así que su retorno es NaN y se descarta.
    2. Desviación estándar muestral de esos n retornos:
           s = raíz( suma((r_i - media)^2) / (n - 1) )

    Parámetros
    ----------
    precios : list o pandas.Series
        Precios de cierre ordenados del más antiguo al más reciente.

    Devuelve
    --------
    float
        Volatilidad diaria en % (sin anualizar).

    Lanza
    -----
    ValueError
        Si hay menos de 3 precios: con menos de 2 retornos no se puede
        calcular una desviación estándar muestral (n - 1 sería 0).
    """
    # Convertimos a Series de pandas para poder usar shift(), tanto si nos
    # pasan una lista como una Series.
    precios = pd.Series(precios, dtype="float64")

    # 1. Retornos diarios en %: cada precio frente al del día anterior.
    precio_anterior = precios.shift(1)
    retornos = (precios - precio_anterior) / precio_anterior * 100
    retornos = retornos.dropna()  # el primer día no tiene retorno

    n = len(retornos)
    if n < 2:
        raise ValueError(
            "Se necesitan al menos 3 precios (2 retornos) para calcular "
            "la desviación estándar muestral."
        )

    # 2. Desviación estándar muestral, escrita con la fórmula (n - 1).
    media = retornos.sum() / n
    varianza_muestral = ((retornos - media) ** 2).sum() / (n - 1)
    return float(varianza_muestral ** 0.5)


def categorizar_volatilidad(volatilidad):
    """
    Clasifica una volatilidad diaria en %:

    - "Baja"  si es menor que 1
    - "Media" si está entre 1 y 2 (ambos incluidos)
    - "Alta"  si es mayor que 2

    Parámetros
    ----------
    volatilidad : float
        Volatilidad diaria en % (por ejemplo, el resultado de
        calcular_volatilidad).

    Devuelve
    --------
    str
        "Baja", "Media" o "Alta".
    """
    if volatilidad < 1:
        return "Baja"
    elif volatilidad <= 2:
        return "Media"
    else:
        return "Alta"
