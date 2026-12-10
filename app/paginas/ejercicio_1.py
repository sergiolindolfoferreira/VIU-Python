"""Página del Ejercicio 1: las funciones de finanzas_utils.py."""

import streamlit as st

from componentes import cabecera_ejercicio, parametros_del_enunciado, mostrar_codigo
from logica import ejercicio1
from logica.ejercicio1 import ejecutar_llamadas_enunciado, leer_precios, pasos_volatilidad, resumen_volatilidad
from logica.entrega import fu
from probar import probar_categoria, probar_retorno, probar_volatilidad

cabecera_ejercicio(1)
resultado, codigo, explicacion = st.tabs(
    [":material/check_circle: Resultado", ":material/code: Código", ":material/lightbulb: Explicación"]
)

# --- Resultado ----------------------------------------------------------------------------------
with resultado:
    st.subheader("Llamadas del enunciado")
    st.caption("Resultados redondeados a 4 decimales, los mismos que muestra `entrega/ejercicio1.ipynb`.")
    tabla = ejecutar_llamadas_enunciado()
    st.dataframe(
        tabla.style.apply(
            lambda fila: ["color: #C0392B" if fila["Error"] else "" for _ in fila], axis=1
        ),
        hide_index=True,
        column_order=["Llamada", "Resultado"],
        column_config={"Llamada": st.column_config.TextColumn(width="medium"),
                       "Resultado": st.column_config.TextColumn(width="large")},
    )

    st.subheader("Probar con otros valores")
    st.caption("Cada función arranca con un valor del enunciado. Cambia los datos para ver cómo responde.")
    pestana_retorno, pestana_volatilidad, pestana_categoria = st.tabs(
        ["calcular_retorno", "calcular_volatilidad", "categorizar_volatilidad"]
    )
    with pestana_retorno:
        probar_retorno("ej1_retorno")
    with pestana_volatilidad:
        probar_volatilidad("ej1_volatilidad")
    with pestana_categoria:
        probar_categoria("ej1_categoria")

# --- Código -------------------------------------------------------------------------------------
with codigo:
    st.caption(
        "Código leído con `inspect` del fichero `entrega/finanzas_utils.py`: "
        "es exactamente el que se ejecuta en esta página y en el notebook."
    )
    for numero, funcion in enumerate([fu.calcular_retorno, fu.calcular_volatilidad, fu.categorizar_volatilidad]):
        with st.expander(f"`{funcion.__name__}`", expanded=numero == 0, icon=":material/function:"):
            mostrar_codigo(funcion)
    with st.expander("Cómo construye la app la tabla del enunciado (`app/logica/ejercicio1.py`)",
                     icon=":material/table:"):
        st.code(f"LLAMADAS_ENUNCIADO = [  # {len(ejercicio1.LLAMADAS_ENUNCIADO)} llamadas\n    ...\n]",
                language="python")
        mostrar_codigo(ejecutar_llamadas_enunciado)

# --- Explicación --------------------------------------------------------------------------------
with explicacion:
    parametros_del_enunciado(1)
    st.markdown("#### 1. Retorno")
    st.markdown("Cuánto ha cambiado un precio, en porcentaje del precio inicial:")
    st.latex(r"\text{retorno} = \frac{P_{\text{final}} - P_{\text{inicial}}}{P_{\text{inicial}}} \cdot 100")
    st.markdown(
        "De 100 a 110 el precio sube 10, que es un **10 %** de 100. Si el precio inicial es 0 no se puede "
        "dividir, y un precio negativo no tiene sentido: por eso la función lanza un **`ValueError`** "
        "cuando `precio_inicial <= 0`."
    )

    st.markdown("#### 2. Volatilidad")
    st.markdown(
        "Mide cuánto se mueve el precio de un día a otro. Primero se calcula el **retorno diario** de "
        "cada día frente al anterior (el primer día no tiene anterior) y después su **desviación estándar "
        "muestral**, que divide entre **n − 1**:"
    )
    st.latex(r"r_t = \frac{P_t - P_{t-1}}{P_{t-1}} \cdot 100 \qquad s = \sqrt{\frac{\sum_{i=1}^{n}(r_i - \bar r)^2}{n-1}}")

    PRECIOS_ENUNCIADO = "100, 102, 99, 103, 101"
    precios_texto = st.session_state.get("ej1_volatilidad_precios", PRECIOS_ENUNCIADO)
    try:
        precios = leer_precios(precios_texto)
        fu.calcular_volatilidad(precios)  # comprueba que hay al menos 3 precios
        st.markdown(f"Paso a paso con los precios de la pestaña *Resultado* (`{precios_texto}`):")
    except ValueError as error:
        # Si los precios del formulario no son válidos, lo decimos y usamos los del enunciado
        st.warning(
            f"Los precios de la pestaña *Resultado* (`{precios_texto}`) no son válidos: {error} "
            "El paso a paso usa los precios del enunciado.",
            icon=":material/warning:",
        )
        precios_texto = PRECIOS_ENUNCIADO
        precios = leer_precios(precios_texto)
        st.markdown(f"Paso a paso con los precios del enunciado (`{precios_texto}`):")
    # Mostramos 4 decimales y una raya donde no hay valor (el primer día no tiene retorno)
    st.dataframe(pasos_volatilidad(precios).map(lambda v: "—" if v != v else f"{v:.4f}"))

    resumen = resumen_volatilidad(precios)
    columnas = st.columns(5)
    columnas[0].metric("n (retornos)", resumen["n"])
    columnas[1].metric("Media", f"{resumen['media']:.4f} %")
    columnas[2].metric("Suma de cuadrados", f"{resumen['suma_cuadrados']:.4f}")
    columnas[3].metric("Varianza (÷ n−1)", f"{resumen['varianza']:.4f}")
    columnas[4].metric("Volatilidad (raíz)", f"{resumen['desviacion']:.4f} %")
    st.info(
        f"Si se dividiera entre **n** en lugar de n − 1 (lo que hace `np.std` por defecto) saldría "
        f"**{resumen['desviacion_entre_n']:.4f} %**. El enunciado pide la desviación **muestral**, por eso "
        "la función usa n − 1.",
        icon=":material/info:",
    )

    st.markdown("#### 3. Categoría de la volatilidad")
    st.markdown(
        "| Volatilidad diaria | Categoría |\n|---|---|\n"
        "| menor que 1 | Baja |\n| entre 1 y 2 (ambos incluidos) | Media |\n| mayor que 2 | Alta |"
    )
    st.markdown(
        "Los límites son importantes: **1.0** y **2.0** son *Media*, porque el enunciado dice «ambos "
        "incluidos». Por eso el código usa `< 1` para *Baja* y `<= 2` para *Media*."
    )
