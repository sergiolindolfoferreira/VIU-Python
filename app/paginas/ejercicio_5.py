"""Página del Ejercicio 5: web scraping de las tablas del S&P 500 en Wikipedia."""

from datetime import datetime

import plotly.graph_objects as go
import streamlit as st

from componentes import (MORADO_VIU, NARANJA_VIU, barra_parametros, cabecera_ejercicio, iniciar_parametros,
                         mostrar_codigo, parametros_del_enunciado)
from logica import ejercicio5
from logica.ejercicio5 import (URL_CAMBIOS, URL_COMPONENTES, cambios_por_anio, componentes_por_sector,
                               empresas_con_mas_apariciones, leer_csv_guardados, mas_antiguas)

VALORES_ENUNCIADO = {"fuente": "csv", "sector": "Todos", "top": 5}
FUENTES = {"csv": "CSV del notebook", "wikipedia": "Wikipedia en directo"}
GRIS = "#9E9E9E"


@st.cache_data(ttl=3600, show_spinner="Descargando las dos páginas de Wikipedia…")
def descargar_de_wikipedia():
    html_componentes = ejercicio5.descargar_html(URL_COMPONENTES)
    html_cambios = ejercicio5.descargar_html(URL_CAMBIOS)
    componentes, cambios = ejercicio5.leer_tablas(html_componentes, html_cambios)
    return componentes, cambios, datetime.now()


@st.cache_data
def cargar_csv():
    return leer_csv_guardados()


def descarga_csv(tabla, nombre, etiqueta):
    st.download_button(etiqueta, tabla.to_csv(index=False).encode("utf-8"), file_name=nombre, mime="text/csv",
                       icon=":material/download:", type="tertiary")


cabecera_ejercicio(5)
resultado, codigo, explicacion = st.tabs(
    [":material/check_circle: Resultado", ":material/code: Código", ":material/lightbulb: Explicación"]
)

# --- Resultado ----------------------------------------------------------------------------------
with resultado:
    iniciar_parametros("ej5", VALORES_ENUNCIADO)

    # Los datos se cargan antes de dibujar los selectores porque la lista de sectores sale de ellos
    error = None
    if st.session_state["ej5_fuente"] == "wikipedia":
        try:
            componentes, cambios, momento = descargar_de_wikipedia()
            origen = f"Descargado de Wikipedia el {momento:%d/%m/%Y a las %H:%M} (se guarda una hora en caché)."
        except Exception as e:  # sin conexión, 403, tabla cambiada...
            error = e
            componentes, cambios = cargar_csv()
            origen = "No se ha podido descargar: se muestran los CSV guardados por el notebook."
    else:
        componentes, cambios = cargar_csv()
        origen = "CSV guardados por el notebook en `entrega/` (los mismos datos que su salida)."

    sectores = ["Todos"] + sorted(componentes["GICS Sector"].dropna().unique())
    if st.session_state["ej5_sector"] not in sectores:
        st.session_state["ej5_sector"] = "Todos"

    with st.container(border=True):
        barra_parametros("ej5", VALORES_ENUNCIADO)
        c1, c2, c3 = st.columns([2, 1, 1])
        c1.segmented_control("Datos", options=list(FUENTES), format_func=FUENTES.get, key="ej5_fuente",
                             required=True, help="«CSV del notebook» funciona sin conexión y da los resultados de "
                                                 "la entrega; «Wikipedia en directo» repite el scraping ahora.")
        c2.selectbox("Sector GICS", options=sectores, key="ej5_sector",
                     help="Filtra la tabla de empresas más antiguas y la de componentes.")
        c3.number_input("Más antiguas a mostrar", min_value=1, max_value=50, step=1, key="ej5_top")

    if error:
        st.error(f"{error}", icon=":material/cloud_off:")
    st.caption(origen)

    sector, top = st.session_state["ej5_sector"], int(st.session_state["ej5_top"])
    del_sector = componentes if sector == "Todos" else componentes[componentes["GICS Sector"] == sector]
    antiguas = mas_antiguas(componentes, 1)
    salidas = empresas_con_mas_apariciones(cambios, "Removed Security")
    entradas = empresas_con_mas_apariciones(cambios, "Added Security")

    # Las respuestas del enunciado (siempre sobre todo el índice)
    with st.container(horizontal=True):
        st.metric("Componentes", f"{componentes.shape[0]} × {componentes.shape[1]}", border=True,
                  help="Filas × columnas de la tabla «constituents».")
        st.metric("Cambios", f"{cambios.shape[0]} × {cambios.shape[1]}", border=True,
                  help="Filas × columnas de la tabla «changes».")
        st.metric("Empresa más antigua", ", ".join(antiguas["Security"]),
                  delta=f"Fundada en {antiguas['Año más antiguo'].iloc[0]}", delta_color="off", delta_arrow="off",
                  border=True)

    col1, col2 = st.columns(2)
    with col1.container(border=True, height="stretch"):
        st.markdown(f"**Más veces fuera del índice:** {len(salidas)} empresas, {salidas['Veces'].iloc[0]} salidas cada una")
        st.dataframe(salidas, hide_index=True)
    with col2.container(border=True, height="stretch"):
        st.markdown(f"**Más veces dentro del índice:** {len(entradas)} empresas, "
                    f"{entradas['Veces'].iloc[0]} entradas cada una")
        st.dataframe(entradas, hide_index=True)

    # Empresas más antiguas (con el filtro de sector)
    st.subheader("Empresas más antiguas" + ("" if sector == "Todos" else f" · {sector}"))
    tabla_antiguas = mas_antiguas(del_sector, top)
    st.dataframe(tabla_antiguas, hide_index=True)
    st.caption("«Año más antiguo» es el menor año de la celda «Founded»: en «2007 (1784)» la fecha entre "
               "paréntesis es la fundación original. Si hay empates en el último puesto, salen todas.")

    # Gráficos
    st.subheader("Componentes por sector")
    por_sector = componentes_por_sector(componentes)
    colores = [NARANJA_VIU if s == sector else (MORADO_VIU if sector == "Todos" else GRIS) for s in por_sector.index]
    barras = go.Figure(go.Bar(x=por_sector.values, y=por_sector.index, orientation="h", marker_color=colores,
                              text=por_sector.values, textposition="outside",
                              hovertemplate="%{y}: %{x} empresas<extra></extra>"))
    barras.update_layout(xaxis_title="Número de empresas", height=440, margin=dict(t=10, b=10, l=170, r=30),
                         yaxis=dict(automargin=False))
    st.plotly_chart(barras)

    st.subheader("Cambios por año")
    por_anio = cambios_por_anio(cambios)
    figura = go.Figure()
    figura.add_bar(x=por_anio.index, y=por_anio["Entradas"], name="Entradas", marker_color=NARANJA_VIU)
    figura.add_bar(x=por_anio.index, y=por_anio["Salidas"], name="Salidas", marker_color=MORADO_VIU)
    figura.update_layout(barmode="group", xaxis_title="Año", yaxis_title="Número de empresas", height=420,
                         hovermode="x unified", legend=dict(orientation="h", y=1.08, x=0),
                         margin=dict(t=30, b=10, l=10, r=10))
    st.plotly_chart(figura)
    st.caption(f"Años con datos: {por_anio.index.min()}–{por_anio.index.max()}. Antes de 2007 la tabla de "
               "Wikipedia recoge pocos cambios: los años antiguos no están completos.")

    # Las tablas completas, con descarga
    with st.expander(f"Tabla de componentes ({len(del_sector)} empresas)", icon=":material/table:"):
        st.dataframe(del_sector, hide_index=True)
        descarga_csv(del_sector, "sp500_componentes.csv", "Descargar como CSV")
    with st.expander(f"Tabla de cambios ({len(cambios)} filas)", icon=":material/table:"):
        buscar = st.text_input("Buscar empresa o ticker", key="ej5_buscar", placeholder="Por ejemplo, DuPont")
        filtrada = cambios
        if buscar.strip():
            columnas = ["Added Ticker", "Added Security", "Removed Ticker", "Removed Security"]
            coincide = cambios[columnas].apply(
                lambda col: col.astype(str).str.contains(buscar.strip(), case=False, regex=False)).any(axis=1)
            filtrada = cambios[coincide]
            st.caption(f"{len(filtrada)} filas contienen «{buscar.strip()}».")
        st.dataframe(filtrada, hide_index=True)
        descarga_csv(filtrada, "sp500_cambios.csv", "Descargar como CSV")

