# VIU-Python

Trabajo Final - VIU PIAS - Introducción a Python (finanzas con pandas).

## Contexto

Este repositorio contiene el **Trabajo Final Evaluable** de la asignatura **Introducción a Python** (obligatoria, 6 ECTS) del [Máster de Formación Permanente en Inteligencia Artificial Aplicada a las Finanzas](https://www.universidadviu.com/es/master-inteligencia-artificial-aplicada-finanzas) de la **VIU - Universidad Internacional de Valencia**. Es un máster propio online de 60 ECTS.

La asignatura sienta la base de programación del resto del máster: Python, NumPy y pandas aplicados a datos financieros. El trabajo tiene cinco ejercicios, de 2 puntos cada uno:

| Ejercicio | Tema | Datos |
|---|---|---|
| 1 | Modularización y funciones (`finanzas_utils.py`) | Valores de prueba del enunciado |
| 2 | Comparador de acciones con yfinance | Yahoo Finance, 2024 |
| 3 | Análisis técnico: cruces de medias móviles (Golden/Death Cross) | `entrega/datos/SAN.csv`, 2014–2018 |
| 4 | Series temporales: huecos, relleno y remuestreo mensual | `entrega/datos/NTGY.csv`, 2016–2018 |
| 5 | Web scraping del S&P 500 en Wikipedia | Wikipedia (requiere conexión) |

## Estructura del repositorio

El repositorio tiene dos partes:

- **`entrega/`**: lo que se evalúa, tal como lo pide el enunciado. Es autónoma: se puede abrir, ejecutar o comprimir por sí sola.
- **`app/`**: un extra, el *Explorador del Trabajo Final*, una aplicación Streamlit para recorrer los ejercicios, cambiar sus parámetros y ver el código. Reutiliza `entrega/finanzas_utils.py` y los datos de `entrega/`.

```
VIU-Python/
├── Trabajo_final_enunciado.pdf     Enunciado del trabajo (fuente de verdad)
├── entrega/                        Entregables del trabajo
│   ├── finanzas_utils.py           Ejercicio 1: módulo con las funciones financieras
│   ├── ejercicio1.ipynb … ejercicio5.ipynb
│   ├── sp500_componentes.csv       Ejercicio 5: componentes del S&P 500
│   ├── sp500_cambios.csv           Ejercicio 5: cambios en el índice
│   ├── datos/                      Datos de los ejercicios 3 y 4 (SAN, NTGY, REE)
│   └── graficos/                   Gráficos guardados por los notebooks
├── app/                            Explorador del Trabajo Final (Streamlit)
│   ├── main.py                     Punto de entrada y navegación
│   ├── catalogo.py                 Ejercicios y parámetros del enunciado
│   ├── componentes.py              Piezas de interfaz compartidas
│   ├── logica/                     Cálculos sin interfaz (los prueba pytest)
│   └── paginas/                    Una página por sección
├── tests/                          Pruebas con pytest
├── .streamlit/config.toml          Tema de la app
├── .vscode/                        Extensiones recomendadas y configuración de F5
├── docs/
│   ├── referencia_curso.md         Resumen de lo visto en las 12 clases
│   └── capturas/                   Capturas de la app
└── requirements.txt                Librerías necesarias
```

## Resultados principales

Con los parámetros del enunciado (redondeados a 4 decimales solo al mostrarlos):

| Ejercicio | Resultado |
|---|---|
| 1 | `calcular_retorno(110, 100)` = 10.0 · `calcular_volatilidad([100, 102, 99, 103, 101])` = 3.2869 · `calcular_retorno(10, 0)` lanza `ValueError` |
| 2 | AAPL: cierre 250.4200 USD, rendimiento 2024 34.8955 %, volatilidad 1.4125 % (Media) · MSFT: 421.5000 USD, 13.6517 %, 1.2551 % (Media) |
| 3 | SAN 2014–2018: 1278 sesiones, 49 nulos en SMA50 y 199 en SMA200, 3 Golden Cross y 4 Death Cross |
| 4 | NTGY 2016–2018: 767 días con cotización, 1093 días naturales y 326 nulos; en 2018, mayor media en septiembre (22.9435) y menor en febrero (17.3422) |
| 5 | 503 componentes y 416 cambios; empresa más antigua BNY Mellon (1784); 9 empresas han salido 2 veces y 4 han entrado 2 veces |

## El Explorador del Trabajo Final

La app tiene una página por ejercicio, con tres pestañas:

- **Resultado:** los parámetros del enunciado por defecto, que se pueden cambiar (otros tickers, periodos, ventanas, activos o sectores), con un botón para volver a ellos.
- **Código:** el código real de las funciones, leído del propio módulo.
- **Explicación:** qué se calcula y por qué, en lenguaje sencillo.

Además tiene una referencia de `finanzas_utils.py` con formularios para probar cada función. Los cálculos están en `app/logica/` y las pruebas de `tests/` comprueban que dan los mismos números que los notebooks.

| | |
|---|---|
| ![Ejercicio 1](docs/capturas/ejercicio1.png) | ![Ejercicio 2](docs/capturas/ejercicio2.png) |
| ![Ejercicio 3](docs/capturas/ejercicio3.png) | ![Ejercicio 4](docs/capturas/ejercicio4.png) |
| ![Ejercicio 5](docs/capturas/ejercicio5.png) | |

## Cómo ejecutarlo

1. Crear un entorno virtual e instalar las librerías:

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```

2. **Notebooks:** abrir la carpeta del repositorio en VS Code, abrir los notebooks de `entrega/`, elegir el kernel del entorno `.venv` y ejecutar cada notebook de arriba abajo («Restart» y «Run All»).

3. **App:** en VS Code, pulsar **F5** con la configuración «Explorador del Trabajo Final (Streamlit)», o desde la raíz del repositorio:

   ```bash
   streamlit run app/main.py
   ```

4. **Pruebas:** desde la raíz del repositorio:

   ```bash
   python -m pytest
   ```

Los notebooks de los ejercicios 2 (yfinance) y 5 (Wikipedia) necesitan conexión a internet; los de los ejercicios 3 y 4 usan solo los CSV de `entrega/datos/`. En la app, el ejercicio 2 también necesita conexión, y el 5 funciona sin ella con los CSV que guardó su notebook (o descarga Wikipedia en directo si se elige).

## Verificación

El 10/12/2026 se clonó el repositorio en una carpeta nueva, se creó un entorno desde cero con `requirements.txt` (Python 3.14.6) y se ejecutaron los cinco notebooks con un kernel limpio:

- Los cinco terminan sin errores y sus salidas coinciden con las guardadas en el repositorio. La única diferencia es la hora de ejecución que imprime el ejercicio 5.
- Los CSV del ejercicio 5 y los gráficos de `entrega/graficos/` salen idénticos.
- `python -m pytest` pasa las 60 pruebas.
