"""
Lógica del Ejercicio 2 (sin Streamlit): comparador de dos acciones con yfinance.

Mismas definiciones que entrega/ejercicio2.ipynb, pero con el año y el mes como
parámetros (el enunciado usa 2024 y diciembre de 2024).
"""

import logging

import pandas as pd
import yfinance as yf

from logica.entrega import fu

# Los avisos al usuario los da la app; silenciamos los mensajes internos de yfinance
logging.getLogger("yfinance").setLevel(logging.CRITICAL)

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def descargar_cierres(ticker, anio):
    """
    Descarga los cierres SIN ajustar del año indicado (1 de enero a 31 de diciembre).

    yfinance no incluye la fecha 'end', así que se pide hasta el 1 de enero del
    año siguiente. Devuelve una Series, o None si yfinance no devuelve datos.
    """
    datos = yf.download(
        ticker,
        start=f"{anio}-01-01",
        end=f"{anio + 1}-01-01",
        auto_adjust=False,
        multi_level_index=False,
        progress=False,
    )
    if datos.empty or "Close" not in datos.columns:
        return None
    cierres = datos["Close"].dropna()
    if cierres.empty:
        return None
    cierres.name = ticker
    return cierres


def cierres_del_mes(cierres, anio, mes):
    """Cierres de un mes concreto (mes de 1 a 12)."""
    return cierres.loc[f"{anio}-{mes:02d}"]


def analizar(cierres, anio, mes):
    """
    Calcula los datos del enunciado para una serie de cierres de un año:
    último precio, rendimiento y volatilidad (con categoría) del año y del mes.
    Lanza ValueError si el mes tiene menos de 3 cierres.
    """
    del_mes = cierres_del_mes(cierres, anio, mes)
    if len(del_mes) < 3:
        raise ValueError(f"{cierres.name} solo tiene {len(del_mes)} cierres en {MESES[mes - 1]} de {anio}; "
                         "hacen falta al menos 3 para la volatilidad.")
    volatilidad_anual = fu.calcular_volatilidad(cierres)
    volatilidad_mensual = fu.calcular_volatilidad(del_mes)
    return {
        "ultimo_precio": float(cierres.iloc[-1]),
        "fecha_ultimo_precio": cierres.index[-1].date(),
        "rendimiento_anual": float(fu.calcular_retorno(cierres.iloc[-1], cierres.iloc[0])),
        "volatilidad_anual": volatilidad_anual,
        "categoria_anual": fu.categorizar_volatilidad(volatilidad_anual),
        "rendimiento_mensual": float(fu.calcular_retorno(del_mes.iloc[-1], del_mes.iloc[0])),
        "volatilidad_mensual": volatilidad_mensual,
        "categoria_mensual": fu.categorizar_volatilidad(volatilidad_mensual),
        "sesiones_anio": len(cierres),
        "sesiones_mes": len(del_mes),
    }


def frase_mejor_rendimiento(periodo, ticker_a, rend_a, ticker_b, rend_b):
    if rend_a > rend_b:
        return f"En {periodo}, {ticker_a} ha tenido mejor rendimiento ({rend_a:.4f} %) que {ticker_b} ({rend_b:.4f} %)."
    elif rend_b > rend_a:
        return f"En {periodo}, {ticker_b} ha tenido mejor rendimiento ({rend_b:.4f} %) que {ticker_a} ({rend_a:.4f} %)."
    else:
        return f"En {periodo}, {ticker_a} y {ticker_b} han tenido el mismo rendimiento ({rend_a:.4f} %)."


def frase_mas_volatil(periodo, ticker_a, vol_a, ticker_b, vol_b):
    if vol_a > vol_b:
        return f"En {periodo}, {ticker_a} ha sido más volátil que {ticker_b}."
    elif vol_b > vol_a:
        return f"En {periodo}, {ticker_b} ha sido más volátil que {ticker_a}."
    else:
        return f"En {periodo}, {ticker_a} y {ticker_b} han tenido la misma volatilidad."


def frases_comparativas(ticker_a, a, ticker_b, b, anio, mes):
    """Las frases que pide el enunciado, en el mismo orden que el notebook."""
    nombre_mes = f"{MESES[mes - 1]} de {anio}"
    return [
        f"{ticker_a} cerró el {a['fecha_ultimo_precio']:%d/%m/%Y} a {a['ultimo_precio']:.4f} USD y "
        f"{ticker_b} el {b['fecha_ultimo_precio']:%d/%m/%Y} a {b['ultimo_precio']:.4f} USD.",
        f"Volatilidad de {anio}: {ticker_a} {a['volatilidad_anual']:.4f} % ({a['categoria_anual']}) y "
        f"{ticker_b} {b['volatilidad_anual']:.4f} % ({b['categoria_anual']}). "
        + frase_mas_volatil(str(anio), ticker_a, a["volatilidad_anual"], ticker_b, b["volatilidad_anual"]),
        f"Volatilidad de {nombre_mes}: {ticker_a} {a['volatilidad_mensual']:.4f} % ({a['categoria_mensual']}) y "
        f"{ticker_b} {b['volatilidad_mensual']:.4f} % ({b['categoria_mensual']}). "
        + frase_mas_volatil(nombre_mes, ticker_a, a["volatilidad_mensual"], ticker_b, b["volatilidad_mensual"]),
        frase_mejor_rendimiento(f"el año {anio}", ticker_a, a["rendimiento_anual"], ticker_b, b["rendimiento_anual"]),
        frase_mejor_rendimiento(nombre_mes, ticker_a, a["rendimiento_mensual"], ticker_b, b["rendimiento_mensual"]),
    ]


def base_100(cierres_juntos):
    """Pasa cada columna a base 100: el primer cierre del periodo vale 100."""
    return cierres_juntos / cierres_juntos.iloc[0] * 100


def tabla_resumen(ticker_a, a, ticker_b, b, anio, mes):
    """Tabla con los resultados de los dos tickers, redondeados a 4 decimales para mostrar."""
    nombre_mes = MESES[mes - 1]
    tabla = pd.DataFrame({ticker_a: a, ticker_b: b}).drop(index=["sesiones_anio", "sesiones_mes"])
    tabla.index = [
        "Último precio (USD)", "Fecha del último precio",
        f"Rendimiento {anio} (%)", f"Volatilidad {anio} (%)", f"Categoría {anio}",
        f"Rendimiento {nombre_mes} (%)", f"Volatilidad {nombre_mes} (%)", f"Categoría {nombre_mes}",
    ]
    return tabla.map(lambda x: f"{x:.4f}" if isinstance(x, float) else str(x))
