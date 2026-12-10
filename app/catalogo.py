"""
Catálogo de los ejercicios del Trabajo Final.

Una sola fuente con el título, el tema y los parámetros del enunciado de
cada ejercicio. La usan la página de inicio y las páginas de los ejercicios.
"""

EJERCICIOS = [
    {
        "numero": 1,
        "titulo": "Modularización y funciones",
        "icono": ":material/function:",
        "resumen": "El módulo finanzas_utils.py con tres funciones: retorno, volatilidad y su categoría.",
        "datos": "Valores de prueba del enunciado",
        "interactivo": False,  # True cuando su página tenga la versión interactiva
        "notebook": "entrega/ejercicio1.ipynb",
        "parametros": {
            "calcular_retorno": "(110, 100) · (45.5, 52) · (7.35, 6.30) · (10, 0)",
            "calcular_volatilidad": "[100, 102, 99, 103, 101] · [50, 50, 50, 50]",
            "categorizar_volatilidad": "0.99 · 1.0 · 2.0 · 2.01",
        },
    },
    {
        "numero": 2,
        "titulo": "Comparador de acciones",
        "icono": ":material/compare_arrows:",
        "resumen": "Descarga dos acciones con yfinance y compara precio, rendimiento y volatilidad.",
        "datos": "Yahoo Finance (requiere conexión)",
        "interactivo": False,  # True cuando su página tenga la versión interactiva
        "notebook": "entrega/ejercicio2.ipynb",
        "parametros": {
            "Tickers": "AAPL y MSFT",
            "Periodo anual": "01/01/2024 – 31/12/2024 (ambos incluidos)",
            "Periodo mensual": "Diciembre de 2024",
            "Precio": "Cierre sin ajustar por dividendos",
        },
    },
    {
        "numero": 3,
        "titulo": "Cruces de medias móviles",
        "icono": ":material/show_chart:",
        "resumen": "SMA50 y SMA200 de Banco Santander y sus cruces (Golden y Death Cross).",
        "datos": "entrega/datos/SAN.csv",
        "interactivo": False,  # True cuando su página tenga la versión interactiva
        "notebook": "entrega/ejercicio3.ipynb",
        "parametros": {
            "Activo": "SAN (Banco Santander)",
            "Periodo": "01/01/2014 – 31/12/2018",
            "Medias móviles": "50 y 200 sesiones",
        },
    },
    {
        "numero": 4,
        "titulo": "Series temporales",
        "icono": ":material/calendar_month:",
        "resumen": "Huecos del calendario, relleno con forward fill y media mensual de Naturgy.",
        "datos": "entrega/datos/NTGY.csv",
        "interactivo": False,  # True cuando su página tenga la versión interactiva
        "notebook": "entrega/ejercicio4.ipynb",
        "parametros": {
            "Activo": "NTGY (Naturgy)",
            "Periodo": "01/01/2016 – 31/12/2018",
            "Relleno": "Forward fill",
            "Remuestreo": "Mensual, fin de mes (\"ME\")",
            "Año analizado": "2018",
        },
    },
    {
        "numero": 5,
        "titulo": "Web scraping del S&P 500",
        "icono": ":material/travel_explore:",
        "resumen": "Las tablas de componentes y cambios del S&P 500 en Wikipedia.",
        "datos": "Wikipedia (requiere conexión)",
        "interactivo": False,  # True cuando su página tenga la versión interactiva
        "notebook": "entrega/ejercicio5.ipynb",
        "parametros": {
            "Componentes": "List_of_S&P_500_companies",
            "Cambios": "Historical_components_of_the_S&P_500",
            "Cabecera": "User-Agent propio",
        },
    },
]


def buscar_ejercicio(numero):
    """Devuelve el diccionario del ejercicio con ese número."""
    for ejercicio in EJERCICIOS:
        if ejercicio["numero"] == numero:
            return ejercicio
    raise ValueError(f"No existe el ejercicio {numero}.")
