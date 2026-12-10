"""Cada página de la app se abre sin errores, navegando desde app/main.py (con streamlit.testing)."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

CARPETA_APP = Path(__file__).parents[1] / "app"
PAGINAS = sorted(p.name for p in (CARPETA_APP / "paginas").glob("*.py"))


def abrir_app():
    return AppTest.from_file(str(CARPETA_APP / "main.py"), default_timeout=30).run()


def textos_de_insignias(app):
    return [m.value for m in app.markdown if "-badge[" in m.value]


@pytest.mark.parametrize("pagina", PAGINAS)
def test_la_pagina_se_abre_sin_errores(pagina):
    app = abrir_app()
    app.switch_page(f"paginas/{pagina}").run()
    assert not app.exception, app.exception


def test_ejercicio1_restablecer_vuelve_a_los_valores_del_enunciado():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_1.py").run()
    assert not any("personalizados" in t for t in textos_de_insignias(app))

    app.number_input(key="ej1_retorno_precio_final").set_value(120.0).run()
    assert app.session_state["ej1_retorno_precio_final"] == 120.0
    assert any("personalizados" in t for t in textos_de_insignias(app))

    app.button(key="ej1_retorno_restablecer").click().run()
    assert app.session_state["ej1_retorno_precio_final"] == 110.0
    assert not any("personalizados" in t for t in textos_de_insignias(app))
    assert not app.exception


def test_ejercicio1_precio_inicial_cero_muestra_el_error():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_1.py").run()
    app.number_input(key="ej1_retorno_precio_inicial").set_value(0.0).run()
    assert any("ValueError" in e.value for e in app.error)


def test_ejercicio1_explicacion_avisa_si_los_precios_no_son_validos():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_1.py").run()
    app.text_input(key="ej1_volatilidad_precios").set_value("100, 102").run()
    assert any("no son válidos" in w.value for w in app.warning)
    assert any("precios del enunciado" in m.value for m in app.markdown)
    assert not app.exception


def test_ejercicio2_avisa_si_los_dos_tickers_son_iguales():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_2.py").run()
    app.text_input(key="ej2_ticker_b").set_value("aapl").run()
    assert any("ya es el primer ticker" in w.value for w in app.warning)
    assert not app.exception
