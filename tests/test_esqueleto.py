"""Pruebas básicas de la estructura de la app."""

import inspect

from catalogo import EJERCICIOS, buscar_ejercicio
from logica.entrega import RUTA_DATOS, RUTA_ENTREGA, fu


def test_la_app_usa_el_finanzas_utils_de_la_entrega():
    # La app no tiene una copia propia: el módulo importado es el de entrega/
    assert inspect.getfile(fu) == str(RUTA_ENTREGA / "finanzas_utils.py")


def test_finanzas_utils_da_los_resultados_del_notebook_1():
    assert round(fu.calcular_retorno(110, 100), 4) == 10.0
    assert round(fu.calcular_volatilidad([100, 102, 99, 103, 101]), 4) == 3.2869
    assert [fu.categorizar_volatilidad(v) for v in (0.99, 1.0, 2.0, 2.01)] == ["Baja", "Media", "Media", "Alta"]


def test_los_datos_de_la_entrega_existen():
    for fichero in ("SAN.csv", "NTGY.csv", "REE.csv"):
        assert (RUTA_DATOS / fichero).is_file()


def test_catalogo_tiene_los_cinco_ejercicios_con_su_notebook():
    assert [e["numero"] for e in EJERCICIOS] == [1, 2, 3, 4, 5]
    for ejercicio in EJERCICIOS:
        assert (RUTA_ENTREGA.parent / ejercicio["notebook"]).is_file()
        assert ejercicio["parametros"]
    assert buscar_ejercicio(3)["titulo"] == "Cruces de medias móviles"
