"""Página del Ejercicio 4: serie temporal con días naturales, forward fill y medias mensuales."""

from datetime import date

import plotly.graph_objects as go
import streamlit as st

from componentes import (MORADO_VIU, NARANJA_VIU, ajustar_fechas_al_rango, aviso_fechas_ajustadas, barra_parametros,
                         cabecera_ejercicio, parametros_del_enunciado, iniciar_parametros, mostrar_codigo)
from logica import ejercicio3, ejercicio4
from logica.ejercicio3 import ACTIVOS
from logica.ejercicio4 import (MESES, antes_y_despues, comparar_sin_relleno, extremos_del_anio, festivos,
                               huecos_por_dia_semana, media_mensual, series_del_periodo, tabla_meses_por_anio)

VALORES_ENUNCIADO = {"activo": "NTGY", "inicio": date(2016, 1, 1), "fin": date(2018, 12, 31), "anio": 2018}
GRIS = "#9E9E9E"


@st.cache_data
def cargar(ticker):
    return ejercicio3.cargar_cierres(ticker)


def cuatro(valor):
    """Texto con 4 decimales, solo para mostrar; los huecos (NaN) se ven como «—»."""
    return "—" if valor != valor else f"{valor:.4f}"


cabecera_ejercicio(4)
resultado, codigo, explicacion = st.tabs(
    [":material/check_circle: Resultado", ":material/code: Código", ":material/lightbulb: Explicación"]
)

