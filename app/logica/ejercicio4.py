"""
Lógica del Ejercicio 4 (sin Streamlit): serie temporal con días naturales y medias mensuales.

Mismo método que entrega/ejercicio4.ipynb, con el activo y el periodo como
parámetros (el enunciado usa NTGY, 2016–2018, y el ranking de meses de 2018).
"""

import pandas as pd

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


def series_del_periodo(cierres, inicio, fin):
    """
    Devuelve tres series del periodo:
    - cotizacion: solo los días con cotización (como vienen en el CSV);
    - natural: todos los días naturales entre el primer y el último día con datos,
      con NaN en los días sin cotización (fines de semana y festivos);
    - relleno: la serie natural con forward fill (cada hueco toma el último cierre conocido).
    """
    cotizacion = cierres.loc[inicio:fin]
    rango = pd.date_range(cotizacion.index.min(), cotizacion.index.max(), freq="D")
    natural = cotizacion.reindex(rango)
    relleno = natural.ffill()
    return cotizacion, natural, relleno


def antes_y_despues(natural, relleno, dias=5):
    """Últimos días naturales del periodo, antes y después del forward fill."""
    tabla = pd.DataFrame({
        "Día": [DIAS_SEMANA[d] for d in natural.index[-dias:].day_of_week],
        "Antes (con huecos)": natural.iloc[-dias:],
        "Después (forward fill)": relleno.iloc[-dias:],
    })
    tabla.index = tabla.index.strftime("%d/%m/%Y")
    tabla.index.name = "Fecha"
    return tabla


def media_mensual(relleno):
    """Precio medio de cierre de cada mes (resample por fin de mes, 'ME')."""
    return relleno.resample("ME").mean()


def tabla_meses_por_anio(medias):
    """Medias mensuales en una tabla con los meses en filas y los años en columnas."""
    tabla = medias.to_frame("Precio medio")
    tabla["Año"] = tabla.index.year
    tabla["Mes"] = [MESES[m - 1] for m in tabla.index.month]
    tabla = tabla.pivot(index="Mes", columns="Año", values="Precio medio")
    return tabla.loc[[m for m in MESES if m in tabla.index]]


def extremos_del_anio(medias, anio):
    """Meses del año con mayor y menor precio medio: ((mes, valor), (mes, valor))."""
    del_anio = medias.loc[str(anio)]
    mes_max, mes_min = del_anio.idxmax(), del_anio.idxmin()
    return (MESES[mes_max.month - 1], del_anio[mes_max]), (MESES[mes_min.month - 1], del_anio[mes_min])


def huecos_por_dia_semana(natural):
    """Número de días sin cotización por día de la semana."""
    huecos = natural[natural.isna()]
    por_dia = huecos.groupby(huecos.index.day_of_week).size()
    por_dia.index = [DIAS_SEMANA[d] for d in por_dia.index]
    return por_dia


def festivos(natural):
    """Días entre semana (de lunes a viernes) sin cotización."""
    huecos = natural[natural.isna()]
    return huecos[huecos.index.day_of_week < 5].index


def comparar_sin_relleno(cotizacion, medias, anio):
    """Media mensual del año con forward fill frente a la media solo con días de cotización."""
    sin_relleno = cotizacion.resample("ME").mean().loc[str(anio)]
    comparacion = pd.DataFrame({
        "Con forward fill (enunciado)": medias.loc[str(anio)],
        "Solo días con cotización": sin_relleno,
    })
    comparacion["Diferencia"] = comparacion.iloc[:, 0] - comparacion.iloc[:, 1]
    comparacion.index = [MESES[f.month - 1] for f in comparacion.index]
    return comparacion
