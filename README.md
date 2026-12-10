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
- **`app/`** (en preparación): un extra, el *Explorador del Trabajo Final*, una aplicación interactiva para recorrer los ejercicios, cambiar sus parámetros y ver el código.

```
VIU-Python/
├── Trabajo_final_enunciado.pdf   Enunciado del trabajo (fuente de verdad)
├── entrega/                      Entregables del trabajo
│   ├── finanzas_utils.py         Ejercicio 1: módulo con las funciones financieras
│   └── datos/                    Datos de los ejercicios 3 y 4
│       ├── SAN.csv               Banco Santander
│       ├── NTGY.csv              Naturgy
│       └── REE.csv               Red Eléctrica
├── docs/
│   └── referencia_curso.md       Resumen de lo visto en las 12 clases
└── requirements.txt              Librerías necesarias
```

A medida que se resuelvan los ejercicios se añadirán a `entrega/` los notebooks (`ejercicio1.ipynb` … `ejercicio5.ipynb`), los dos CSV del ejercicio 5 (`sp500_componentes.csv` y `sp500_cambios.csv`) y la carpeta `graficos/`.

## Cómo ejecutarlo

1. Crear un entorno virtual e instalar las librerías:

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```

2. Abrir la carpeta del repositorio en VS Code, abrir los notebooks de `entrega/`, elegir el kernel del entorno `.venv` y ejecutar cada notebook de arriba abajo («Restart» y «Run All»).

Los ejercicios 2 (yfinance) y 5 (Wikipedia) necesitan conexión a internet. Los ejercicios 3 y 4 usan solo los CSV de `entrega/datos/`.
