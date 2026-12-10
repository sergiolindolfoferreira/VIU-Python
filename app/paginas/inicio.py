"""Página de inicio: qué es la app y acceso a cada ejercicio."""

import streamlit as st

from catalogo import EJERCICIOS
from componentes import titulo
from logica.entrega import fu

titulo("Explorador del Trabajo Final")
st.markdown(
    "Una forma interactiva de recorrer el **Trabajo Final de Introducción a Python** (VIU). "
    "Los entregables evaluados están en la carpeta `entrega/` (notebooks, `finanzas_utils.py` y CSV); "
    "esta app es un **extra** para explorarlos."
)

funciones = [nombre for nombre in dir(fu) if nombre.startswith(("calcular_", "categorizar_"))]
with st.container(horizontal=True):
    st.metric("Ejercicios", len(EJERCICIOS), border=True)
    st.metric("Funciones en finanzas_utils", len(funciones), border=True)
    st.metric("Puntos por ejercicio", 2, border=True)

st.subheader("Cómo está pensada")
col1, col2, col3 = st.columns(3)
with col1, st.container(border=True, height="stretch"):
    st.markdown("**:material/tune: Parámetros del enunciado por defecto**")
    st.caption("Cada ejercicio arranca con los valores del enunciado. Se pueden cambiar y volver a ellos con un botón.")
with col2, st.container(border=True, height="stretch"):
    st.markdown("**:material/tab: Resultado, Código y Explicación**")
    st.caption("Cada página separa el resultado, el código que lo ha calculado y una explicación sencilla.")
with col3, st.container(border=True, height="stretch"):
    st.markdown("**:material/verified: El mismo código que la entrega**")
    st.caption("La app importa el mismo `finanzas_utils.py` de `entrega/`, y unas pruebas con pytest comprueban que da los mismos números.")

st.subheader("Ejercicios")
for inicio in range(0, len(EJERCICIOS), 3):
    columnas = st.columns(3)
    for columna, ejercicio in zip(columnas, EJERCICIOS[inicio:inicio + 3]):
        with columna, st.container(border=True, height="stretch"):
            st.markdown(f"#### {ejercicio['icono']} {ejercicio['numero']} · {ejercicio['titulo']}")
            st.caption(ejercicio["resumen"])
            if ejercicio["interactivo"]:
                st.badge("Interactivo", icon=":material/check_circle:", color="green")
            else:
                st.badge("En preparación", icon=":material/construction:", color="orange")
            st.page_link(f"paginas/ejercicio_{ejercicio['numero']}.py", label="Abrir",
                         icon=":material/arrow_forward:")
