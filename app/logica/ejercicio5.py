"""
Lógica del Ejercicio 5 (sin Streamlit): web scraping de las tablas del S&P 500 en Wikipedia.

Mismo método que entrega/ejercicio5.ipynb. La app puede trabajar con los CSV que
guardó el notebook (sin conexión) o descargar las tablas de nuevo.
"""

import re
from io import StringIO

import pandas as pd
import requests

from logica.entrega import RUTA_ENTREGA

URL_COMPONENTES = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
URL_CAMBIOS = "https://en.wikipedia.org/wiki/Historical_components_of_the_S%26P_500"

# Wikipedia responde 403 al User-Agent por defecto de requests: nos identificamos con uno propio
CABECERAS = {"User-Agent": "VIU-Python-TrabajoFinal/1.0 (curso Introduccion a Python)"}
TIMEOUT = 30  # segundos

CSV_COMPONENTES = RUTA_ENTREGA / "sp500_componentes.csv"
CSV_CAMBIOS = RUTA_ENTREGA / "sp500_cambios.csv"


def descargar_html(url):
    """Descarga una página con nuestro User-Agent. Error si el código de estado no es 200."""
    respuesta = requests.get(url, headers=CABECERAS, timeout=TIMEOUT)
    if respuesta.status_code != 200:
        raise RuntimeError(f"No se ha podido descargar {url} (código {respuesta.status_code} {respuesta.reason}).")
    return respuesta.text


def aplanar_columnas(tabla):
    """
    La tabla de cambios tiene una cabecera de dos filas (MultiIndex): ('Added', 'Ticker'), ...
    Se une en un solo nivel; si los dos niveles son iguales ('Reason', 'Reason') se deja uno.
    """
    tabla = tabla.copy()
    if isinstance(tabla.columns, pd.MultiIndex):
        tabla.columns = [n1 if n1 == n2 else f"{n1} {n2}" for n1, n2 in tabla.columns]
    return tabla


def leer_tablas(html_componentes, html_cambios):
    """Extrae con pd.read_html las tablas con id «constituents» y «changes»."""
    componentes = pd.read_html(StringIO(html_componentes), attrs={"id": "constituents"})[0]
    cambios = pd.read_html(StringIO(html_cambios), attrs={"id": "changes"})[0]
    return componentes, aplanar_columnas(cambios)


def leer_csv_guardados():
    """Las dos tablas tal como las guardó el notebook en entrega/."""
    return pd.read_csv(CSV_COMPONENTES), pd.read_csv(CSV_CAMBIOS)


def anio_mas_antiguo(celda):
    """
    Año más antiguo de una celda «Founded». Hay celdas con varios años, como
    «2007 (1784)» (fusión y fundación original): se toma el menor. None si no hay años.
    """
    anios = [int(texto) for texto in re.findall(r"\b\d{4}\b", str(celda))]
    return min(anios) if anios else None


def mas_antiguas(componentes, n=5):
    """Las n empresas con el año de fundación más antiguo (las empatadas en el último puesto, todas)."""
    tabla = componentes[["Symbol", "Security", "GICS Sector", "Founded"]].copy()
    tabla["Año más antiguo"] = tabla["Founded"].apply(anio_mas_antiguo)
    tabla = tabla.dropna(subset=["Año más antiguo"]).sort_values("Año más antiguo", kind="stable")
    if tabla.empty:
        return tabla
    limite = tabla["Año más antiguo"].iloc[min(n, len(tabla)) - 1]
    tabla = tabla[tabla["Año más antiguo"] <= limite]
    tabla["Año más antiguo"] = tabla["Año más antiguo"].astype(int)
    return tabla.reset_index(drop=True)


def empresas_con_mas_apariciones(cambios, columna):
    """Empresas que más veces aparecen en una columna («Removed Security» o «Added Security»), con empates."""
    conteo = cambios[columna].dropna().str.strip().value_counts()
    empatadas = conteo[conteo == conteo.max()]
    return pd.DataFrame({"Empresa": empatadas.index, "Veces": empatadas.values})


def componentes_por_sector(componentes):
    """Número de empresas de cada sector GICS, de menos a más."""
    return componentes["GICS Sector"].value_counts().sort_values()


def cambios_por_anio(cambios):
    """Entradas y salidas por año según la fecha efectiva («December 4, 2026»)."""
    fechas = pd.to_datetime(cambios["Effective Date"], format="%B %d, %Y", errors="coerce")
    por_anio = pd.DataFrame({
        "Entradas": cambios["Added Security"].notna().groupby(fechas.dt.year).sum(),
        "Salidas": cambios["Removed Security"].notna().groupby(fechas.dt.year).sum(),
    })
    por_anio.index = por_anio.index.astype(int)
    por_anio.index.name = "Año"
    return por_anio
