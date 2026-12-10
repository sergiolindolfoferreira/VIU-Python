"""El Ejercicio 1 de la app da los mismos números que entrega/ejercicio1.ipynb."""

import pytest

from logica.ejercicio1 import (
    ejecutar_llamadas_enunciado,
    leer_precios,
    pasos_volatilidad,
    resumen_volatilidad,
)
from logica.entrega import fu

# Resultados mostrados en el notebook del Ejercicio 1
ESPERADOS = {
    "calcular_retorno(110, 100)": "10.0",
    "calcular_retorno(45.5, 52)": "-12.5",
    "calcular_retorno(7.35, 6.30)": "16.6667",
    "calcular_retorno(10, 0)": "ValueError: El precio inicial debe ser mayor que 0 (se recibió 0).",
    "calcular_volatilidad([100, 102, 99, 103, 101])": "3.2869",
    "calcular_volatilidad([50, 50, 50, 50])": "0.0",
    "categorizar_volatilidad(0.99)": "Baja",
    "categorizar_volatilidad(1.0)": "Media",
    "categorizar_volatilidad(2.0)": "Media",
    "categorizar_volatilidad(2.01)": "Alta",
}


def test_llamadas_del_enunciado_coinciden_con_el_notebook():
    tabla = ejecutar_llamadas_enunciado()
    assert dict(zip(tabla["Llamada"], tabla["Resultado"])) == ESPERADOS
    assert tabla["Error"].sum() == 1  # solo calcular_retorno(10, 0)


def test_pasos_intermedios_coinciden_con_el_notebook():
    resumen = resumen_volatilidad([100, 102, 99, 103, 101])
    assert resumen["n"] == 4
    assert round(resumen["media"], 4) == 0.2894
    assert round(resumen["suma_cuadrados"], 4) == 32.4108
    assert round(resumen["varianza"], 4) == 10.8036
    assert round(resumen["desviacion_entre_n"], 4) == 2.8465  # np.std sin ddof, como en el notebook
    assert resumen["desviacion"] == pytest.approx(fu.calcular_volatilidad([100, 102, 99, 103, 101]))


def test_tabla_de_pasos_tiene_un_dia_sin_retorno():
    tabla = pasos_volatilidad([100, 102, 99])
    assert len(tabla) == 3
    assert tabla["Retorno (%)"].isna().sum() == 1
    assert round(tabla.loc["Día 2", "Retorno (%)"], 4) == 2.0


@pytest.mark.parametrize("texto, esperado", [
    ("100, 102, 99", [100.0, 102.0, 99.0]),
    ("100;102;99.5", [100.0, 102.0, 99.5]),
    ("  100 102\n99 ", [100.0, 102.0, 99.0]),
    ("", []),
])
def test_leer_precios(texto, esperado):
    assert leer_precios(texto) == esperado


def test_leer_precios_con_texto_no_numerico():
    with pytest.raises(ValueError, match="no es un número"):
        leer_precios("100, abc, 99")
