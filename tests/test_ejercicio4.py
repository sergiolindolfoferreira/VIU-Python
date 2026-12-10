"""El Ejercicio 4 de la app da los mismos números que entrega/ejercicio4.ipynb."""

import pytest

from logica.ejercicio3 import cargar_cierres
from logica.ejercicio4 import (antes_y_despues, comparar_sin_relleno, extremos_del_anio, festivos,
                               huecos_por_dia_semana, media_mensual, series_del_periodo, tabla_meses_por_anio)


@pytest.fixture(scope="module")
def series():
    return series_del_periodo(cargar_cierres("NTGY"), "2016-01-01", "2018-12-31")


def test_dias_y_nulos_como_en_el_notebook(series):
    cotizacion, natural, relleno = series
    assert len(cotizacion) == 767
    assert len(natural) == 1093
    assert natural.isna().sum() == 326
    assert relleno.isna().sum() == 0
    assert str(natural.index[0].date()) == "2016-01-04"
    assert str(natural.index[-1].date()) == "2018-12-31"


def test_fin_de_semana_rellenado_con_el_viernes(series):
    _, natural, relleno = series
    tabla = antes_y_despues(natural, relleno)
    assert list(tabla.index) == ["27/12/2018", "28/12/2018", "29/12/2018", "30/12/2018", "31/12/2018"]
    assert list(tabla["Día"]) == ["Jueves", "Viernes", "Sábado", "Domingo", "Lunes"]
    assert tabla["Antes (con huecos)"].isna().tolist() == [False, False, True, True, False]
    viernes, sabado, domingo = (relleno.loc[d] for d in ("2018-12-28", "2018-12-29", "2018-12-30"))
    assert round(viernes, 4) == 21.5012
    assert sabado == viernes and domingo == viernes


def test_medias_mensuales_y_extremos_de_2018(series):
    _, _, relleno = series
    medias = media_mensual(relleno)
    assert len(medias) == 36
    (mes_max, valor_max), (mes_min, valor_min) = extremos_del_anio(medias, 2018)
    assert (mes_max, round(valor_max, 4)) == ("Septiembre", 22.9435)
    assert (mes_min, round(valor_min, 4)) == ("Febrero", 17.3422)
    tabla = tabla_meses_por_anio(medias)
    assert list(tabla.columns) == [2016, 2017, 2018]
    assert round(tabla.loc["Enero", 2016], 4) == 14.9061


def test_huecos_y_festivos(series):
    _, natural, _ = series
    por_dia = huecos_por_dia_semana(natural)
    assert por_dia.to_dict() == {"Lunes": 7, "Martes": 3, "Miércoles": 1, "Viernes": 3, "Sábado": 156, "Domingo": 156}
    lista = festivos(natural)
    assert len(lista) == 14
    assert lista[0].strftime("%d/%m/%Y") == "25/03/2016"


def test_comparacion_sin_relleno(series):
    cotizacion, _, relleno = series
    comparacion = comparar_sin_relleno(cotizacion, media_mensual(relleno), 2018)
    assert round(comparacion.loc["Febrero", "Solo días con cotización"], 4) == 17.3176
    assert round(comparacion.loc["Febrero", "Diferencia"], 4) == 0.0246


def test_rellena_tambien_los_nulos_del_csv():
    """REE tiene dos cierres vacíos en el CSV (agosto y septiembre de 2005): el forward fill también los cubre."""
    cotizacion, natural, relleno = series_del_periodo(cargar_cierres("REE"), "2005-07-01", "2005-12-31")
    assert cotizacion.isna().sum() == 2
    assert relleno.isna().sum() == 0
