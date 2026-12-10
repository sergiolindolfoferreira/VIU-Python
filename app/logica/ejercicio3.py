"""
Lógica del Ejercicio 3 (sin Streamlit): medias móviles y cruces (Golden / Death Cross).

Mismo método que entrega/ejercicio3.ipynb, con el activo, el periodo y las
ventanas como parámetros (el enunciado usa SAN, 2014–2018, 50 y 200 sesiones).
"""

import pandas as pd

from logica.entrega import RUTA_DATOS, fu

ACTIVOS = {"SAN": "Banco Santander", "NTGY": "Naturgy", "REE": "Red Eléctrica"}


def cargar_cierres(ticker):
    """Cierres (columna close) de un CSV de entrega/datos/, con la fecha como índice."""
    datos = pd.read_csv(RUTA_DATOS / f"{ticker}.csv", index_col=0, parse_dates=True)
    return datos["close"]


def medias_moviles(cierres, inicio, fin, corta=50, larga=200):
    """
    Filtra primero el periodo y, sobre esos cierres, añade las dos medias móviles.
    Las primeras (ventana − 1) filas de cada media quedan vacías (NaN).
    """
    tabla = cierres.loc[inicio:fin].to_frame("close")
    tabla[f"SMA{corta}"] = tabla["close"].rolling(corta).mean()
    tabla[f"SMA{larga}"] = tabla["close"].rolling(larga).mean()
    return tabla


def detectar_cruces(tabla, corta=50, larga=200):
    """
    Días en los que la media corta pasa de estar por encima a por debajo de la
    larga, o al revés, respecto al día anterior (solo días con ambas medias).
    Golden Cross: la corta pasa a estar por encima. Death Cross: por debajo.
    """
    validos = tabla.dropna().copy()
    encima = validos[f"SMA{corta}"] > validos[f"SMA{larga}"]
    cambia = encima != encima.shift(1)
    if len(cambia):
        cambia.iloc[0] = False  # el primer día válido no tiene día anterior: no es un cruce
    cruces = validos[cambia].copy()
    cruces["Tipo"] = encima[cambia].map({True: "Golden Cross", False: "Death Cross"})
    return cruces


def tramos(tabla, corta=50, larga=200):
    """Tramos seguidos con la media corta por encima (True) o por debajo (False), para el fondo del gráfico."""
    validos = tabla.dropna()
    encima = validos[f"SMA{corta}"] > validos[f"SMA{larga}"]
    grupo = (encima != encima.shift(1)).cumsum()
    return [(dias.index[0], dias.index[-1], bool(dias.iloc[0])) for _, dias in encima.groupby(grupo)]


def variacion_tras_cruces(tabla, cruces):
    """
    Variación del cierre desde cada cruce hasta el siguiente (o hasta el final
    del periodo), con fu.calcular_retorno, y si la señal acertó: un Golden Cross
    acierta si el precio sube; un Death Cross, si baja.
    """
    fechas = list(cruces.index)
    finales = fechas[1:] + [tabla.index[-1]]
    filas = []
    for inicio, fin, tipo in zip(fechas, finales, cruces["Tipo"]):
        variacion = fu.calcular_retorno(tabla.loc[fin, "close"], tabla.loc[inicio, "close"])
        acierto = variacion > 0 if tipo == "Golden Cross" else variacion < 0
        filas.append({
            "Cruce": inicio.date(),
            "Tipo": tipo,
            "Hasta": fin.date(),
            "Sesiones": tabla.index.get_loc(fin) - tabla.index.get_loc(inicio),
            "Variación del cierre (%)": variacion,
            "¿Señal acertada?": "Sí" if acierto else "No",
        })
    return pd.DataFrame(filas)