# --- Código -------------------------------------------------------------------------------------
with codigo:
    st.caption("Código de `app/logica/ejercicio5.py`, con el mismo método que `entrega/ejercicio5.ipynb`.")
    funciones = [ejercicio5.descargar_html, ejercicio5.leer_tablas, ejercicio5.aplanar_columnas,
                 ejercicio5.anio_mas_antiguo, ejercicio5.empresas_con_mas_apariciones, ejercicio5.mas_antiguas,
                 ejercicio5.componentes_por_sector, ejercicio5.cambios_por_anio]
    for numero, funcion in enumerate(funciones):
        with st.expander(f"`{funcion.__name__}`", expanded=numero < 2, icon=":material/function:"):
            mostrar_codigo(funcion)

# --- Explicación --------------------------------------------------------------------------------
with explicacion:
    parametros_del_enunciado(5)
    st.markdown(
        "#### Descargar la página\n"
        "`requests.get` pide la página a Wikipedia. Con el User-Agent por defecto de requests "
        "(`python-requests/…`) Wikipedia responde **403 Forbidden**, así que nos identificamos con uno propio:\n\n"
        f"`{ejercicio5.CABECERAS['User-Agent']}`\n\n"
        "Se comprueba el código de estado: si no es **200**, se para con un error claro en vez de seguir con una "
        "página vacía.\n\n"
        "#### Leer las tablas\n"
        "`pd.read_html` convierte cada `<table>` del HTML en un DataFrame. Con `attrs={\"id\": ...}` se elige "
        "exactamente la tabla que pide el enunciado: **constituents** (componentes) y **changes** (cambios). "
        "La de cambios tiene una cabecera de **dos filas** (*Added → Ticker, Security*), que se une en una: "
        "`Added Ticker`, `Added Security`…\n\n"
        "#### Las preguntas del enunciado\n"
        "| Pregunta | Cómo |\n|---|---|\n"
        "| Empresa más antigua | El menor año de la columna *Founded* (hay celdas como «2007 (1784)») |\n"
        "| Más veces fuera / dentro | `value_counts()` de *Removed Security* / *Added Security*, con empates |\n\n"
        "#### CSV o descarga en directo\n"
        "Por defecto la página usa los CSV que guardó el notebook, para que los resultados sean los de la "
        "entrega y funcione sin conexión. Con «Wikipedia en directo» se repite el scraping: si las "
        "tablas han cambiado desde entonces, los números pueden ser distintos."
    )