# --- Resultado ----------------------------------------------------------------------------------
with resultado:
    iniciar_parametros("ej4", VALORES_ENUNCIADO)
    cierres = cargar(st.session_state["ej4_activo"])
    primera, ultima = cierres.index[0].date(), cierres.index[-1].date()
    fechas_ajustadas = ajustar_fechas_al_rango(("ej4_inicio", "ej4_fin"), primera, ultima)

    # Solo se pueden analizar los años con alguna cotización dentro del periodo (el 01/01/2019, por
    # ejemplo, no tiene). Si el año elegido deja de estar disponible, se toma el último que lo esté.
    # Con un periodo sin cotizaciones (o con «Desde» posterior a «Hasta») no hay años: el selector
    # queda desactivado y más abajo se avisa del problema, sin perder los selectores de fecha.
    con_datos = cierres.loc[str(st.session_state["ej4_inicio"]):str(st.session_state["ej4_fin"])].dropna()
    anios = sorted(set(con_datos.index.year))
    if anios and st.session_state["ej4_anio"] not in anios:
        st.session_state["ej4_anio"] = anios[-1]

    with st.container(border=True):
        barra_parametros("ej4", VALORES_ENUNCIADO)
        c1, c2, c3, c4 = st.columns(4)
        c1.selectbox("Activo", options=list(ACTIVOS), format_func=lambda t: f"{t} · {ACTIVOS[t]}", key="ej4_activo")
        c2.date_input("Desde", min_value=primera, max_value=ultima, format="DD/MM/YYYY", key="ej4_inicio")
        c3.date_input("Hasta", min_value=primera, max_value=ultima, format="DD/MM/YYYY", key="ej4_fin")
        c4.selectbox("Año analizado", options=anios or [st.session_state["ej4_anio"]], key="ej4_anio",
                     disabled=not anios,
                     help="Año del que se buscan los meses con mayor y menor precio medio "
                          "(solo años con cotizaciones en el periodo).")

    activo = st.session_state["ej4_activo"]
    aviso_fechas_ajustadas(activo, primera, ultima, fechas_ajustadas)
    inicio, fin, anio = st.session_state["ej4_inicio"], st.session_state["ej4_fin"], st.session_state["ej4_anio"]

    if inicio >= fin:
        st.warning("La fecha «Desde» tiene que ser anterior a «Hasta».", icon=":material/warning:")
    elif cierres.loc[str(inicio):str(fin)].dropna().empty:
        st.warning("No hay cotizaciones en ese periodo.", icon=":material/warning:")
    else:
        cotizacion, natural, relleno = series_del_periodo(cierres, str(inicio), str(fin))
        medias = media_mensual(relleno)

        # 1–3. Días con cotización, días naturales y huecos
        st.subheader("Del calendario de la bolsa al calendario natural")
        with st.container(horizontal=True):
            st.metric("Días con cotización", len(cotizacion), border=True,
                      help=f"Del {natural.index[0]:%d/%m/%Y} al {natural.index[-1]:%d/%m/%Y}.")
            st.metric("Días naturales", len(natural), border=True)
            st.metric("Nulos generados", int(natural.isna().sum()), border=True,
                      help="Días naturales sin cotización: fines de semana, festivos y cierres vacíos del CSV.")
            st.metric("Nulos tras el forward fill", int(relleno.isna().sum()), border=True)

        if cotizacion.isna().any():
            st.info(f"El CSV de {activo} tiene {int(cotizacion.isna().sum())} cierres vacíos en este periodo; "
                    "también se rellenan con el forward fill.", icon=":material/info:")

        col1, col2 = st.columns([3, 2])
        with col1:
            st.markdown(f"**Últimos días del periodo**, antes y después del forward fill:")
            ultimos = antes_y_despues(natural, relleno)
            columnas = ["Antes (con huecos)", "Después (forward fill)"]
            ultimos[columnas] = ultimos[columnas].map(cuatro)
            st.dataframe(ultimos)
        with col2:
            st.markdown("**Huecos por día de la semana:**")
            por_dia = huecos_por_dia_semana(natural)
            st.dataframe(por_dia.to_frame("Huecos"))

        lista_festivos = festivos(natural)
        with st.expander(f"Huecos entre semana (festivos y cierres vacíos): {len(lista_festivos)}",
                         icon=":material/event_busy:"):
            st.write(", ".join(f.strftime("%d/%m/%Y") for f in lista_festivos) or "Ninguno.")

        # 4. Medias mensuales
        st.subheader("Precio medio de cierre de cada mes")
        tabla = tabla_meses_por_anio(medias)
        st.dataframe(tabla.map(cuatro))

        # 5. Meses con mayor y menor media del año analizado
        (mes_max, valor_max), (mes_min, valor_min) = extremos_del_anio(medias, anio)
        st.subheader(f"{anio}: meses con mayor y menor precio medio")
        m1, m2 = st.columns(2)
        m1.metric("Mayor precio medio", mes_max, delta=f"{valor_max:.4f} EUR", delta_color="off",
                  delta_arrow="off", border=True)
        m2.metric("Menor precio medio", mes_min, delta=f"{valor_min:.4f} EUR", delta_color="off",
                  delta_arrow="off", border=True)

        del_anio = medias.loc[str(anio)]
        nombres = [MESES[f.month - 1] for f in del_anio.index]
        colores = [NARANJA_VIU if n == mes_max else MORADO_VIU if n == mes_min else GRIS for n in nombres]
        barras = go.Figure(go.Bar(x=nombres, y=del_anio.values, marker_color=colores,
                                  text=[f"{v:.2f}" for v in del_anio.values], textposition="outside",
                                  hovertemplate="%{x}: %{y:.4f} EUR<extra></extra>"))
        barras.update_layout(title=f"{activo} · {ACTIVOS[activo]}: precio medio de cierre mensual en {anio}",
                             xaxis_title=f"Mes de {anio}", yaxis_title="Precio medio de cierre (EUR)",
                             yaxis_range=[0, del_anio.max() * 1.12], height=430, margin=dict(t=50, b=10, l=10, r=10))
        st.plotly_chart(barras)
        st.caption(f"Naranja: mes con mayor media ({mes_max}). Morado: mes con menor media ({mes_min}).")

        # Serie completa: cierre diario rellenado, media mensual y cierre de fin de mes
        st.subheader("La serie completa")
        fin_de_mes = relleno.resample("ME").last()
        serie = go.Figure()
        serie.add_scatter(x=relleno.index, y=relleno, name="Cierre diario (con forward fill)",
                          line=dict(color=GRIS, width=1))
        serie.add_scatter(x=medias.index, y=medias, name="Media mensual", mode="lines+markers",
                          line=dict(color=NARANJA_VIU, width=2), marker=dict(size=5))
        serie.add_scatter(x=fin_de_mes.index, y=fin_de_mes, name="Cierre de fin de mes",
                          line=dict(color=MORADO_VIU, width=1.5, dash="dash"))
        serie.update_layout(title=f"{activo}: cierre diario, media mensual y cierre de fin de mes",
                            xaxis_title="Fecha", yaxis_title="Precio de cierre (EUR)", height=480,
                            hovermode="x unified", legend=dict(orientation="h", y=-0.18, x=0),
                            margin=dict(t=50, b=10, l=10, r=10))
        st.plotly_chart(serie)

        with st.expander(f"¿Y sin forward fill? Medias de {anio} solo con días de cotización",
                         icon=":material/compare_arrows:"):
            comparacion = comparar_sin_relleno(cotizacion, medias, anio)
            st.dataframe(comparacion.map(cuatro))
            st.caption(f"Mayor diferencia absoluta: {comparacion['Diferencia'].abs().max():.4f} EUR.")

