"""Contexto del máster, la asignatura y el trabajo."""

import streamlit as st

from catalogo import EJERCICIOS
from componentes import titulo

titulo("Acerca del máster")

col1, col2 = st.columns(2)
with col1, st.container(border=True, height="stretch"):
    st.markdown("#### Máster")
    st.markdown(
        "[Máster de Formación Permanente en Inteligencia Artificial Aplicada a las Finanzas]"
        "(https://www.universidadviu.com/es/master-inteligencia-artificial-aplicada-finanzas), "
        "de la **VIU - Universidad Internacional de Valencia**."
    )
    st.caption("Máster propio online de 60 ECTS.")
with col2, st.container(border=True, height="stretch"):
    st.markdown("#### Asignatura")
    st.markdown("**Introducción a Python** · obligatoria · 6 ECTS.")
    st.caption("Sienta la base de programación del resto del máster: Python, NumPy y pandas aplicados a datos financieros.")

st.subheader("El Trabajo Final")
st.markdown(
    "Cinco ejercicios de 2 puntos cada uno. Los resultados se corrigen comparando los números "
    "obtenidos, con diferencias admitidas solo en el 4.º decimal."
)
st.dataframe(
    {
        "Ejercicio": [e["numero"] for e in EJERCICIOS],
        "Tema": [e["titulo"] for e in EJERCICIOS],
        "Datos": [e["datos"] for e in EJERCICIOS],
        "Notebook": [e["notebook"] for e in EJERCICIOS],
    },
    hide_index=True,
)

st.subheader("Estructura del repositorio")
st.markdown(
    "- **`entrega/`**: lo que se evalúa, tal como lo pide el enunciado. Es autónoma.\n"
    "- **`app/`**: este explorador, un extra que reutiliza `entrega/finanzas_utils.py`.\n"
    "- **`tests/`**: pruebas con pytest que comprueban que la app da los mismos números que los notebooks.\n"
    "- **`docs/referencia_curso.md`**: resumen de lo visto en las 12 clases."
)
