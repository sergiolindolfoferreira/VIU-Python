"""Página del Ejercicio 3: medias móviles y cruces (Golden / Death Cross)."""

from datetime import date

import plotly.graph_objects as go
import streamlit as st

from componentes import MORADO_VIU, NARANJA_VIU, barra_parametros, cabecera_ejercicio, iniciar_parametros, mostrar_codigo
from logica import ejercicio3
from logica.ejercicio3 import ACTIVOS, detectar_cruces, medias_moviles, tramos, variacion_tras_cruces

VALORES_ENUNCIADO = {"activo": "SAN", "inicio": date(2014, 1, 1), "fin": date(2018, 12, 31), "corta": 50, "larga": 200}
VERDE, ROJO = "#079464", "#C0392B"


@st.cache_data
def cargar(ticker):
    return ejercicio3.cargar_cierres(ticker)


cabecera_ejercicio(3)
resultado, codigo, explicacion = st.tabs(
    [":material/check_circle: Resultado", ":material/code: Código", ":material/lightbulb: Explicación"]
)

# --- Resultado ----------------------------------------------------------------------------------
with resultado:
    iniciar_parametros("ej3", VALORES_ENUNCIADO)
    cierres = cargar(st.session_state["ej3_activo"])
    primera, ultima = cierres.index[0].date(), cierres.index[-1].date()
    # Al cambiar de activo, las fechas elegidas pueden quedar fuera de sus datos (REE empieza
    # el 01/07/2005): se llevan al día más cercano con datos antes de dibujar los selectores.
    fechas_ajustadas = []
    for clave in ("ej3_inicio", "ej3_fin"):
        elegida = st.session_state[clave]
        ajustada = min(max(elegida, primera), ultima)
        if ajustada != elegida:
            st.session_state[clave] = ajustada
            fechas_ajustadas.append(f"{elegida:%d/%m/%Y} → {ajustada:%d/%m/%Y}")
    with st.container(border=True):
        barra_parametros("ej3", VALORES_ENUNCIADO)
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.selectbox("Activo", options=list(ACTIVOS), format_func=lambda t: f"{t} · {ACTIVOS[t]}", key="ej3_activo")
        c2.date_input("Desde", min_value=primera, max_value=ultima,
                      format="DD/MM/YYYY", key="ej3_inicio")
        c3.date_input("Hasta", min_value=primera, max_value=ultima,
                      format="DD/MM/YYYY", key="ej3_fin")
        c4.number_input("Media corta (sesiones)", min_value=2, max_value=400, step=1, key="ej3_corta")
        c5.number_input("Media larga (sesiones)", min_value=3, max_value=600, step=1, key="ej3_larga")

    activo = st.session_state["ej3_activo"]
    if fechas_ajustadas:
        st.info(f"{activo} tiene datos del {primera:%d/%m/%Y} al {ultima:%d/%m/%Y}; se han ajustado las fechas: "
                + ", ".join(fechas_ajustadas) + ".", icon=":material/info:")
    inicio, fin = st.session_state["ej3_inicio"], st.session_state["ej3_fin"]
    corta, larga = int(st.session_state["ej3_corta"]), int(st.session_state["ej3_larga"])
    sma_c, sma_l = f"SMA{corta}", f"SMA{larga}"

    if inicio >= fin:
        st.warning("La fecha «Desde» tiene que ser anterior a «Hasta».", icon=":material/warning:")
    elif corta >= larga:
        st.warning("La media corta tiene que tener menos sesiones que la larga.", icon=":material/warning:")
    else:
        tabla = medias_moviles(cierres, str(inicio), str(fin), corta, larga)
        cruces = detectar_cruces(tabla, corta, larga)
        n_golden = int((cruces["Tipo"] == "Golden Cross").sum())
        n_death = int((cruces["Tipo"] == "Death Cross").sum())

        with st.container(horizontal=True):
            st.metric("Filas (sesiones)", len(tabla), border=True)
            st.metric(f"Nulos {sma_c}", int(tabla[sma_c].isna().sum()), border=True)
            st.metric(f"Nulos {sma_l}", int(tabla[sma_l].isna().sum()), border=True)
            st.metric("Golden Cross", n_golden, border=True)
            st.metric("Death Cross", n_death, border=True)

        if tabla[sma_l].notna().sum() == 0:
            st.info(f"El periodo tiene {len(tabla)} sesiones: no llegan para calcular la {sma_l}.",
                    icon=":material/info:")

        # Gráfico: cierre, medias, fondo según la posición de la media corta y marcadores de los cruces
        figura = go.Figure()
        for desde, hasta, encima in tramos(tabla, corta, larga):
            figura.add_vrect(x0=desde, x1=hasta, fillcolor=VERDE if encima else ROJO, opacity=0.07, line_width=0)
        figura.add_scatter(x=tabla.index, y=tabla["close"], name="Cierre", line=dict(color="#9E9E9E", width=1))
        figura.add_scatter(x=tabla.index, y=tabla[sma_c], name=sma_c, line=dict(color=NARANJA_VIU, width=2))
        figura.add_scatter(x=tabla.index, y=tabla[sma_l], name=sma_l, line=dict(color=MORADO_VIU, width=2))
        for tipo, simbolo, color in [("Golden Cross", "triangle-up", VERDE), ("Death Cross", "triangle-down", ROJO)]:
            del_tipo = cruces[cruces["Tipo"] == tipo]
            figura.add_scatter(x=del_tipo.index, y=del_tipo[sma_c], mode="markers", name=f"{tipo} ({len(del_tipo)})",
                               marker=dict(symbol=simbolo, size=14, color=color, line=dict(color="#333333", width=1)),
                               hovertemplate="%{x|%d/%m/%Y}<br>" + tipo + "<extra></extra>")
        figura.update_layout(
            title=f"{activo} · {ACTIVOS[activo]}: cierre, {sma_c} y {sma_l} ({inicio:%d/%m/%Y} – {fin:%d/%m/%Y})",
            xaxis_title="Fecha", yaxis_title="Precio de cierre (EUR)", height=520, hovermode="x unified",
            legend=dict(orientation="h", y=-0.18, x=0, entrywidth=140), margin=dict(t=50, b=10, l=10, r=10),
        )
        st.plotly_chart(figura)
        st.caption(f"Fondo verde: {sma_c} por encima de {sma_l}. Fondo rojo: por debajo.")

        cuatro = lambda v: f"{v:.4f}"  # 4 decimales solo para mostrar

        st.subheader("Cruces")
        tabla_cruces = cruces[["close", sma_c, sma_l, "Tipo"]].rename(columns={"close": "Cierre"})
        tabla_cruces.index = tabla_cruces.index.strftime("%d/%m/%Y")
        tabla_cruces.index.name = "Fecha"
        st.dataframe(tabla_cruces.style.format({"Cierre": cuatro, sma_c: cuatro, sma_l: cuatro}))

        st.subheader("¿Qué pasó después de cada señal?")
        if len(cruces):
            despues = variacion_tras_cruces(tabla, cruces)
            for columna in ("Cruce", "Hasta"):
                despues[columna] = despues[columna].map(lambda d: f"{d:%d/%m/%Y}")
            st.dataframe(despues.style.format({"Variación del cierre (%)": cuatro}), hide_index=True)
            for tipo in ("Golden Cross", "Death Cross"):
                del_tipo = despues[despues["Tipo"] == tipo]
                if len(del_tipo):
                    aciertos = (del_tipo["¿Señal acertada?"] == "Sí").sum()
                    st.markdown(f"- **{tipo}:** acertó {aciertos} de {len(del_tipo)} veces.")
        else:
            st.info("No hay cruces en este periodo.", icon=":material/info:")

