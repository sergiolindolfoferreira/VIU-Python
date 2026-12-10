"""
El Ejercicio 2 de la app da los mismos números que entrega/ejercicio2.ipynb.

Las pruebas no descargan nada: usan los cierres sin ajustar de AAPL y MSFT de
2024 guardados en tests/datos/ej2_cierres_2024.csv (descargados con yfinance).
"""

from pathlib import Path

import pandas as pd
import pytest

from logica.ejercicio2 import analizar, base_100, frase_mejor_rendimiento, frases_comparativas, tabla_resumen

CIERRES = pd.read_csv(Path(__file__).parent / "datos" / "ej2_cierres_2024.csv", index_col=0, parse_dates=True)

# Resultados mostrados en el notebook del Ejercicio 2 (redondeados a 4 decimales)
ESPERADOS = {
    "AAPL": {"ultimo_precio": 250.42, "rendimiento_anual": 34.8955, "volatilidad_anual": 1.4125,
             "rendimiento_mensual": 4.5202, "volatilidad_mensual": 1.0385},
    "MSFT": {"ultimo_precio": 421.5, "rendimiento_anual": 13.6517, "volatilidad_anual": 1.2551,
             "rendimiento_mensual": -2.1996, "volatilidad_mensual": 1.2090},
}


@pytest.mark.parametrize("ticker", ["AAPL", "MSFT"])
def test_analisis_coincide_con_el_notebook(ticker):
    resultado = analizar(CIERRES[ticker], 2024, 12)
    for clave, valor in ESPERADOS[ticker].items():
        assert round(resultado[clave], 4) == valor, clave
    assert resultado["categoria_anual"] == "Media"
    assert resultado["categoria_mensual"] == "Media"
    assert resultado["sesiones_anio"] == 252
    assert resultado["sesiones_mes"] == 21
    assert str(resultado["fecha_ultimo_precio"]) == "2024-12-31"


def test_frases_comparativas():
    a, b = analizar(CIERRES["AAPL"], 2024, 12), analizar(CIERRES["MSFT"], 2024, 12)
    frases = frases_comparativas("AAPL", a, "MSFT", b, 2024, 12)
    assert len(frases) == 5
    assert "AAPL ha sido más volátil que MSFT" in frases[1]
    assert "MSFT ha sido más volátil que AAPL" in frases[2]
    assert "AAPL ha tenido mejor rendimiento (34.8955 %)" in frases[3]
    assert "AAPL ha tenido mejor rendimiento (4.5202 %)" in frases[4]


def test_frase_de_empate():
    assert "el mismo rendimiento" in frase_mejor_rendimiento("2024", "A", 1.0, "B", 1.0)


def test_otro_mes_cambia_los_resultados_mensuales():
    enero = analizar(CIERRES["AAPL"], 2024, 1)
    diciembre = analizar(CIERRES["AAPL"], 2024, 12)
    assert enero["rendimiento_mensual"] != diciembre["rendimiento_mensual"]
    assert enero["rendimiento_anual"] == diciembre["rendimiento_anual"]


def test_mes_con_pocos_cierres_lanza_error():
    with pytest.raises(ValueError, match="al menos 3"):
        analizar(CIERRES["AAPL"].loc[:"2024-12-03"], 2024, 12)


def test_base_100_empieza_en_100():
    assert (base_100(CIERRES).iloc[0] == 100).all()


def test_tabla_resumen_redondea_a_4_decimales():
    a, b = analizar(CIERRES["AAPL"], 2024, 12), analizar(CIERRES["MSFT"], 2024, 12)
    tabla = tabla_resumen("AAPL", a, "MSFT", b, 2024, 12)
    assert tabla.loc["Rendimiento 2024 (%)", "AAPL"] == "34.8955"
    assert tabla.loc["Volatilidad diciembre (%)", "MSFT"] == "1.2090"
