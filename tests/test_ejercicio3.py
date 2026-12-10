"""El Ejercicio 3 de la app da los mismos números que entrega/ejercicio3.ipynb."""

import pytest

from logica.ejercicio3 import cargar_cierres, detectar_cruces, medias_moviles, tramos, variacion_tras_cruces


@pytest.fixture(scope="module")
def tabla():
    return medias_moviles(cargar_cierres("SAN"), "2014-01-01", "2018-12-31", 50, 200)


@pytest.fixture(scope="module")
def cruces(tabla):
    return detectar_cruces(tabla, 50, 200)


def test_filas_y_nulos_como_en_el_notebook(tabla):
    assert len(tabla) == 1278
    assert tabla["SMA50"].isna().sum() == 49
    assert tabla["SMA200"].isna().sum() == 199
    assert str(tabla["SMA200"].first_valid_index().date()) == "2014-10-13"
    assert len(tabla.dropna()) == 1079


def test_los_siete_cruces_del_notebook(cruces):
    esperados = [
        ("2014-12-01", "Death Cross"), ("2015-05-13", "Golden Cross"), ("2015-08-03", "Death Cross"),
        ("2016-10-03", "Golden Cross"), ("2017-12-18", "Death Cross"), ("2018-01-23", "Golden Cross"),
        ("2018-04-04", "Death Cross"),
    ]
    assert [(str(f.date()), t) for f, t in cruces["Tipo"].items()] == esperados
    assert cruces["Tipo"].value_counts().to_dict() == {"Death Cross": 4, "Golden Cross": 3}


def test_aciertos_de_las_senales(tabla, cruces):
    despues = variacion_tras_cruces(tabla, cruces)
    aciertos = despues[despues["¿Señal acertada?"] == "Sí"]["Tipo"].value_counts().to_dict()
    assert aciertos == {"Death Cross": 3, "Golden Cross": 1}
    assert despues["Hasta"].iloc[-1] == tabla.index[-1].date()


def test_tramos_alternan_y_cubren_los_dias_validos(tabla):
    lista = tramos(tabla)
    assert len(lista) == 8  # 7 cruces separan 8 tramos
    assert [t[2] for t in lista] == [True, False, True, False, True, False, True, False]
    assert lista[0][0] == tabla.dropna().index[0]


def test_otras_ventanas_y_activos():
    tabla = medias_moviles(cargar_cierres("NTGY"), "2016-01-01", "2018-12-31", 20, 100)
    assert tabla["SMA20"].isna().sum() == 19
    assert tabla["SMA100"].isna().sum() == 99
    assert set(detectar_cruces(tabla, 20, 100)["Tipo"]) <= {"Golden Cross", "Death Cross"}
