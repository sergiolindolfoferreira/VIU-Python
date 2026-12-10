"""
Explorador del Trabajo Final — Introducción a Python (VIU).

Punto de entrada de la app. Se arranca desde la raíz del repositorio con:

    streamlit run app/main.py

o con F5 en VS Code (configuración «Explorador del Trabajo Final»).
"""

from pathlib import Path

import streamlit as st

from catalogo import EJERCICIOS
from componentes import banda_superior

RECURSOS = Path(__file__).parent / "recursos"

st.set_page_config(
    page_title="Explorador del Trabajo Final",
    page_icon=str(RECURSOS / "icono.svg"),
    layout="wide",
)

paginas = {
    "General": [
        st.Page("paginas/inicio.py", title="Inicio", icon=":material/home:", default=True),
        st.Page("paginas/referencia.py", title="Referencia de finanzas_utils",
                icon=":material/menu_book:", url_path="referencia"),
    ],
    "Ejercicios": [
        st.Page(f"paginas/ejercicio_{e['numero']}.py", title=f"{e['numero']} · {e['titulo']}",
                icon=e["icono"], url_path=f"ejercicio-{e['numero']}")
        for e in EJERCICIOS
    ],
    "Información": [
        st.Page("paginas/acerca.py", title="Acerca del máster", icon=":material/school:",
                url_path="acerca"),
    ],
}

st.logo(str(RECURSOS / "logo.svg"), size="large", icon_image=str(RECURSOS / "icono.svg"))
banda_superior()

navegacion = st.navigation(paginas)
navegacion.run()
