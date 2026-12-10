"""
El Ejercicio 5 de la app da los mismos resultados que entrega/ejercicio5.ipynb.

Las pruebas usan los CSV que guardó el notebook, así que no necesitan conexión.
"""

import pandas as pd
import pytest

from logica.ejercicio5 import (anio_mas_antiguo, cambios_por_anio, componentes_por_sector,
                               empresas_con_mas_apariciones, leer_csv_guardados, leer_tablas, mas_antiguas)


@pytest.fixture(scope="module")
def tablas():
    return leer_csv_guardados()


def test_tamanos_de_los_csv(tablas):
    componentes, cambios = tablas
    assert componentes.shape == (503, 8)
    assert cambios.shape == (416, 7)
    assert list(cambios.columns) == ["Effective Date", "Added Ticker", "Added Security", "Removed Ticker",
                                     "Removed Security", "Reason", "Refs"]


@pytest.mark.parametrize("celda, anio", [("1902", 1902), ("2007 (1784)", 1784), ("2000 (1799 / 1871)", 1799),
                                         ("sin fecha", None), (float("nan"), None)])
def test_anio_mas_antiguo(celda, anio):
    assert anio_mas_antiguo(celda) == anio


def test_empresa_mas_antigua(tablas):
    componentes, _ = tablas
    tabla = mas_antiguas(componentes, 5)
    assert list(tabla["Security"]) == ["BNY Mellon", "State Street Corporation", "JPMorgan Chase", "DuPont",
                                       "Colgate-Palmolive"]
    assert tabla.loc[0, "Año más antiguo"] == 1784
    assert tabla.loc[0, "Founded"] == "2007 (1784)"


def test_mas_antiguas_incluye_empates_y_filtra_por_sector(tablas):
    componentes, _ = tablas
    financieras = componentes[componentes["GICS Sector"] == "Financials"]
    tabla = mas_antiguas(financieras, 1)
    assert list(tabla["Security"]) == ["BNY Mellon"]
    assert mas_antiguas(componentes.iloc[0:0], 5).empty


def test_empresas_con_mas_salidas_y_entradas(tablas):
    _, cambios = tablas
    salidas = empresas_con_mas_apariciones(cambios, "Removed Security")
    entradas = empresas_con_mas_apariciones(cambios, "Added Security")
    assert set(salidas["Veces"]) == {2} and set(entradas["Veces"]) == {2}
    assert set(salidas["Empresa"]) == {"Discovery, Inc.", "Allergan", "DuPont", "21st Century Fox", "Owens-Illinois",
                                       "Kraft Foods", "Covidien", "Cooper Industries", "Allegheny Energy"}
    assert set(entradas["Empresa"]) == {"Willis Towers Watson", "DuPont", "Fox Corporation", "Kraft Foods"}


def test_sectores_y_cambios_por_anio(tablas):
    componentes, cambios = tablas
    assert componentes_por_sector(componentes).sum() == 503
    por_anio = cambios_por_anio(cambios)
    assert (por_anio.index.min(), por_anio.index.max()) == (1976, 2026)
    assert (por_anio["Entradas"].idxmax(), por_anio["Entradas"].max()) == (2016, 30)


def test_leer_tablas_aplana_la_cabecera_de_cambios():
    """Mismo HTML que Wikipedia en miniatura: la tabla de cambios tiene cabecera de dos filas."""
    html_componentes = """<table id="constituents"><tr><th>Symbol</th><th>Security</th></tr>
        <tr><td>MMM</td><td>3M</td></tr></table>"""
    html_cambios = """<table id="otra"><tr><th>X</th></tr><tr><td>1</td></tr></table>
        <table id="changes">
        <tr><th rowspan="2">Effective Date</th><th colspan="2">Added</th><th rowspan="2">Reason</th></tr>
        <tr><th>Ticker</th><th>Security</th></tr>
        <tr><td>December 4, 2026</td><td>RKT</td><td>Rocket Companies</td><td>Motivo</td></tr></table>"""
    componentes, cambios = leer_tablas(html_componentes, html_cambios)
    assert list(componentes.columns) == ["Symbol", "Security"]
    assert list(cambios.columns) == ["Effective Date", "Added Ticker", "Added Security", "Reason"]
    assert cambios.loc[0, "Added Security"] == "Rocket Companies"
    assert isinstance(cambios, pd.DataFrame)
