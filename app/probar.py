"""
Formularios «Probar» de las funciones de finanzas_utils.

Se usan en la página del Ejercicio 1 y en la Referencia. Cada formulario
arranca con los valores del enunciado y llama a la función real de entrega/.
"""

import plotly.graph_objects as go
import streamlit as st

from componentes import MORADO_VIU, NARANJA_VIU, barra_parametros, iniciar_parametros
from logica.ejercicio1 import leer_precios, pasos_volatilidad
from logica.entrega import fu

COLORES_CATEGORIA = {"Baja": "#079464", "Media": NARANJA_VIU, "Alta": "#C0392B"}
COLOR_BADGE = {"Baja": "green", "Media": "orange", "Alta": "red"}


def _numero(x):
    """Escribe un número sin ceros sobrantes: 110.0 -> 110, 7.35 -> 7.35."""
    return f"{x:g}"


def probar_retorno(grupo):
    valores = {"precio_final": 110.0, "precio_inicial": 100.0}
    iniciar_parametros(grupo, valores)
    barra_parametros(grupo, valores)

    col1, col2 = st.columns(2)
    precio_final = col1.number_input("precio_final", step=0.01, format="%.2f", key=f"{grupo}_precio_final")
    precio_inicial = col2.number_input("precio_inicial", step=0.01, format="%.2f", key=f"{grupo}_precio_inicial")

    st.code(f"fu.calcular_retorno({_numero(precio_final)}, {_numero(precio_inicial)})", language="python")
    try:
        retorno = fu.calcular_retorno(precio_final, precio_inicial)
    except ValueError as error:
        st.error(f"ValueError: {error}", icon=":material/error:")
        return
    st.metric("Retorno", f"{retorno:.4f} %", delta=f"{precio_final - precio_inicial:+.2f} de precio",
              border=True)


def probar_volatilidad(grupo):
    valores = {"precios": "100, 102, 99, 103, 101"}
    iniciar_parametros(grupo, valores)
    barra_parametros(grupo, valores)

    texto = st.text_input("precios (separados por comas)", key=f"{grupo}_precios",
                          help="Precios de cierre del más antiguo al más reciente. Decimales con punto.")
    try:
        precios = leer_precios(texto)
        st.code(f"fu.calcular_volatilidad({[_numero(p) for p in precios]})".replace("'", ""), language="python")
        volatilidad = fu.calcular_volatilidad(precios)
    except ValueError as error:
        st.error(f"ValueError: {error}", icon=":material/error:")
        return

    categoria = fu.categorizar_volatilidad(volatilidad)
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Volatilidad diaria", f"{volatilidad:.4f} %", border=True)
        st.badge(f"Categoría: {categoria}", color=COLOR_BADGE[categoria])
    with col2:
        tabla = pasos_volatilidad(precios).dropna(subset=["Retorno (%)"])
        retornos = tabla["Retorno (%)"]
        figura = go.Figure(go.Bar(
            x=tabla.index, y=retornos,
            marker_color=[NARANJA_VIU if r >= 0 else MORADO_VIU for r in retornos],
            text=[f"{r:.2f} %" for r in retornos], textposition="outside",
        ))
        figura.add_hline(y=retornos.mean(), line_dash="dash", line_color="#808080",
                         annotation_text=f"media {retornos.mean():.4f} %")
        figura.update_layout(title="Retornos diarios", yaxis_title="Retorno (%)", height=300,
                             margin=dict(t=40, b=10, l=10, r=10), showlegend=False)
        st.plotly_chart(figura)


def probar_categoria(grupo):
    valores = {"volatilidad": 0.99}
    iniciar_parametros(grupo, valores)
    barra_parametros(grupo, valores)

    volatilidad = st.number_input("volatilidad (en %)", min_value=0.0, step=0.01, format="%.2f",
                                  key=f"{grupo}_volatilidad")
    st.code(f"fu.categorizar_volatilidad({_numero(volatilidad)})", language="python")
    categoria = fu.categorizar_volatilidad(volatilidad)

    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Categoría", categoria, border=True)
    with col2:
        tope = max(3.0, volatilidad * 1.2)
        figura = go.Figure()
        for nombre, desde, hasta in [("Baja", 0, 1), ("Media", 1, 2), ("Alta", 2, tope)]:
            figura.add_vrect(x0=desde, x1=hasta, fillcolor=COLORES_CATEGORIA[nombre], opacity=0.25,
                             line_width=0, annotation_text=nombre, annotation_position="top left")
        figura.add_vline(x=volatilidad, line_color="#333333", line_width=3,
                         annotation_text=f"{volatilidad:g} %", annotation_position="bottom right")
        figura.update_layout(title="Dónde cae la volatilidad", xaxis_title="Volatilidad diaria (%)",
                             xaxis_range=[0, tope], yaxis_visible=False, height=200,
                             margin=dict(t=40, b=10, l=10, r=10))
        st.plotly_chart(figura)
        st.caption("Baja: < 1 · Media: entre 1 y 2 (ambos incluidos) · Alta: > 2")