# --- Código -------------------------------------------------------------------------------------
with codigo:
    st.caption("Código de `app/logica/ejercicio3.py`, con el mismo método que `entrega/ejercicio3.ipynb`.")
    for numero, funcion in enumerate([ejercicio3.medias_moviles, ejercicio3.detectar_cruces,
                                      ejercicio3.variacion_tras_cruces, ejercicio3.cargar_cierres, ejercicio3.tramos]):
        with st.expander(f"`{funcion.__name__}`", expanded=numero < 2, icon=":material/function:"):
            mostrar_codigo(funcion)

# --- Explicación --------------------------------------------------------------------------------
with explicacion:
    st.markdown(
        "#### Media móvil simple (SMA)\n"
        "La **SMA50** de un día es la media de los cierres de ese día y de las 49 sesiones anteriores "
        "(`rolling(50).mean()`). Hasta que no hay 50 cierres la media no se puede calcular y queda vacía: "
        "por eso la SMA50 tiene **49 nulos** y la SMA200 **199**.\n\n"
        "El enunciado pide **filtrar primero el periodo** y calcular las medias sobre esos cierres. Si se "
        "calcularan sobre todo el histórico, las medias de 2014 usarían precios de 2013 y no habría nulos; "
        "en el notebook se comprueba que, con SAN, las fechas de los cruces salen iguales.\n\n"
        "#### Cruces\n"
        "Solo con los días que tienen las dos medias, se mira cada día si la media corta está **por encima** de "
        "la larga y se compara con el día anterior (`shift(1)`). Cuando cambia, hay un cruce:\n\n"
        "| Cambio | Nombre | Lectura habitual |\n|---|---|---|\n"
        "| de debajo a encima | **Golden Cross** | señal alcista |\n"
        "| de encima a debajo | **Death Cross** | señal bajista |\n\n"
        "El primer día válido no tiene día anterior con el que comparar, así que nunca cuenta como cruce.\n\n"
        "#### ¿Acertó la señal?\n"
        "Se mide la variación del cierre (con `calcular_retorno`) desde cada cruce hasta el siguiente o hasta "
        "el final del periodo. Un Golden Cross acierta si el precio sube y un Death Cross si baja. Es solo una "
        "mirada al pasado, no una estrategia de inversión."
    )
