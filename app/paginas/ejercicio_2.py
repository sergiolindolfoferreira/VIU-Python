"""Página del Ejercicio 2: comparador de dos acciones con yfinance."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from componentes import (MORADO_VIU, NARANJA_VIU, barra_parametros, cabecera_ejercicio, iniciar_parametros,
                         mostrar_codigo, parametros_del_enunciado)
from logica import ejercicio2
from logica.ejercicio2 import MESES, analizar, base_100, cierres_del_mes, frases_comparativas, tabla_resumen
from logica.entrega import fu

VALORES_ENUNCIADO = {"ticker_a": "AAPL", "ticker_b": "MSFT", "anio": 2024, "mes": 12}
COLORES = [NARANJA_VIU, MORADO_VIU]


@st.cache_data(ttl=3600, show_spinner="Descargando cierres de Yahoo Finance…")
def descargar(ticker, anio):
    """Descarga con caché de una hora, para no repetir la misma descarga en cada cambio."""
    return ejercicio2.descargar_cierres(ticker, anio)


cabecera_ejercicio(2)
resultado, codigo, explicacion = st.tabs(
    [":material/check_circle: Resultado", ":material/code: Código", ":material/lightbulb: Explicación"]
)

# --- Resultado ----------------------------------------------------------------------------------
with resultado:
    iniciar_parametros("ej2", VALORES_ENUNCIADO)
    with st.container(border=True):
        barra_parametros("ej2", VALORES_ENUNCIADO)
        col1, col2, col3, col4 = st.columns(4)
        col1.text_input("Primer ticker", key="ej2_ticker_a", help="Por ejemplo AAPL, MSFT, SAN.MC…")
        col2.text_input("Segundo ticker", key="ej2_ticker_b")
        col3.number_input("Año", min_value=2000, max_value=2026, step=1, key="ej2_anio")
        col4.selectbox("Mes", options=list(range(1, 13)), format_func=lambda m: MESES[m - 1].capitalize(),
                       key="ej2_mes")

    ticker_a = st.session_state["ej2_ticker_a"].strip().upper()
    ticker_b = st.session_state["ej2_ticker_b"].strip().upper()
    anio, mes = int(st.session_state["ej2_anio"]), int(st.session_state["ej2_mes"])
    nombre_mes = f"{MESES[mes - 1]} de {anio}"

    datos = {}
    if not ticker_a or not ticker_b:
        st.info("Escribe los dos tickers para compararlos.", icon=":material/edit:")
    elif ticker_a == ticker_b:
        st.warning(f"{ticker_a} ya es el primer ticker. Escribe uno distinto.", icon=":material/warning:")
    else:
        for ticker in (ticker_a, ticker_b):
            try:
                cierres = descargar(ticker, anio)
            except Exception as error:  # sin conexión, Yahoo no responde, etc.
                st.error(f"No se ha podido conectar con Yahoo Finance para {ticker}: {error}", icon=":material/wifi_off:")
                continue
            if cierres is None:
                st.warning(f"yfinance no ha devuelto datos para '{ticker}' en {anio}. "
                           "Comprueba el ticker y vuelve a escribirlo.", icon=":material/warning:")
                continue
            try:
                datos[ticker] = (cierres, analizar(cierres, anio, mes))
            except ValueError as error:
                st.warning(str(error), icon=":material/warning:")

    if len(datos) == 2:
        (cierres_a, a), (cierres_b, b) = datos[ticker_a], datos[ticker_b]

        for columna, ticker, r in zip(st.columns(2), (ticker_a, ticker_b), (a, b)):
            with columna, st.container(border=True):
                st.markdown(f"#### {ticker}")
                st.caption(f"{r['sesiones_anio']} sesiones en {anio} · {r['sesiones_mes']} en {MESES[mes - 1]}")
                st.metric("Último precio (USD)", f"{r['ultimo_precio']:.4f}",
                          help=f"Cierre del {r['fecha_ultimo_precio']:%d/%m/%Y}, último día con cotización.")
                # Columna izquierda: el año; columna derecha: el mes
                m1, m2 = st.columns(2)
                m1.metric(f"Rendimiento {anio}", f"{r['rendimiento_anual']:.4f} %")
                m2.metric(f"Rendimiento {MESES[mes - 1]}", f"{r['rendimiento_mensual']:.4f} %")
                m1.metric(f"Volatilidad {anio}", f"{r['volatilidad_anual']:.4f} %", delta=r["categoria_anual"],
                          delta_color="off", delta_arrow="off")
                m2.metric(f"Volatilidad {MESES[mes - 1]}", f"{r['volatilidad_mensual']:.4f} %",
                          delta=r["categoria_mensual"], delta_color="off", delta_arrow="off")

        st.subheader("Comparación")
        st.markdown("\n".join(f"- {frase}" for frase in frases_comparativas(ticker_a, a, ticker_b, b, anio, mes)))

        juntos = pd.concat([cierres_a, cierres_b], axis=1).dropna()
        anual, mensual = st.columns([2, 1])
        for columna, serie, titulo in [
            (anual, base_100(juntos), f"Año {anio} en base 100"),
            (mensual, base_100(cierres_del_mes(juntos, anio, mes)), f"{nombre_mes.capitalize()} en base 100"),
        ]:
            figura = go.Figure()
            for color, ticker in zip(COLORES, serie.columns):
                figura.add_scatter(x=serie.index, y=serie[ticker], name=ticker, line_color=color,
                                   hovertemplate="%{x|%d/%m/%Y}: %{y:.2f}")
            figura.add_hline(y=100, line_dash="dash", line_color="#808080")
            if columna is anual:
                del_mes = cierres_del_mes(juntos, anio, mes)
                figura.add_vrect(x0=del_mes.index[0], x1=del_mes.index[-1], fillcolor="#808080", opacity=0.12,
                                 line_width=0, annotation_text=MESES[mes - 1], annotation_position="top left")
            figura.update_layout(title=titulo, yaxis_title="Base 100 (inicio = 100)", height=380,
                                 legend=dict(orientation="h", y=-0.15), margin=dict(t=50, b=10, l=10, r=10))
            columna.plotly_chart(figura)

        with st.expander("Tabla de resultados (4 decimales)", icon=":material/table:"):
            st.dataframe(tabla_resumen(ticker_a, a, ticker_b, b, anio, mes))

# --- Código -------------------------------------------------------------------------------------
with codigo:
    st.caption("Código de `app/logica/ejercicio2.py`, con las mismas definiciones que `entrega/ejercicio2.ipynb`; "
               "las funciones de cálculo son las de `entrega/finanzas_utils.py`.")
    for numero, funcion in enumerate([ejercicio2.descargar_cierres, ejercicio2.analizar,
                                      ejercicio2.frases_comparativas, ejercicio2.frase_mejor_rendimiento,
                                      ejercicio2.frase_mas_volatil]):
        with st.expander(f"`{funcion.__name__}`", expanded=numero < 2, icon=":material/function:"):
            mostrar_codigo(funcion)
    with st.expander("Funciones de `finanzas_utils` que se usan", icon=":material/menu_book:"):
        for funcion in (fu.calcular_retorno, fu.calcular_volatilidad, fu.categorizar_volatilidad):
            mostrar_codigo(funcion)

# --- Explicación --------------------------------------------------------------------------------
with explicacion:
    parametros_del_enunciado(2)
    st.markdown(
        "#### Qué se descarga\n"
        "- **Cierre sin ajustar** (`auto_adjust=False`, columna `Close`), como pide el enunciado. "
        "El cierre ajustado corrige los precios pasados por dividendos y *splits* y daría otros números.\n"
        "- **Del 1 de enero al 31 de diciembre, ambos incluidos.** En `yf.download` la fecha `end` **no** se "
        "incluye, por eso se pide hasta el 1 de enero del año siguiente.\n"
        "- Si yfinance no devuelve datos para un ticker, se avisa y hay que escribir otro, igual que en el "
        "notebook. Aquí, en lugar de `input()`, los tickers se escriben en las cajas de texto.\n\n"
        "#### Definiciones del enunciado\n"
        "| Concepto | Cómo se calcula |\n|---|---|\n"
        "| Último precio | Cierre del último día con cotización del año |\n"
        "| Rendimiento de un periodo | `calcular_retorno(último cierre, primer cierre)` del periodo |\n"
        "| Volatilidad de un periodo | `calcular_volatilidad(cierres del periodo)` y su categoría |\n\n"
        "#### Base 100\n"
        "Los dos precios están en escalas muy distintas (AAPL ~250 USD y MSFT ~420 USD en 2024). Dividiendo cada "
        "serie por su primer cierre y multiplicando por 100, las dos empiezan en 100 y se ve quién ha subido más: "
        "un valor de 135 significa un +35 % desde el inicio del periodo."
    )
    st.info("Con los parámetros del enunciado (AAPL, MSFT, 2024, diciembre) los números coinciden con los del "
            "notebook; las pruebas de `tests/test_ejercicio2.py` lo comprueban con datos guardados.",
            icon=":material/verified:")
