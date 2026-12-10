"""Referencia de finanzas_utils: una ficha por función, al estilo de una documentación de API."""

import inspect

import streamlit as st

from componentes import firma, mostrar_codigo, titulo
from logica.entrega import fu
from probar import probar_categoria, probar_retorno, probar_volatilidad

# Cada función con su formulario «Probar» (el mismo que en la página del Ejercicio 1)
FUNCIONES = [
    (fu.calcular_retorno, probar_retorno),
    (fu.calcular_volatilidad, probar_volatilidad),
    (fu.categorizar_volatilidad, probar_categoria),
]

titulo("Referencia de finanzas_utils")
st.markdown(
    "Las funciones del módulo `entrega/finanzas_utils.py` (Ejercicio 1). "
    "La documentación y el código se leen directamente del fichero con `inspect`, "
    "así que siempre coinciden con lo que se entrega."
)

for funcion, probar in FUNCIONES:
    with st.container(border=True):
        st.markdown(f"### `{firma(funcion)}`")
        documentacion = inspect.getdoc(funcion)
        # La descripción es lo que va antes de la sección «Parámetros» del docstring
        st.markdown(documentacion.split("\nParámetros")[0])
        with st.expander("Documentación completa", icon=":material/description:"):
            st.code(documentacion, language=None)
        with st.expander("Código fuente", icon=":material/code:"):
            mostrar_codigo(funcion)
        with st.expander("Probar", icon=":material/play_arrow:"):
            probar(f"ref_{funcion.__name__}")
