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


def test_ejercicio3_valida_las_ventanas_y_cambia_de_activo():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_3.py").run()
    assert [m.value for m in app.metric][:3] == ["1278", "49", "199"]

    app.number_input(key="ej3_corta").set_value(250).run()
    assert any("menos sesiones" in w.value for w in app.warning)

    app.button(key="ej3_restablecer").click().run()
    app.selectbox(key="ej3_activo").set_value("NTGY").run()
    assert not app.exception


def test_ejercicio3_ajusta_las_fechas_al_cambiar_a_un_activo_con_menos_historia():
    """REE empieza el 01/07/2005: una fecha anterior elegida con SAN no debe romper la página."""
    from datetime import date

    app = abrir_app()
    app.switch_page("paginas/ejercicio_3.py").run()
    app.date_input(key="ej3_inicio").set_value(date(2004, 1, 2)).run()
    app.selectbox(key="ej3_activo").set_value("REE").run()

    assert not app.exception
    assert app.date_input(key="ej3_inicio").value == date(2005, 7, 1)
    assert any("se han ajustado las fechas" in i.value for i in app.info)


def test_ejercicio4_muestra_los_numeros_del_notebook_y_ajusta_el_anio():
    from datetime import date

    app = abrir_app()
    app.switch_page("paginas/ejercicio_4.py").run()
    assert not app.exception
    assert [m.value for m in app.metric][:4] == ["767", "1093", "326", "0"]
    assert [m.value for m in app.metric][4:6] == ["Septiembre", "Febrero"]

    # Si el periodo deja fuera el año analizado, se toma el último año del periodo
    app.date_input(key="ej4_fin").set_value(date(2017, 6, 30)).run()
    assert not app.exception
    assert app.selectbox(key="ej4_anio").value == 2017

    app.selectbox(key="ej4_activo").set_value("REE").run()
    assert not app.exception


def test_ejercicio4_desde_posterior_a_hasta_avisa_sin_romper_la_pagina():
    from datetime import date

    app = abrir_app()
    app.switch_page("paginas/ejercicio_4.py").run()
    app.date_input(key="ej4_inicio").set_value(date(2019, 1, 1)).run()

    assert not app.exception
    assert any("anterior a «Hasta»" in w.value for w in app.warning)
    assert app.date_input(key="ej4_inicio").value == date(2019, 1, 1)  # los selectores siguen ahí
    assert app.selectbox(key="ej4_anio").disabled


def test_ejercicio4_solo_ofrece_anios_con_cotizaciones():
    """El 01/01/2019 no tiene cotización: 2019 no debe aparecer como año analizable."""
    from datetime import date

    app = abrir_app()
    app.switch_page("paginas/ejercicio_4.py").run()
    app.date_input(key="ej4_fin").set_value(date(2019, 1, 1)).run()

    assert not app.exception
    assert app.selectbox(key="ej4_anio").options == ["2016", "2017", "2018"]


def test_ejercicio5_muestra_los_resultados_del_notebook_sin_conexion():
    app = abrir_app()
    app.switch_page("paginas/ejercicio_5.py").run()
    assert not app.exception
    valores = [m.value for m in app.metric]
    assert valores[:3] == ["503 × 8", "416 × 7", "BNY Mellon"]

    app.selectbox(key="ej5_sector").set_value("Financials").run()
    assert not app.exception
    app.text_input(key="ej5_buscar").input("DuPont").run()
    assert any("contienen «DuPont»" in c.value for c in app.caption)