# --- Código -------------------------------------------------------------------------------------
with codigo:
    st.caption("Código de `app/logica/ejercicio4.py`, con el mismo método que `entrega/ejercicio4.ipynb`.")
    funciones = [ejercicio4.series_del_periodo, ejercicio4.media_mensual, ejercicio4.extremos_del_anio,
                 ejercicio4.antes_y_despues, ejercicio4.tabla_meses_por_anio, ejercicio4.huecos_por_dia_semana,
                 ejercicio4.festivos, ejercicio4.comparar_sin_relleno]
    for numero, funcion in enumerate(funciones):
        with st.expander(f"`{funcion.__name__}`", expanded=numero < 3, icon=":material/function:"):
            mostrar_codigo(funcion)

# --- Explicación --------------------------------------------------------------------------------
with explicacion:
    parametros_del_enunciado(4)
    st.markdown(
        "#### Calendario de la bolsa y calendario natural\n"
        "El CSV solo tiene los días en los que hubo cotización. Con `pd.date_range(..., freq=\"D\")` se crea "
        "un día por cada fecha entre el primer y el último día con datos, y con `reindex` se coloca la serie "
        "sobre ese calendario: los días que no estaban (fines de semana y festivos) quedan como **nulos**.\n\n"
        "Con el enunciado (NTGY, 2016–2018) hay **767** días con cotización y **1093** días naturales, así que "
        "se generan **326** nulos: 312 sábados y domingos y 14 festivos entre semana.\n\n"
        "#### Forward fill\n"
        "`ffill()` rellena cada hueco con el **último cierre conocido**. Es lo razonable en bolsa: si el "
        "mercado está cerrado, el precio no cambia. Por eso el sábado 29 y el domingo 30 de diciembre de 2018 "
        "tienen el mismo cierre que el viernes 28 (21.5012).\n\n"
        "#### Media mensual\n"
        "`resample(\"ME\")` agrupa los días por mes (la etiqueta es el último día del mes) y `.mean()` calcula "
        "la media. Como la serie está rellenada, los fines de semana cuentan con el precio del viernes: la "
        "media cambia un poco respecto a usar solo los días de cotización (se ve en el desplegable "
        "«¿Y sin forward fill?»), pero en 2018 los meses con mayor y menor media son los mismos.\n\n"
        "| Paso | Código |\n|---|---|\n"
        "| Calendario natural | `serie.reindex(pd.date_range(inicio, fin, freq=\"D\"))` |\n"
        "| Rellenar huecos | `serie.ffill()` |\n"
        "| Media de cada mes | `serie.resample(\"ME\").mean()` |\n"
        "| Mes con mayor / menor media | `idxmax()` / `idxmin()` |"
    )
