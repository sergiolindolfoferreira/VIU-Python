"""
Piezas de interfaz que comparten varias páginas de la app.
"""

import inspect

import streamlit as st

from catalogo import buscar_ejercicio

# Colores de la web de la VIU (los mismos que en .streamlit/config.toml)
NARANJA_VIU = "#F25518"
MORADO_VIU = "#471881"


def banda_superior():
    """Franja naranja de la parte de arriba, como la barra superior de la web de la VIU."""
    st.html(
        f'''<div style="background:{NARANJA_VIU}; color:#FFFFFF; padding:0.45rem 1rem;
                    font-size:0.8rem; font-weight:700; letter-spacing:0.06em; text-transform:uppercase;">
             VIU · Máster en Inteligencia Artificial Aplicada a las Finanzas · Introducción a Python
           </div>'''
    )


def titulo(texto):
    """Título de página con la línea naranja corta debajo, como los títulos de la web de la VIU."""
    st.title(texto, anchor=False)
    st.html(f'<div style="width:48px; height:3px; background:{NARANJA_VIU}; margin:-0.75rem 0 0.5rem;"></div>')


def cabecera_ejercicio(numero):
    """Título, resumen y datos de un ejercicio."""
    ejercicio = buscar_ejercicio(numero)
    titulo(f"Ejercicio {numero} · {ejercicio['titulo']}")
    st.caption(ejercicio["resumen"])
    with st.container(horizontal=True, gap="small"):
        st.badge(ejercicio["datos"], icon=":material/database:", color="gray")
        st.badge(ejercicio["notebook"], icon=":material/description:", color="gray")
    return ejercicio


def tabla_parametros(ejercicio):
    """Tabla con los parámetros que fija el enunciado."""
    filas = "\n".join(f"| {nombre} | {valor} |" for nombre, valor in ejercicio["parametros"].items())
    st.markdown("| Parámetro | Valor del enunciado |\n|---|---|\n" + filas)


def mostrar_codigo(funcion):
    """Muestra el código fuente real de una función, leído con inspect."""
    st.code(inspect.getsource(funcion), language="python", line_numbers=True)


def firma(funcion):
    """Devuelve la firma de una función como texto, por ejemplo 'f(a, b)'."""
    return f"{funcion.__name__}{inspect.signature(funcion)}"


def pagina_en_preparacion(numero):
    """Página provisional de un ejercicio, hasta que tenga su versión interactiva."""
    ejercicio = cabecera_ejercicio(numero)
    st.info(
        "La versión interactiva de este ejercicio se añadirá en el siguiente paso. "
        f"Mientras tanto, el resultado completo está en `{ejercicio['notebook']}`.",
        icon=":material/construction:",
    )
    st.subheader("Parámetros del enunciado")
    tabla_parametros(ejercicio)


# --- Parámetros editables con los valores del enunciado por defecto ---------------------------
#
# Cada widget guarda su valor en st.session_state con la clave "<grupo>_<nombre>".
# Así podemos saber si el usuario ha cambiado algo y volver a los valores del enunciado.

def iniciar_parametros(grupo, valores_enunciado):
    """Pone los valores del enunciado en los widgets que todavía no tienen valor."""
    for nombre, valor in valores_enunciado.items():
        st.session_state.setdefault(f"{grupo}_{nombre}", valor)


def _restablecer(grupo, valores_enunciado):
    for nombre, valor in valores_enunciado.items():
        st.session_state[f"{grupo}_{nombre}"] = valor


def barra_parametros(grupo, valores_enunciado):
    """Insignia «del enunciado» / «personalizados» y botón para volver a los valores del enunciado."""
    personalizados = any(
        st.session_state.get(f"{grupo}_{nombre}") != valor for nombre, valor in valores_enunciado.items()
    )
    with st.container(horizontal=True, vertical_alignment="center", gap="small"):
        if personalizados:
            st.badge("Parámetros personalizados", icon=":material/tune:", color="orange")
        else:
            st.badge("Parámetros del enunciado", icon=":material/verified:", color="green")
        st.button(
            "Restablecer valores del enunciado",
            key=f"{grupo}_restablecer",
            icon=":material/restart_alt:",
            type="tertiary",
            disabled=not personalizados,
            on_click=_restablecer,
            args=(grupo, valores_enunciado),
        )


def ajustar_fechas_al_rango(claves, primera, ultima):
    """
    Lleva las fechas guardadas en st.session_state[clave] al rango [primera, ultima].

    Hace falta al cambiar de activo: si una fecha elegida queda fuera de los datos del nuevo
    activo, el selector de fecha no la acepta y Streamlit lanza una excepción. Se llama antes
    de dibujar los selectores y devuelve los ajustes hechos («antes → después») para avisar.
    """
    ajustes = []
    for clave in claves:
        elegida = st.session_state[clave]
        ajustada = min(max(elegida, primera), ultima)
        if ajustada != elegida:
            st.session_state[clave] = ajustada
            ajustes.append(f"{elegida:%d/%m/%Y} → {ajustada:%d/%m/%Y}")
    return ajustes


def aviso_fechas_ajustadas(activo, primera, ultima, ajustes):
    """Aviso de st.info con los ajustes hechos por ajustar_fechas_al_rango (si los hay)."""
    if ajustes:
        st.info(f"{activo} tiene datos del {primera:%d/%m/%Y} al {ultima:%d/%m/%Y}; se han ajustado las fechas: "
                + ", ".join(ajustes) + ".", icon=":material/info:")
