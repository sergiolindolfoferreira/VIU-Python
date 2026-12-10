# Referencia del curso · Introducción a Python (VIU)

Resumen de las 12 clases, para consultar lo que enseñó el profesor mientras se hace el Trabajo Final.
Elaborado a partir de los apuntes de las 12 clases del curso.

- Lo que dijo el profesor aparece sin marca. Lo que procede de notas añadidas a los apuntes está marcado con **(complementario)**.
- En caso de duda, manda el enunciado (`Trabajo_final_enunciado.pdf`).

## Índice

| Clase | Tema |
|---|---|
| [1](#clase-1--primeros-pasos-en-python-entornos-de-trabajo-notebooks-variables-y-tipos-básicos) | Primeros pasos en Python: entornos de trabajo, notebooks, variables y tipos básicos |
| [2](#clase-2--introducción-a-python-notebooks-print-variables-y-tipos-básicos) | Introducción a Python: notebooks, print, variables y tipos básicos |
| [3](#clase-3--listas-tuplas-y-diccionarios-en-python-inicio-de-los-condicionales) | Listas, tuplas y diccionarios en Python (inicio de los condicionales) |
| [4](#clase-4--condicionales-bucles-y-funciones-en-python) | Condicionales, bucles y funciones en Python |
| [5](#clase-5--funciones-módulos-y-librerías-en-python-introducción-a-los-arrays-de-numpy) | Funciones, módulos y librerías en Python; introducción a los arrays de NumPy |
| [6](#clase-6--numpy-operaciones-broadcasting-y-funciones-estadísticas-introducción-a-pandas) | NumPy: operaciones, broadcasting y funciones estadísticas; introducción a Pandas |
| [7](#clase-7--pandas-reindexación-alineación-combinación-agrupación-y-visualización) | Pandas: reindexación, alineación, combinación, agrupación y visualización |
| [8](#clase-8--datos-bursátiles-rentabilidades-logarítmicas-y-visualización-en-python) | Datos bursátiles, rentabilidades logarítmicas y visualización en Python |
| [9](#clase-9--lectura-escritura-y-limpieza-de-datos-con-pandas) | Lectura, escritura y limpieza de datos con Pandas |
| [10](#clase-10--limpieza-de-datos-en-pandas-y-fechashoras-en-python) | Limpieza de datos en Pandas y fechas/horas en Python |
| [11](#clase-11--series-temporales-en-pandas-e-introducción-al-web-scraping) | Series temporales en pandas e introducción al web scraping |
| [12](#clase-12--trabajo-final-enunciado-y-ejercicios) | Trabajo final: enunciado y ejercicios |

## Mapa: dónde está cada cosa del Trabajo Final

| Ejercicio | Qué hace falta | Dónde se vio |
|---|---|---|
| **1 · Módulo** | Crear un `.py` e importarlo (`import modulo`, `from modulo import f`); nunca `from x import *` | Clase 5 |
| | `def`, docstring, `return`, argumentos por defecto | Clase 4 |
| | `if/elif/else` con límites bien definidos (`<`, `<=`) | Clases 3–4 |
| | `raise` / `try/except` (indicando el tipo de excepción) | Clase 4 |
| | Desviación estándar muestral: `np.std` divide entre n (`ddof=0`), el `.std()` de pandas entre n−1 | Clase 6 (complementario) |
| | Retorno aritmético `Pf/Pi − 1`; volatilidad = desviación estándar de los retornos | Clase 8 |
| **2 · yfinance** | `input()` devuelve siempre `str`; bucle `while` hasta que la entrada sea válida | Clase 4 |
| | f-strings para frases generadas por código | Clase 3 |
| | `yf.download(ticker, start=..., end=...)`; `auto_adjust` controla el ajuste; `Close` frente a `Adj Close` | Clase 8 |
| | Columnas en dos niveles (campo/ticker): `df['Close'][ticker]` | Clase 9 |
| | Comprobar siempre el primer y el último día devueltos (`end` es exclusivo, complementario) | Clases 8–9 |
| | Seleccionar un mes con `.loc['2024-12']` | Clase 10 |
| | Retornos con `shift(1)` (o `pct_change()`, complementario) | Clase 11 |
| **3 · Medias móviles** | `read_csv(..., index_col=0, parse_dates=True)` y `.loc` por fechas | Clases 7, 9, 10 |
| | `rolling(window).mean()`; `NaN` hasta que la ventana está completa (`min_periods`) | Clase 11 |
| | Máscaras booleanas, `&` y `\|` con paréntesis | Clases 5–7 |
| | `shift(1)` para comparar con el día anterior | Clase 11 |
| | `fig, ax = plt.subplots()`, `label`, `legend`, `set_title`, `set_xlabel`, `savefig` | Clase 8 |
| **4 · Serie temporal** | `pd.date_range(inicio, fin, freq='D')` (días naturales) | Clase 10 |
| | `reindex`: las etiquetas nuevas quedan como `NaN` | Clase 7 |
| | Contar nulos con `isna().sum()` | Clases 8–10 |
| | `.ffill()` (`fillna(method='ffill')` está obsoleto); p. ej., propagar el viernes al fin de semana | Clases 7, 9, 10 |
| | `resample('ME').mean()` / `.last()`; el alias es `'ME'` | Clase 11 |
| | Gráficos de barras (`plot.bar`, `ax.bar`) | Clases 7–8 |
| **5 · Web scraping** | `requests.get(url, headers={"User-Agent": ...}, timeout=...)`, `status_code`, `raise_for_status()` | Clase 11 |
| | BeautifulSoup; pandas también lee HTML (`pd.read_*`) | Clases 7, 11 |
| | `to_csv` | Clase 9 |
| | `value_counts()` | Clase 6 |
| | Buenas prácticas: `User-Agent` razonable, `timeout`, pausas entre peticiones | Clase 11 |

## Reglas y preferencias del profesor que se aplican al trabajo

- El notebook debe ejecutarse de arriba abajo con un kernel limpio: el orden de ejecución de las celdas importa (Clases 1–2).
- Documentar con celdas Markdown y explicar lo que se ve en los resultados (Clases 2, 12).
- Nombres de variables y archivos sin `ñ`, tildes ni espacios (p. ej., `anio`, no `año`) (Clases 1, 5).
- Convenciones `import numpy as np` e `import pandas as pd` (Clases 5–6).
- Instalar librerías desde el notebook con `!pip install ...` (o `!python -m pip install ...`) (Clase 5).
- Alias de frecuencia actuales: `'ME'` (no `'M'`) (Clase 11).
- No usar datos futuros sin querer (p. ej., un `-1` en un índice o un `bfill`) (Clase 7).
- Se puede usar IA, pero el código debe leerse, entenderse y explicarse (Clases 9, 11, 12).

---

## Clase 1 · Primeros pasos en Python: entornos de trabajo, notebooks, variables y tipos básicos
**Tema:** entornos de trabajo (JupyterLab/Anaconda, Colab, VS Code), uso de notebooks, `print`, Markdown, variables y tipos básicos con `type`.

### Qué se enseñó

**Entornos y notebooks**
- Tres entornos: Anaconda con JupyterLab (local, incluye Python y varias bibliotecas), Google Colab (online, el notebook se guarda en Google Drive y el código se ejecuta en una máquina de Google) y VS Code (el IDE más usado profesionalmente, gratuito y de código abierto, más ligero que Conda).
- Un notebook tiene la extensión `.ipynb`. En VS Code, al crear un archivo `.ipynb` se abre como notebook; el kernel se elige en *Select Kernel → Python Environments* (aparece el `base` de Conda si Anaconda está instalado). Sin Anaconda, se instala solo Python desde python.org y VS Code pide instalar los componentes de soporte para Jupyter.
- En JupyterLab: clic derecho → *New Notebook*, elegir el kernel (Python 3) y renombrar con clic derecho → *Rename*.
- Un notebook es una secuencia de celdas de código y de Markdown. El número `[n]` de la izquierda indica el orden de ejecución.
- La pestaña de sesiones en ejecución lista los notebooks y el kernel de cada uno; se puede cerrar una sesión bloqueada (queda *disconnected*).
- Kernel (complementario): proceso de Python que guarda el estado (variables). Cuenta el orden de ejecución, no el orden de las celdas en pantalla.
- Panel de Colab: Índice, Buscar y reemplazar, Fragmentos de código, Secretos (claves de API y variables de entorno), Archivos (subir contenidos), Explorador de datos.

**Atajos (JupyterLab; los de una tecla actúan con la celda seleccionada)**
- `Shift+Enter` ejecuta y pasa a la siguiente; `Ctrl+Enter` ejecuta y se queda; `Alt+Enter` ejecuta e inserta una debajo.
- `A`/`B` insertan arriba/abajo; `C`/`V` copian/pegan; `D, D` borra; `Shift+M` une celdas consecutivas; `I, I` interrumpe el kernel; `0, 0` reinicia el kernel; `Y` modo código; `M` modo Markdown; `Tab` autocompleta o indenta; `Shift+Tab` muestra la ayuda de una función; `Ctrl+Shift+-` divide la celda; `Alt Gr+clic` multicursor.
- Colab: prefijo `Ctrl+M` + tecla (`Ctrl+M D` borra, `Ctrl+M B` crea debajo, `Ctrl+M Z` deshace).
- VS Code: `D D`, `A`, `B`, `C`, `V` funcionan; `Shift+Tab` no muestra la ayuda; el `Tab` queda ocupado por sugerencias de IA.

**`print` y resultado de las celdas**
- `print` evalúa lo que tiene dentro y lo muestra: `print(45 + 45)` muestra `90`.
- Sin `print`, la celda muestra solo el valor de la última expresión; un string aparece con comillas (`'Me llamo adri'`) y con `print` aparece sin comillas.
- `_8` devuelve el resultado de la celda número 8.
- Firma (ayuda con `Shift+Tab`): `print(*values, sep=" ", end="\n", file=sys.stdout, flush=False)`. `sep` es el texto entre valores (por defecto un espacio); `end` es lo que va después del último (por defecto un salto de línea).
- Varios valores separados por comas aparecen separados por un espacio (el `sep` por defecto):
```python
dia = "Lunes"
sentimiento = "Estoy muy contento"
print("Hoy es el dia:", dia, sentimiento)
# Hoy es el dia: Lunes Estoy muy contento
```

**Markdown**
- De `#` a `######` para títulos (6 niveles); un `*` o `_` da cursiva y dos dan negrita; también se puede tachar texto. Sirve para documentar el notebook.

**Variables**
- Asignación con `=`; una nueva asignación sustituye el valor (`x = 10`, después `x = "Pepe"`). Se pueden combinar: `c = a + b`.
- Reglas de nombres: caracteres `a-z`, `A-Z`, `0-9` y `_`; no empezar por número (`12x` no válido, `x_12` válido); sin espacios; no usar palabras reservadas (`False, None, True, and, as, assert, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield`).
- Python distingue mayúsculas de minúsculas: `adri`, `Adri` y `adRi` son tres variables.
- Inspector de variables: botón *Variables* en Colab, *Jupyter Variables* en VS Code.

**Tipos básicos**
- `None` (valor nulo), `str` (texto UTF-8), `bytes` (no se trabajó), `float` (reales, p. ej. `2.3`), `bool` (`True`/`False`), `int` (enteros).
- `type(valor)`: `type(None)` → `NoneType`, `type(0)` → `int`, `type("Pepe")` → `str`, `type(True)` → `bool`.
- Literales: `2` int, `2.0` float, `"2"` str, `1e100` float, `-2` int. El resultado de una división es `float`. `#` inicia un comentario.
- `None` no es cero: `1 + 0` da `1`, `1 + None` da `TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'`.
- Tipado dinámico: el tipo viene del valor y puede cambiar sin error (a diferencia de C/C++).
- Comillas dentro de strings: `'Esto es "un" string'`, `"Esto es 'un' string"` o `"Esto es \"un\" string"` (escape con `\`).
- `type(1)` en una celda muestra `int`; `print(type(1))` muestra `<class 'int'>` (todos los valores son objetos de una clase).

**Ejercicio propuesto:** crear una variable `int`, una `float` y una `str`, mostrarlas y mostrar el tipo de cada una.

### Avisos y errores frecuentes
- Ejecutar celdas fuera de orden altera lo que hay en memoria y causa problemas (aviso repetido varias veces).
- Usar una variable cuya celda no se ha ejecutado da `NameError: name 'tiempo' is not defined`.
- `print = 123` tapa la función: `print(123)` da `TypeError: 'int' object is not callable`. Se corrige reiniciando la sesión y borrando esa celda (complementario: `del print`).
- Nombres de archivos sin espacios ni caracteres especiales (ñ, tildes): algunos programas fallan más adelante.
- Usar las mismas comillas dentro y fuera sin escape da `invalid syntax`.
- En Colab, tener abierto el inspector de variables puede afectar al rendimiento.
- Tipado dinámico: se puede perder la pista de qué tipo es una variable.

### Útil para el trabajo final
- **Ej1:** el notebook es un `.ipynb` con kernel elegido (en VS Code, *Select Kernel*); el orden de ejecución importa, así que el notebook que importa `finanzas_utils.py` debe ejecutarse de arriba abajo tras reiniciar el kernel. No dar a las variables nombres de funciones existentes (el caso `print = 123`).
- **Ej2:** `print` con varios valores separados por comas para montar frases; `type()` para confirmar tipos; comillas y escape en las frases generadas.
- **Ej3:** nada específico; solo la regla de nombres de archivos (`SAN.csv`) y de variables.
- **Ej4:** solo la idea de que `None` no es cero (ausencia de valor ≠ valor 0), útil para pensar en los nulos.
- **Ej5:** nada útil en esta clase.

**Puntos abiertos:** opción "Register as my default" en la instalación de Anaconda (dijo que no y después que sí); `Shift+M` (el profesor dijo "si no son consecutivas", la diapositiva dice "si son consecutivas"); ¿repetir `Ctrl+M B` en Colab convierte la celda en texto?; versión de Python en VS Code (3.14.6 frente a 3.14.0); opción del CLI de Copilot y extensión "Pylands" mal transcritas; lista de pros y contras prometida y no incluida; no aparece la resolución del ejercicio.

---

## Clase 2 · Introducción a Python: notebooks, print, variables y tipos básicos
**Tema:** repaso aplicado de atajos, `print`, Markdown, variables y tipos básicos, con la resolución comentada del ejercicio de tipos.

### Qué se enseñó

**Atajos**
- Misma tabla que en la Clase 1. Se demostraron: `D D` borra; `Shift+Enter` ejecuta y avanza (crea una celda nueva si es la última); `Ctrl+Enter` ejecuta y se queda (`2 + 2` → `4`); `A`/`B`; `C`/`V`; `Shift+M` une; `Tab` completa; `Shift+Tab` muestra argumentos, uso y tipo.
- Los atajos de una letra funcionan en modo comando, con la celda seleccionada y sin cursor de escritura; la barra de estado muestra "Mode: Command" (complementario).
- Colab: `Ctrl+M` y después `D` para borrar, `Ctrl+M` y después `B` para insertar debajo.
- VS Code: `D D`, `A`/`B`, `C`/`V` iguales; `Tab` con sugerencias de IA (para el autocompletado normal, instalar extensiones, entre ellas el soporte de Python); `Shift+Tab` no funciona; botón derecho → ir a la definición lleva al código fuente.
- Colab: cargar el notebook del profesor con "Subir cuaderno" y arrastrar el `.ipynb`; el notebook queda en Google Drive.

**`print` y salida de las celdas**
- `print(45)` → `45`; `print(45 + 45)` → `90`.
- En una celda con `1 + 1`, `2 + 2` y `"Me llamo adri"` solo aparece `'Me llamo adri'`.
- `_8` devuelve la salida de la celda 8 (complementario: es un atajo de `Out[8]`).
- El espacio entre valores en `print("Hoy es el dia:", dia)` viene del parámetro `sep` (un espacio por defecto). Uso sugerido: `print("mi consumo ha sido", consumo)` y seguir valores en bucles o funciones.

**Markdown**
- `#` más grande, más `#` más pequeño (de 1 a 6; el 6 en gris). Cursiva `*texto*` o `_texto_`; negrita `**texto**` o `__texto__`; combinar y tachar. En Colab, el botón "alternar encabezado" inserta los `#`. Las tildes no dan problemas en el texto.

**Variables**
- Variable = caja con nombre; `x = 10` no es una igualdad matemática: se evalúa el lado derecho y se asocia al nombre (complementario).
- Reglas de nombres iguales a las de la Clase 1 (alfanuméricos, `_`, no empezar por número, sin palabras reservadas). `12x` no válido, `x12` válido, `x_12 = 1` en lugar de espacios.
- Inspector de variables de Colab: nombre, tipo, forma (`4 chars`) y valor; a veces tarda en actualizarse; el de Jupyter es más fiable.
- `print = 123` → `TypeError: 'int' object is not callable`; solución: menú "Entorno de ejecución" → reiniciar sesión, borrar la celda y volver a ejecutar. Reiniciar borra todas las variables (complementario).
- Los nombres distinguen mayúsculas/minúsculas (`adri`, `Adri`, `adRi`).
- Variables en expresiones: `A = 1`, `B = 10`, `C = A + B` → `11`.
- `y = 8` en una celda no ejecutada → error de variable no definida. Al compartir un notebook, asegurarse de que se ejecuta de arriba abajo (complementario).
- `False` se ejecuta sin error: es palabra reservada (el booleano falso).

**Tipos básicos**
- Tabla: `None`, `str` (UTF-8), `bytes`, `float`, `bool`, `int`.
- `None` es ausencia de valor (al evaluarlo no se muestra nada); `0` es un `int`. El experimento `a = None`, `b = 0`, `c = 1 + b` funciona; `d = 1 + a` fallaría con `TypeError` (complementario: el mensaje no se mostró en clase).
- `type(None)` (transcrito "non type", probablemente `NoneType`), `type(0)` → `int`, `type(x)` con `x = "Pepe"` → `str`, `type(False)` → `bool`.
- Literal = valor escrito directamente; el tipo se deduce de la forma: `2`, `2.0`, `"2"`, `1e100`, `-2`, `True`, `False`.
- Comillas: las mismas comillas dentro y fuera → `SyntaxError: invalid syntax`; soluciones: alternar comillas o escape `"Esto es \"un\" string"`.
- `type(1)` → `int`; `print(type(1))` → `<class 'int'>`.

**Ejercicio y resolución comentada**
```python
x = int      # innecesario: guarda la clase, no un valor
y = str
z = float
x = 2
y = 'pepe'
z = 8.5
type(x), type(y), type(z)
# (int, str, float)
```
- Después de `x = int`, `type(x)` da `type`; solo con `x = 2` da `int`.
- En Python no se declara el tipo; la variable adopta el del valor y puede cambiar.
- Indicar tipos es opcional ("efectos visuales"); en funciones es habitual indicar el tipo esperado. Hay validadores que comprueban tipos, pero es un tema avanzado y no es automático.
- `type(x), type(y), type(z)` con comas forma una tupla, de ahí los paréntesis (complementario).

### Avisos y errores frecuentes
- Sobrescribir `print` (u otra función) con un valor.
- Variable no definida porque la celda no se ha ejecutado; el estado depende del orden de ejecución.
- No confundir `None` con `0`.
- `x = int` no declara el tipo: asigna la clase.
- En Colab, el inspector de variables puede estar desactualizado y afectar al rendimiento.
- El profesor subraya que, en el trabajo real, los notebooks no siempre quedan documentados: usar Markdown.

### Útil para el trabajo final
- **Ej1:** indicar el tipo esperado en los argumentos de las funciones es habitual pero opcional; documentar el notebook con celdas Markdown (títulos `#`); asegurarse de que el notebook se ejecuta de arriba abajo.
- **Ej2:** `print` con varios valores y el `sep` por defecto para las frases comparativas.
- **Ej3:** nada útil en esta clase aparte de documentar el notebook en Markdown.
- **Ej4:** solo la distinción `None` frente a `0`.
- **Ej5:** nada útil en esta clase.

**Puntos abiertos:** sesión y fecha (la transcripción habla de "primera clase", las capturas muestran 26/10/2026); `Ctrl+M B` dos veces en Colab; extensión "Pylands" (probablemente Pylance); "Shift-up" en VS Code (probablemente `Shift+Tab`); frase incompleta sobre pasar de entero a float sin cambios; frase truncada sobre booleanos "1 o 0"; "lenguaje de tipado" (probablemente "de marcado"); fragmento sobre arrays de NumPy más rápidos que las listas (no tratado como materia); convención de nombres y tipos parcialmente audible; resultado de `d = 1 + a` no mostrado.

---

## Clase 3 · Listas, tuplas y diccionarios en Python (inicio de los condicionales)
**Tema:** tipos compuestos (listas, tuplas, diccionarios), mutabilidad, referencia frente a copia, desempaquetado e introducción a los condicionales.

### Qué se enseñó

**Repaso**
- Operadores aritméticos (`%` resto, `**` potencia), relacionales y lógicos (`>`, `<`, `==`, `>=`, `<=`, `!=`, `is`, `is not`, `and`, `or`, `not`, `in`, `not in`).
- Funciones integradas: conversiones de tipo (casts), `round`, `print`, `input`; módulos `math` y `random`.
- Strings: métodos `strip`, `split`, `join`, `replace`, concatenación con `+`; son inmutables (hay que reasignar el resultado).
- f-strings ("una de las cosas que más vas a usar a lo largo del curso"): lo que va entre llaves se evalúa.
```python
x = 7
y = 567*x + 5      # 3974
f"El valor de x es {x}, y el valor de y es {y}"
a = 1
print(f"a mas 1 es: {a+1}")   # a mas 1 es: 2
```
- Indexación desde 0; `-1` es el último; `seq[start:end:step]`, `end` excluido. Con `s = '123456789'`: `len(s)` → 9, `s[2:-1:2]` → `'357'`, `s[::2]` → `'13579'`, `s[::-1]` → `'987654321'`, `s[-3:]` → `'789'`.

**Listas**
- `[]` o `list()`; ordenadas y mutables; admiten tipos mezclados y listas anidadas. `z = [x, y]`; `z[0][0]` → `'perro'`; `z[1][:5]` → `[1, 2, 3, 4, 5]`; cada índice actúa sobre el resultado del anterior (`z[0][0][0]` → `'p'`).
- `range(n)`, `range(m, n)`, `range(m, n, s)`; el final se excluye. `range(10)` no crea los valores; `list(range(10))` sí. `list(range(0, 100, 10))` → de 0 a 90.
- `len`, `min`, `max`, `sum`; `+` concatena creando una lista nueva; `*` desempaqueta un nivel: `[*a, *b]`.
- `in` / `not in`: `'coche' in names` → `True`, `'Coche' in names` → `False`. Pueden ser la condición de un `if` o un `while`.
- `max`/`min` de strings usan orden lexicográfico (ASCII, mayúsculas antes que minúsculas). `max(['1','94','93','1000'])` → `'94'`. Parámetro `key`: `key=len` compara por la longitud.
- `lista.sort()` ordena in place (por defecto ASCII); `sort(key=len)`; `sort(reverse=True)`; `sort(key=str.lower)` ignora mayúsculas. `sorted(lista)` devuelve una lista nueva y no altera la original. `sort()` devuelve `None` (complementario).
- `append(x)` añade un elemento (una lista queda anidada); `extend(otra)` añade los elementos; `pop()` elimina y devuelve el último, `pop(i)` el del índice `i`. Los tres modifican la lista en el propio objeto. `append` se usa mucho para acumular valores en bucles.
```python
list_1 = [1, 1, 4, 8, 7]
list_2 = [10, 11, 12]
list_1.append(list_2)   # [1, 1, 4, 8, 7, [10, 11, 12]]
# (restableciendo list_1)
list_1.extend(list_2)   # [1, 1, 4, 8, 7, 10, 11, 12]
list_1.pop(2)           # devuelve 4
```
- Referencia frente a copia: `list_b = list_a` hace que las dos apunten a la misma lista; `list_a.copy()` crea una copia independiente. `.copy()` es superficial (complementario).

**Tuplas**
- `(1, 2, 3)` o `tuple([1, 2, 3])`; inmutables: `t[0] = 7` → `TypeError: 'tuple' object does not support item assignment`. Sin `pop`/`append`. `del t` borra el nombre. Indexación y slicing como en las listas. `(27,) * 5` repite (una tupla de un elemento necesita la coma). Se usan para devolver varios resultados de una función.

**Desempaquetado**
```python
a, b, c = 1, 2, 3
primero, *_ = 1, 2, 3, 4          # _ = [2, 3, 4]
primero, *_, ultimo = 'uno', 'dos', 'tres', 'cuatro', 'cinco'
```
- Un número de variables distinto del de valores da error. `_` es el nombre convencional para lo que no interesa. Solo un `*` por asignación y siempre queda como lista (complementario).

**split y join**
- `s.split()` separa por espacios y devuelve una lista; `"sep".join(lista)` une con `sep`. `"_".join(file_name.split())` equivale a `file_name.replace(" ", "_")`. `replace` devuelve un string nuevo.

**Diccionarios**
- Pares clave:valor; según el profesor, la estructura más rápida de consultar. `{}` o `dict()`; `d['Clave'] = 'Valor'` añade; `d['Clave']` consulta. Valores de cualquier tipo (listas, tuplas, otros diccionarios, arrays, data frames).
- `1` y `'1'` son claves distintas; clave inexistente → `KeyError`; sin slicing; las listas no pueden ser claves; claves únicas.
- `dict([('nombre', 'Juan'), ('edad', 56)])` → `{'nombre': 'Juan', 'edad': 56}` (útil para construir diccionarios en bucles).
- Operaciones: `clave in d` (comprueba claves); `d.get(clave, "mensaje")` evita `KeyError`; `d.pop(clave)`; `d1.update(d2)` (modifica `d1`); `{**d1, **d2}` (nuevo); `d.clear()`. Se mencionaron los métodos `keys`, `values`, `items`.
- `{}` vacío es un diccionario, no un set. Set: "lista con valores únicos", con llaves, se verá más adelante.
- Ejercicio: nombre → diccionario interior con `'edad'` y `'aficiones'` (más legible que `[24, 'leer']`); precio total `print(f"El precio total es {dicto[producto] * cantidad} euros")`.

**Condicionales (inicio)**
- Bloques por indentación; diapositiva: 4 espacios por nivel; el profesor usó 2 en Colab, funciona siempre que sea coherente.
- `if condicion:` (termina en `:`), `else:`, `elif`; solo se ejecuta la primera rama verdadera.
```python
y = int(input("Dime un numero"))
if x > y:
    print("x>y")
elif x < y:
    print("x<y")
else:
    print("x=y")
```
- `int(...)` es necesario porque `input` devuelve un string; `int('perro')` falla ("invalid literal").

### Avisos y errores frecuentes
- `new_tickers = tickers` no copia: cambiar `new_tickers[0]` cambia `tickers[0]`. Usar `.copy()`.
- `lista_b = lista_a.sort()` deja `lista_b` como `None` (complementario); usar `sorted`. `list.sort(key=len)` no funciona: se aplica a una lista concreta.
- La ordenación de strings por ASCII pone `'Paco'` antes que `'a'`; los números en string se comparan lexicográficamente (`'94'` > `'1000'`).
- `in` y las claves de diccionario distinguen mayúsculas (`'Leche'` ≠ `'leche'`); normalizar con `.lower()`.
- Los strings y `replace` no modifican el original.
- Comparar `int` con `str` da error; convertir el resultado de `input`.
- Mezclar espacios/tabulaciones o anchos distintos en el mismo bloque da `IndentationError` (complementario).
- Empates en `max`/`min` con `key`: se devuelve el primero encontrado (complementario, contradice el desempate por ASCII que mencionó el profesor).

### Útil para el trabajo final
- **Ej1:** f-strings y `round` para formatear resultados; `if/elif/else` para `categorizar_volatilidad`; devolver varios valores como tupla.
- **Ej2:** lista de tickers (ejercicio de clase con `SAN`, `TSLA`, etc.); `in`/`not in` para validar si el ticker ya se ha pedido; `.lower()`/normalización de texto; `strip`/`split` sobre el `input`; `int(input(...))` porque `input` devuelve un string; f-strings e `if/elif/else` para las frases comparativas; diccionario ticker → resultado.
- **Ej3:** slicing e indexación (`[-1]`, `[start:end]`) y operadores relacionales/lógicos; nada de pandas.
- **Ej4:** nada específico; solo `len`/`sum` como idea de contar.
- **Ej5:** diccionarios (por ejemplo para las cabeceras con el `User-Agent`); `replace`/`join` para limpiar nombres de archivos CSV sin espacios.

**Puntos abiertos:** desempate en `max`/`min` con `key` (ASCII frente al primero encontrado); qué quiso decir el profesor con `lista_b = lista_a.sort()`; solución exacta de los impares (`range(1, 101, 2)` o `lista[1::2]`); el término "mappings" para el desempaquetado; `{*d1}` y `**d1` fuera de un diccionario (reconstrucción); los enunciados de los ejercicios de diccionarios no están en las diapositivas; frase truncada sobre tipos válidos como clave; plan para la clase siguiente; plazo de la respuesta por correo.

---

## Clase 4 · Condicionales, bucles y funciones en Python
**Tema:** condicionales con validación de `input`, bucles `for`/`while` con `break`/`continue`, y funciones (argumentos, ámbito, retorno múltiple, valores por defecto, `lambda`).

### Qué se enseñó

**Condicionales**
- La indentación delimita los bloques; no existe un "fin de if": el bloque acaba al volver al nivel anterior. Diapositiva: 4 espacios; el profesor dijo 2 o 4.
- `elif` comprueba condiciones en secuencia; el `else` final solo se ejecuta si no se ha cumplido ninguna.
- Una variable definida dentro de un `if` que no se ejecuta no queda definida.
- Ejercicio de la edad, versión final:
```python
edad_raw = input("Introduce tu edad: ")
if edad_raw is not None and not(edad_raw == ''):
    edad = int(edad_raw)
    if edad < 0:
        print("No es valido")
    elif edad >= 0 and edad < 18:
        print("Eres menor de edad")
    else:
        print("Eres mayor de edad")
else:
    print("Esto es nulo")
```
- `input()` siempre devuelve `str`; `int("")` → `ValueError: invalid literal for int() with base 10: ''`.
- Ejercicio 2 (positivo/negativo/cero) con el mismo esquema (`numero_raw`, `numero`).
- `try/except` (adelanto):
```python
try:
    numero = int(numero_raw)
except:
    raise Exception("Esto es un error, no es un numero")
```
  `Exception` va con mayúscula por ser una clase; el traceback muestra el `ValueError` original y el nuevo. Es preferible indicar el tipo, `except ValueError:` (complementario).
- Ejercicio 3 (accesos): `can_access = personas_con_acceso.get(nombre, False)`; `elif nombre in personas_con_acceso` distingue "acceso denegado" de "no es de la empresa". `.get(clave, valor_por_defecto)` devuelve el valor por defecto, de cualquier tipo, si la clave no existe. Añadir una persona: `diccionario[nueva_persona] = valor` (no hay `append` en los diccionarios).
- Truco de Colab: `Ctrl+D` selecciona las siguientes apariciones de un nombre.

**Bucles**
- `for variable in iterable:` (range, lista, tupla, string, diccionario). Iterar un diccionario da las claves; `for key, value in x.items()` da los pares; `.keys()` equivale a iterar el diccionario. Las listas anidadas necesitan dos `for`.
- `enumerate(lista)` da índice (desde 0) y valor; `zip(a, b)` recorre dos listas en paralelo; `reversed('perro')` recorre al revés; `sorted()` se mencionó pero no se demostró.
- `while condición:` evalúa la condición al principio de cada pasada. `x += 1` equivale a `x = x + 1`; existen `-=` y `*=`.
- `break` termina el bucle; `continue` salta a la iteración siguiente. Uso típico de `continue`: en un bucle con `try/except` que procesa una lista, registrar el valor que falla y continuar.
- `while True:` sin `break` es un bucle infinito; hay que interrumpirlo a mano.
- Ejercicios: múltiplos de 2 y 7 hasta 1000 (`range(1, 1001)`, `i % 2 == 0 and i % 7 == 0`, el último es 994); palabras con `len > 3` que empiezan por "a" (`elemento.lower()[0] == 'a'`, o `startswith('a')`); capicúa con `numero_string == numero_string[::-1]`. `1_000_001`: el `_` solo facilita la lectura.

**Funciones**
```python
def nombre_de_la_funcion(argumento_1, ..., argumento_n):
    '''Docstring'''
    Bloque de codigo
    return <Valor>
```
- Sin `return` la función devuelve `None`. Se llama con paréntesis.
- Argumentos posicionales (por orden) o nombrados (`funcion_3(num2=1, num1=2)`, orden libre). Falta un argumento obligatorio → `TypeError: funcion_3() missing 1 required positional argument: 'num1'`.
- Las variables globales (fuera de funciones) se usan dentro y fuera; las locales solo existen dentro. Crear globales dentro de una función (`global`) es una mala práctica.
- `return z, y, 2, 3` devuelve una tupla; `a, b, *_ = funcion_7(2)` desempaqueta.
- Argumentos por defecto: primero los obligatorios, los que tienen valor por defecto al final (ejemplo `y = m·x + n` con `m=5`, `n=10`).
- `lambda`: `cuadrado_2 = lambda x: x**2`; útil como `key`: `lista.sort(key=lambda x: x[1])`.
- Ejercicios resueltos:
```python
def saludo_personalizado(nombre, mensaje="¡Hola!"):
    print(f'{mensaje} {nombre}')

def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area

def dividido_entre_dos(numero):
    contador = 0
    while numero < 1_000_000:
        numero *= 2
        contador += 1
    return contador        # dividido_entre_dos(5) -> 18
```
  `1e6` da el mismo resultado que `1_000_000`.
- Validar que la entrada es un número con una flag:
  `flag = True`; `while flag:` → `flag = False`, se pide el `input`, se recorre cada carácter y, si alguno no está en `"1234567890."`, se vuelve a `flag = True`. Al profesor le pareció poco eficiente; alternativa: intentar `int(...)` dentro de un `while` hasta que la conversión tenga éxito.
- Para casa: precio con IVA (21 %); `calcular_interes_simple(capital_inicial, tasa_interes_anual, tiempo_años)` con interés = capital × tasa/100 × tiempo (tasa en %, mismo periodo que el tiempo, sin capitalización).

### Avisos y errores frecuentes
- `input()` nunca devuelve `None`, devuelve `""` (complementario); la comprobación `is not None` sola no basta, hay que comparar con `''`.
- Validar solo el vacío no basta: `"abc"` o `"12.5"` hacen fallar `int` (complementario).
- Dos `if` independientes en lugar de `elif` ejecutan dos ramas (con `-70` salía "No es válido" y "Eres mayor de edad").
- Límites: `> 0` deja el cero en la rama equivocada; usar `>= 0`. `range` excluye el final: 1001 para incluir 1000.
- `reversed(string)` devuelve un iterable, no un string: la comparación directa falla.
- `except:` sin tipo captura cualquier error y oculta problemas (complementario).
- Las variables locales no existen fuera de la función; evitar `global`.
- En la ordenación con `lambda x: x[1]` la diapositiva dice "primera letra", pero es la segunda.
- La validación por caracteres acepta `"1.2.3"` y rechaza negativos (complementario).
- Colab puede desconectarse y perder las variables; "ejecutar todo" ejecuta de arriba abajo.
- El profesor busca las excepciones en Google y prefiere, en esta fase, no depender de la IA para escribir código.

### Útil para el trabajo final
- **Ej1:** sintaxis de `def` con docstring y `return`; argumentos por defecto al final; `if/elif/else` con límites `>=` bien definidos para `categorizar_volatilidad`; devolver varios valores como tupla.
- **Ej2:** `while` con flag o con `try/except` alrededor de la conversión para repetir la petición hasta tener dos tickers válidos; `input()` devuelve `str` y el vacío es `""`; `break`/`continue`; `zip` para recorrer los dos tickers y los resultados en paralelo; `.lower()` para normalizar; f-strings y `elif` para las frases comparativas.
- **Ej3:** lógica con `and` y comparaciones; `for` con `enumerate`/`zip`; nada de pandas.
- **Ej4:** nada útil en esta clase aparte de los bucles genéricos.
- **Ej5:** `try/except` para tratar los fallos de la petición (el PDF indica que la Clase 11 lo aplica con `raise_for_status`); `continue` para saltar elementos que no se pueden procesar.

**Puntos abiertos:** 2 o 4 espacios de indentación; plazo de los ejercicios de condicionales; respuesta truncada sobre el doble `if`; qué poner en el `else` final del ejercicio 2; código completo de la parte 2 del ejercicio 3 ("Acceso concedido" frente a "Persona añadida"); iteración de los valores del diccionario (probablemente `.values()`); `reversed` sobre un diccionario; `sorted()` no demostrado; `lambda x: x[1]` ordena por la segunda letra; palabra clave `global` no audible; valor del ejercicio 3 (1 310 720, de la diapositiva); ejercicios 4 a 7 no resueltos, 6 y 7 ausentes de las diapositivas.

---

## Clase 5 · Funciones, módulos y librerías en Python; introducción a los arrays de NumPy
**Tema:** Resolución de ejercicios de funciones con cálculo financiero, creación e importación de módulos propios, instalación de librerías y primeros pasos con arrays de NumPy.

### Qué se enseñó

**Preparar VS Code**
- `Open Folder` para abrir la carpeta del curso; elegir el entorno en la esquina del notebook (el de Anaconda se llama `base`, equivalente al "conectar" de Colab).
- Desactivar el autocompletado con IA: `Ctrl+Shift+P` → Settings → buscar `autocomplete` y `suggest`; desactivar las sugerencias en línea (inline suggest).

**Repaso (clase 4)**
- La indentación marca los bloques (4 espacios por nivel); `if condicion:` termina siempre en `:`.
- Bucles `for` y `while`, con `zip` y `enumerate`; `break` detiene el bucle, `continue` salta parte de la iteración.
- Funciones con o sin argumentos, pasados por nombre (`x=...`) o por posición; variable global vs local; argumentos con valor por defecto; `lambda` (funciones de una línea).

**Ejercicios de funciones resueltos**
```python
def precio_con_iva(precio):
    iva = 0.21                     # IVA "en tanto por 1"
    return precio * (1 + iva)
precio_con_iva(10)                 # 12.1

def calcular_interes_simple(capital_inicial, tasa_interes_anual, tiempo_anios):
    return capital_inicial * (tasa_interes_anual / 100) * tiempo_anios
calcular_interes_simple(1000, 5, 10)   # 500.0

def convertir_dolares_a_euros(cantidad_dolares, tipo_cambio=0.85):
    return cantidad_dolares * tipo_cambio
convertir_dolares_a_euros(78)      # 66.3
```
- Interés simple: I = C · r/100 · t (los intereses no se reinvierten).
- Valor futuro con interés compuesto: VF = C · (1 + r/100)^n. Ejemplo: 1000 € al 5 % durante 2 años da 1102,5 (1.er año 1050, 2.º año 52,5 más). El interés simple en los mismos 2 años da 1100; la diferencia de 2,5 es el interés de los intereses.
- Poner el tipo en una variable dentro de la función permite cambiarlo en un solo sitio.

**Scripts, módulos y librerías**
- Un `.ipynb` es un notebook de Jupyter; un script es un archivo de texto como `main.py`, que se ejecuta con el botón play o con `python main.py` en la terminal. Se ejecuta de arriba abajo.
- Cualquier archivo `.py` es un módulo. Formas de importar:

| Forma | Efecto |
|---|---|
| `import math` | se usa `math.cos(...)` |
| `import math as m` | lo mismo con alias: `m.cos(...)` |
| `from math import cos, pi` | solo esas funciones, usadas directamente |
| `from math import *` | **no hacerlo nunca** |

- `cos(pi)` da −1 (radianes).
- `Ctrl` + clic en el nombre de una función o módulo lleva al código fuente (requiere la extensión Python de Microsoft, con Pylance).
- `os.getcwd()` indica la carpeta de trabajo actual.
- Módulo propio: sin el archivo, `import mi_modulo` da `No module named 'mi_modulo'`. Se crea `mi_modulo.py`, se guarda (`Ctrl+S`) y se importa:
```python
# mi_modulo.py
def saludar():
    saludo = "Hola"
    print(saludo)
    return saludo

def sumar(a, b):
    return a + b
```
```python
import mi_modulo
mi_modulo.saludar()        # imprime Hola y devuelve "Hola"
mi_modulo.sumar(10, 3)     # 13
from mi_modulo import sumar, saludar   # alternativa
```
- En un módulo pueden ir funciones, variables globales o cualquier código.
- Ejercicio: copiar las siete funciones de la clase 4 en `funciones_clase_4.py` e importar solo dos:
```python
from funciones_clase_4 import calcular_interes_simple, convertir_dolares_a_euros
calcular_interes_simple(1000, 5, 1)   # 50.0
convertir_dolares_a_euros(100)        # 85.0
```
- Explorar una librería: ir a la documentación oficial (la API es el conjunto de formas de acceder a las funcionalidades); la IA ayuda, pero puede no conocer las versiones recientes; para algo crítico, confirmarlo en la documentación.
- Instalar librerías desde el notebook (el `!` ejecuta un comando de terminal):
```python
!pip install nombre_libreria
!python -m pip install nombre_libreria   # si pip no se reconoce
```
- Después de instalar puede ser necesario reiniciar la sesión para que funcione el `import`.

**Introducción a NumPy**
- Convención: `import numpy as np`. A partir de aquí, los números y vectores pasan a ser arrays de NumPy; las listas quedan para texto y otros usos.
- `%timeit` mide tiempos: multiplicar por 2 una lista de 10 millones de elementos tardó unos 1,82 s; con el array, mucho más rápido. Ventajas: rapidez, cálculo vectorial, operaciones ya definidas.
- Un array tiene longitud fija, todos los elementos del mismo tipo y puede redimensionarse sin cambiar el número total de elementos.
- Propiedades: `dtype` (p. ej., `float64`), `ndim` (número de ejes), `shape` (p. ej., `(4, 2)`), `size` (total de elementos, p. ej., 8).
- Operaciones elemento a elemento: multiplicar por un número afecta a todos los elementos; sumar dos arrays con las mismas dimensiones los suma posición a posición.
- Creación: `np.array([1, 2, 3])`, `np.array([[...], [...]])` (2D), `np.zeros((3, 6))` (forma en tupla), `np.ones((2, 3, 4))`, `np.empty(...)` (sin inicializar), `np.arange(0, 15)` (de 0 a 14, admite paso decimal), `np.linspace(0, 10, 100)` (100 puntos uniformes).
- `reshape`: `np.arange(21).reshape(3, 7)`; con `-1` NumPy calcula la dimensión (`reshape(3, -1)` → `(3, 7)`; `reshape(4, -1)` da error). La forma solo cambia si se guarda: `array = array.reshape(3, 7)`.
- Ejes: 1D tiene `axis 0`; 2D, filas y columnas; 3D se lee como (matrices, filas, columnas). El `size` es el producto de los números de la forma.
- Indexación 1D con `arr = np.array([1, 2, 3, 4, 5])`: `arr[0]` → 1, `arr[-1]` → 5, `arr[1:4]` → `[2, 3, 4]`, `arr[0:5:2]` → `[1, 3, 5]`. Forma general `[inicio:fin:paso]`; el fin nunca se incluye.
- 2D/3D: `array_2d[0, 0]` (o `[0][0]`); 3D `[matriz, fila, columna]`.
- Slicing y forma: un índice entero elimina la dimensión; un intervalo la mantiene (`a[2]` → `(3,)`, `a[2:, :]` → `(1, 3)`).
- Asignación por slice: `arr[0:4] = 100`.
- **Vista vs copia:** un slice es una referencia al original.
```python
array_1 = np.arange(10)
array_slice = array_1[4:7]
array_slice[0] = 50              # el original también cambia
array_slice = array_1[4:7].copy()   # lo aísla
```
- **Máscaras booleanas:** array de `True`/`False` que se usa como filtro.
```python
arr = np.arange(10)
mascara = arr > 5
arr[mascara]                     # [6 7 8 9]
datos[nombres == "Pepe"]         # la máscara de un array filtra otro de la misma longitud
```
- `np.argwhere` sobre la máscara da las posiciones donde se cumple la condición.
- (complementario) Ejemplo: `tickers[volatilidad > 0.30]` devuelve los tickers con volatilidad superior a 0,30.

### Avisos y errores frecuentes
- No usar nunca `from math import *`: no se sabe qué entra y (complementario) puede sustituir nombres propios sin avisar.
- Evitar `ñ` y tildes en los nombres (`años`): usar solo el alfabeto inglés.
- Un nombre de módulo importable no puede tener espacios (`funciones_clase_4.py`).
- El módulo tiene que estar guardado y en la carpeta donde Python lo busca; comprobarlo con `os.getcwd()`.
- Si `pip` no se reconoce, usar `python -m pip`; puede ser necesario reiniciar la sesión después de instalar.
- Un `while True` sin condición de parada puede bloquear la máquina en local.
- `reshape` no modifica el array si el resultado no se reasigna.
- `np.empty` no queda vacío: trae la basura que haya en memoria.
- Un array no se amplía después de crearlo.
- En principio no se opera entre arrays de tamaños distintos.
- Un slice de un array es una vista: modificarlo modifica el original. Usar `.copy()`.
- (complementario) `np.linspace` incluye los dos extremos; `np.arange` excluye el fin, como `range`.
- (complementario) En la fórmula del VF, el tipo y el periodo tienen que coincidir (anual/anual).

### Útil para el trabajo final
- **Ej1:** es la clase base. Crear `finanzas_utils.py` como `mi_modulo.py` (funciones con `def`/`return`, guardar el archivo), ponerlo en la carpeta de trabajo (`os.getcwd()`) e importarlo en el notebook con `import finanzas_utils` o `from finanzas_utils import calcular_retorno, ...`. El ejercicio `funciones_clase_4.py` sigue el mismo patrón. Las máscaras y condiciones ayudan en `categorizar_volatilidad`.
- **Ej2:** repaso de `while` y `break` para pedir tickers en bucle; `print(f"...")` con f-strings para frases generadas por código. Nada sobre yfinance.
- **Ej3:** máscaras booleanas como base para seleccionar los días de cruce. Nada sobre medias móviles ni `shift`.
- **Ej4:** nada específico.
- **Ej5:** `!pip install` / `!python -m pip install` si falta una librería (p. ej., `requests`). Nada sobre scraping.

**Puntos abiertos:** no se captó la corrección de la prueba en directo del valor futuro (lo esperado es 1102,5); confirmar si el ejercicio asume siempre periodos anuales; falta confirmar en el notebook el nombre real del archivo del módulo (`funciones_clase_4.py`) y de la librería instalada ("fusi busi", quizá `fuzzywuzzy`); no quedó registrada la velocidad de NumPy frente a la lista ("100 veces" o "10 veces"); la convención de la forma 3D se describió de maneras distintas; no se nombró la función aleatoria (probablemente `randn`); no quedó claro si hay examen.

---

## Clase 6 · NumPy: operaciones, broadcasting y funciones estadísticas; introducción a Pandas
**Tema:** Operaciones con arrays (escalares, broadcasting, funciones matemáticas y estadísticas) e introducción a Pandas: Series, DataFrame, lectura de CSV, selección, filtros, asignación y eliminación.

### Qué se enseñó

**Repaso y ejercicios pendientes**
- Atributos: `dtype`, `shape`, `ndim`, `size` (`shape = (4, 2)` → `size = 8`). Creación con `np.array`, `np.zeros`, `np.ones`, `np.empty`, `np.arange`, `np.linspace`. Slice = vista; `.copy()` para aislar.
- Vector de 1 a 10 de tres maneras:
```python
a1 = np.array([1,2,3,4,5,6,7,8,9,10])
a2 = np.arange(1, 11)          # límite superior exclusivo
a3 = np.linspace(1, 10, 10)    # 10 puntos entre 1 y 10 (floats)
```
- Matriz 2D: `np.empty((5, 6))`; `np.empty(5, 6)` da error porque el segundo argumento sería el tipo. Dimensiones siempre en tupla.
- Matriz 3×3×3 `A` (valores de 1 a 27): `A[0]` es la primera capa; `A[1, 0, 1:]` da `[11, 12]`. Para modificar capas sin afectar a `A`:
```python
a1 = A[0].copy(); a2 = A[1].copy(); a3 = A[2].copy()
a1[1, 1] = 0; a2[1, 1] = 0; a3[1, 1] = 0
```

**Operaciones con escalares y broadcasting**
- Un array con un escalar opera elemento a elemento: `array * 2`, `array - 1`, `1 / array`, `array ** 2`, `array + 5`.
- Broadcasting: operar arrays de formas distintas "estirando" las dimensiones de tamaño 1. Regla: en cada dimensión el tamaño es igual o es 1.
- Ejemplos: `np.arange(3) + 5` → `[5, 6, 7]`; `np.ones((3,3)) + np.arange(3)` → cada fila `[1, 2, 3]`; `np.arange(3).reshape((3,1)) + np.arange(3)` → `[[0,1,2],[1,2,3],[2,3,4]]`. `(1,3) + (3,1)` da `(3,3)`.
- (complementario) Las formas se alinean por la derecha; `(3,)` se comporta como `(1,3)`.

**Funciones matemáticas (elemento a elemento)**
- `abs`/`fabs`, `sqrt`, `square`, `exp`, `log`/`log10`/`log2`/`log1p`, `ceil`/`floor`, `rint`, `modf`, `isnan`, `isfinite`/`isinf`.
- `np.sin(np.linspace(0, 2*np.pi, 5))` da ≈ 0, 1, 0, −1, 0, con valores del orden de 10⁻¹⁶ en lugar de 0 (error de coma flotante).

**Métodos estadísticos de los arrays**
- `sum`, `mean`, `median`, `std`, `var`, `min`, `max`, `argmin`, `argmax`, `cumsum`, `cumprod`.
- Con `np.arange(6)`: `sum()` → 15, `mean()` → 2,5, `cumsum()` → `[0, 1, 3, 6, 10, 15]`, `cumprod()` → todo 0 (el primer elemento es 0).
- El profesor dijo que `cumsum` y `cumprod` serán útiles para calcular rendimientos.
- (complementario) `np.median(a)` y `np.quantile(a, q)` se usan como funciones.
- (complementario) **`np.std` y `np.var` usan por defecto el divisor n (`ddof=0`, población); con `ddof=1` usan n − 1 (muestra). El `.std()` de Pandas usa por defecto n − 1**, por lo que pueden dar valores distintos con los mismos datos.
- (complementario) Rentabilidad acumulada: `np.cumprod(1 + r)`; `cumsum(r)` es solo una aproximación.

**Ejercicios de NumPy**
- Ej. 1: `np.arange(100).reshape(10, 10)`, multiplicar la fila 0 por 5, `.mean()` y `.std()` de esa fila.
- Ej. 2: cuantiles:
```python
r = np.random.rand(100)          # uniforme en [0, 1)
q95 = np.quantile(r, 0.95)       # el cuantil recibe una fracción
r[r >= q95]                      # ~5 valores
```
- Ej. 3:
```python
def sumar_negativos(matriz):
    negativos = matriz[matriz < 0]     # devuelve 1D, sirve para cualquier ndim
    if negativos.size == 0:
        return "No hay negativos"
    return negativos.sum() * -1        # o np.abs(negativos).sum()
```

**Pandas: Series**
- `import pandas as pd` (convención; Pandas usa NumPy por debajo).
- `pd.Series([...])` (índice 0, 1, 2…, `dtype` inferido), `pd.Series(valores, index=['a','b',...])`, o a partir de un diccionario (claves = índice).
- `.values` (array de NumPy), `.index` (objeto `Index`).
- Selección por etiqueta (`serie2['b']`), por posición/slice o por máscara (`serie1[serie1 > 3]`).
- `.mean()` y `np.mean(serie)`; multiplicar por un número afecta a todos los valores.
- `in` comprueba el índice, no los valores.
- El índice se cambia asignando una lista completa; `serie.index[0] = ...` da error (el `Index` es inmutable).
- `serie.name = 'frutas'`: el nombre aparece en los gráficos y pasa a ser el nombre de la columna en un DataFrame.

**Pandas: DataFrame**
- Estructura 2D con índice de filas y de columnas; cada columna es una Series.
- Creación: diccionario de listas (clave = columna), lista de diccionarios (cada uno una fila), `pd.DataFrame()` vacío con columnas por asignación (`df['player'] = ...`), o a partir de un array:
```python
pd.DataFrame(np.arange(1, 26).reshape(5, 5), index=np.arange(1, 6), columns=np.arange(1, 6))
```
- Renombrar columnas asignando una nueva lista de nombres.
- Lectura:
```python
football_stats = pd.read_csv('./data/Fullmetadata.csv', index_col='player_id')
```
- Inspección: `.head()` (5 por defecto; `head(3)`), `.info()` (recuento de no nulos y tipos), `.shape` (sin contar el índice), `.describe()` (recuento, media, desviación estándar, mínimo, cuartiles, máximo), `.values` (`dtype=object` si mezcla texto y números).
- Ordenar: `df.sort_index()`, `df.sort_index(axis=1)` (columnas por orden alfabético), ordenar por columna con `ascending=False` (método probablemente `sort_values`).
- `dir(objeto)` lista los métodos; los que empiezan por `_` son internos.
- `football_stats['goals'].value_counts()` cuenta cuántas veces aparece cada valor.
- `df[['player_name', 'goals']]` → DataFrame; `df['goals']` → Series.

**Indexación, asignación y eliminación**
- `df['col']`, `df[['a','b']]`, `df.col`. `df[...]` selecciona columnas, no filas.
- `loc` por etiqueta (`df.loc['f1']`, `df.loc[:, 'c1']`, `df.loc['f1', 'c1']`), `iloc` por posición (`df.iloc[1:4, :]`).
- Filtro: `numeros[numeros.pares > 2]` elimina filas enteras.
- Nueva columna: `numeros['primos'] = [1, 3, 5, 7, 11]` (misma longitud). Una celda: algo como `numeros.iloc[1, 2] = 0`. Con filtro: `numeros[numeros.pares > 2] = -1`.
- Eliminar: `del numeros['primos']`; `numeros = numeros.iloc[:, :-1]`; eliminar indicando el eje (0 = filas, 1 = columnas), probablemente con `drop`; `inplace=True` modifica el propio DataFrame.

**Colab**
- Arrastrar archivos al panel (se borran cuando termina el entorno) o montar Drive: `from google.colab import drive; drive.mount('/content/drive')`.

### Avisos y errores frecuentes
- `np.empty(5, 6)` da error: la forma va en tupla. El atributo es `.dtype`, no `.type`.
- `np.empty` trae valores arbitrarios.
- `cumprod` de un array que empieza en 0 da todo ceros.
- Broadcasting con `(1,50)` y `(50,1)` da 50×50: el resultado crece mucho.
- (complementario) `np.std` (ddof=0) y `.std()` de Pandas (n − 1) dan valores distintos.
- Usar el propio array como filtro dentro de bucles puede dar problemas si el array se modifica.
- "De 0 a 100" son 101 elementos y no caben en 10×10.
- Importar con un alias distinto de `pd`/`np` dificulta la lectura.
- La ruta del CSV tiene que incluir la carpeta (`./data/...`).
- El tipo inferido por `read_csv` puede dar problemas, por ejemplo con fechas.
- Un índice de Pandas no tiene por qué ser único.
- `numeros.iloc[1:4, :][numeros.pares > 2]` genera `UserWarning: Boolean Series key will be reindexed…`; (complementario) se evita filtrando el slice con su propia máscara.
- Asignar con filtro booleano escribe el valor en todas las columnas de las filas seleccionadas.
- Sin reasignar ni `inplace=True`, el DataFrame original no cambia.
- (complementario) CSV en formato español: `sep=';'` y `decimal=','`.

### Útil para el trabajo final
- **Ej1:** `calcular_volatilidad` exige desviación estándar muestral (n − 1): con NumPy usar `np.std(x, ddof=1)` (complementario), o `.std()` de una Series de Pandas, que ya usa n − 1 (complementario). `.mean()` para medias.
- **Ej2:** los mismos `.std()` / `.mean()` para la volatilidad anual y de diciembre; `in`/máscaras para validar.
- **Ej3:** `pd.read_csv(..., index_col=...)`, `head`, `info`, `describe`; filtros booleanos y `loc`/`iloc` para seleccionar los días de cruce.
- **Ej4:** `pd.read_csv` e `.info()` (recuento de no nulos) para inspeccionar; `isnan` existe en NumPy. Nada sobre `reindex`, `ffill` ni `resample`.
- **Ej5:** `value_counts()` para contar valores en una columna; `df[['a','b']]` para seleccionar columnas; `head`/`info`/`describe` para explorar la tabla leída. Pandas lee y escribe CSV, Excel, etc.

**Puntos abiertos:** si `(3,)` se interpreta como `(3,1)` (diapositiva) o como `(1,3)` (reglas de NumPy); la regla de la diapositiva "misma longitud en al menos una dimensión" contradice el ejemplo `(1,3) + (3,1)`; el ejemplo 3D de broadcasting no es claro; en el Ej. 1 de NumPy no quedó claro si la media y la desviación son del vector original o del multiplicado; Ej. 2 con 100 o 1000 posiciones; los nombres `sort_values` y `drop` se dedujeron; las cifras del `value_counts` no son fiables; fechas: fin de las clases el 6 o el 7 de diciembre y entrega del proyecto en la "segunda semana de enero" ("viernes 8").

---

## Clase 7 · Pandas: reindexación, alineación, combinación, agrupación y visualización
**Tema:** Cierre del bloque de Pandas: reindexación y relleno de nulos, alineación por etiqueta, gráficos rápidos, `apply`, combinación de DataFrames, `groupby`/`agg` y tablas dinámicas.

### Qué se enseñó

**Repaso**
- Eje 0 = filas (índice); eje 1 = columnas (cabecera). El tipo de datos es por columna.
- `pd.read_*` lee portapapeles, CSV, Excel, Feather, HDF, **HTML**, Iceberg, JSON, ORC, Parquet, Pickle, SAS, SPSS, SQL y XML.
- Inspección: `head()`, `info()`, `shape`, `describe()`, `index`, `columns`, `values`, `sort_index()` (con `axis=1` para columnas), `sort_values(by=..., ascending=...)`.
- Acceso: la posición 0 es la primera y −1 la última; `df['col']`, `df.col`, `df[['a','b']]`; `df.loc[filas, columnas]` (primero filas, después columnas; `:` = todas); `df.iloc[1]`.
- Máscara: `df['numeros'] > 2` filtra las filas. Si se aplica después de un `iloc`, Pandas alinea la máscara por el índice y mantiene las filas cuyo índice está a `True`.
- Eliminar: `del`, `df = df.iloc[:, :-1]`, `df.drop('c1', axis=1)` (`axis=1` columnas, `axis=0` filas); sin `inplace` devuelve una copia; con `inplace=True` modifica el propio DataFrame.

**Ejercicios con datos de fútbol**
- Expulsados: tarjetas rojas > 0 (2156 registros).
- Contar jugadores distintos con `value_counts`, `drop_duplicates`, `unique`.
- Condiciones compuestas con `&` (y) y `|` (o), no con `and`/`or`. Amarillas y 0 rojas: 11 188 registros.
- (complementario) Cada condición entre paréntesis: `(df.red == 0) & (df.yellow > 0)`.
- Un jugador que ha pasado por varios equipos aparece varias veces; para distinguir personas se usa el índice (identificador).

**Nota sobre series temporales**
- Al evaluar carteras hay que garantizar que no se usan datos futuros: un simple `-1` en un índice puede hacer que el algoritmo "vea el futuro". Según el profesor, es uno de los orígenes de los mayores problemas en los algoritmos de inversión.

**Reindexación**
- `reindex` cambia el orden o el conjunto de etiquetas; cada valor mantiene su etiqueta.
- Una etiqueta nueva sin datos queda como `NaN`.
- Devuelve una copia: `serie2 = serie1.reindex(...)` no modifica `serie1`. En cambio, `serie2 = serie1` apunta al mismo objeto; para duplicar se usa `.copy()`.

**Relleno de valores ausentes**

| Método | Comportamiento |
|---|---|
| `ffill` | propaga hacia delante el último valor conocido |
| `bfill` | propaga hacia atrás el valor siguiente |
| `nearest` | vecino más cercano; en caso de empate, según el profesor, toma el anterior |

```python
s.reindex(novo_indice, method='ffill')   # o 'bfill', 'nearest' (reconstrucción)
```
- Valores ausentes al final: `ffill` los rellena, `bfill` los deja vacíos. Al principio, al revés.

**Aritmética y alineación por etiqueta**
- Sumar Series/DataFrames alinea por etiqueta (índice y columna); una etiqueta presente solo en un lado → `NaN`.
- `df1 + df2` equivale a `df1.add(df2)`; los métodos admiten `fill_value`: `add(..., fill_value=0)` trata el lado ausente como 0. Con `mul(..., fill_value=0)` las etiquetas de un solo lado dan 0; el profesor dijo que para multiplicar tendría más sentido 1.
- `fill_value` solo actúa si existe al menos uno de los dos lados.

**Visualización rápida**
- `air_quality_no2.csv` se lee con `index_col=0, parse_dates=True` (fecha como índice).
- `df.plot()` dibuja una línea por columna; `df['station_paris'].plot()`, una sola. Donde hay `NaN` la línea se corta.
- Tipos con `df.plot.<tipo>`: área, barras, barras horizontales, caja, densidad, dispersión.
- Boxplot: mediana, Q1, Q3, IQR = Q3 − Q1, límite superior Q3 + 1,5 IQR; lo que queda fuera son outliers.
- `subplots=True` genera un gráfico por columna. Etiquetas y título con `set` (p. ej., `ylabel`), con LaTeX si se quiere; `fig.savefig(...)` guarda la figura.

**Sumas y medias por eje**
- `df.sum(axis=1)` por fila; `df.sum(axis=0)` por columna (eje 0 por defecto). Suma total: `df.to_numpy().sum()` o `df.values.sum()`. `np.mean` con `axis=1` por fila, `axis=0` por columna.

**`apply`**
- `df.apply(f, axis=1)` pasa cada fila como Series; `axis=0` (por defecto), cada columna. Admite `lambda`. Argumentos extra en `args=(...)`.
- Nueva columna: darle nombre; nueva fila: `.loc[nombre] = ...`.
```python
df.apply(lambda x: x.max() - x.min(), axis=1)   # por fila
df.apply(lambda x: x.max() - x.min(), axis=0)   # por columna
```

**Combinar DataFrames**
- Método fundamental: `concat` (también se mencionaron `join`, `merge`, `combine`, `append`).
- `pd.concat([df1, df2, ...])` apila filas en el orden de la lista; se pueden acumular DataFrames en una lista y hacer un único `concat` al final.
- `axis=1` los pone uno al lado del otro, alineando por el índice; las columnas repetidas quedan duplicadas, sin prefijo.
- `pd.concat([df1, df4], axis=1).reindex(df1.index)` mantiene solo las filas del primero; `join='inner'`, solo las comunes; `ignore_index=True`, `sort=False`.
- Series como fila: `to_frame().T` o `.loc[nombre] = serie`.
- Uniones al estilo SQL: `inner` (solo coincidentes), `left`, `right`, `outer` (todas, con `NaN`).
- (complementario) `DataFrame.append` se eliminó en Pandas 2.0; usar `concat`.

**Agrupación y tablas dinámicas**
- `df.groupby('Team')`, o por varios campos (equipo y posición); después se elige la columna y la operación (p. ej., media del peso). `agg` admite varias operaciones (media, mínimo, máximo, desviación estándar) o una función propia.
```python
pd.pivot_table(df, index='Team', columns='Position', values='Weight', aggfunc='mean')
```
- Combinación sin datos → `NaN`. Con varios `values`, columnas en dos niveles. Se dibuja directamente (p. ej., `figsize=(12, 6)`).

**Ejercicios con `drinks.csv`**
- `index_col=0` (la primera columna es un contador) o `set_index('country')`.
```python
drinks.groupby('continent')['beer_servings'].sum()          # Series
drinks.groupby('continent').agg({'beer_servings': 'sum'})    # DataFrame
```
- Vino en Europa: máscara `drinks[drinks.continent == ...]`, guardar en `drinks_europe`, `groupby('country')` con `min` y `max`.
- Gráfico: ordenar por valor y `plot.barh()`; ajustar las etiquetas con `tick_params(axis='y', labelsize=...)`. El código (generado con Claude Code) encadenó llamadas dentro de paréntesis, con cada línea empezando por un punto.

### Avisos y errores frecuentes
- Usar `&`/`|`, no `and`/`or`; (complementario) cada condición entre paréntesis.
- No mirar datos futuros: un `-1` en un índice puede introducir ese error. (complementario) `bfill` usa un valor futuro para rellenar el pasado.
- `serie2 = serie1` no copia.
- `bfill` deja `NaN` al final; `ffill` deja `NaN` al principio.
- `fill_value=0` en la multiplicación anula; `fill_value` no actúa si la celda falta en los dos lados.
- Las columnas con nombres distintos no se alinean.
- `df.plot()` corta la línea donde hay `NaN`.
- `concat(axis=1)` duplica las columnas con el mismo nombre.
- Un índice de Pandas no garantiza unicidad (p. ej., `country`).
- El mínimo y el máximo por país coinciden si cada país tiene una sola fila.
- (complementario) Un gráfico de dispersión sugiere asociación, no demuestra causalidad.
- Los nombres repetidos pueden contar a la misma persona varias veces.

### Útil para el trabajo final
- **Ej1:** nada específico.
- **Ej2:** `concat(axis=1)` para poner dos tickers uno al lado del otro, alineados por fecha; `df.plot()` para compararlos.
- **Ej3:** `read_csv(..., index_col=0, parse_dates=True)` para tener las fechas como índice; `df.plot()` con varias columnas (precio y medias) y `fig.savefig`; condiciones compuestas con `&` y paréntesis para detectar cruces (condición de hoy combinada con la de ayer); el aviso sobre datos futuros se aplica a la forma de comparar con el día anterior. `rolling` y `shift` no aparecen en esta clase.
- **Ej4:** es la clase clave para `reindex` (las etiquetas nuevas quedan como `NaN`) y el relleno con `method='ffill'` (o `bfill`/`nearest`); `df.plot.<tipo>` incluye barras (`plot.bar`/`plot.barh`). Contar nulos, `date_range` y `resample` no están aquí.
- **Ej5:** `pd.read_*` incluye HTML (base de `read_html`); `value_counts`, `unique`, `drop_duplicates`, `sort_values`, `groupby` para analizar la tabla. Nada sobre `requests` ni `to_csv`.

**Puntos abiertos:** los enunciados de los ejercicios de fútbol no están en la transcripción (umbral de amarillas poco claro); faltan fragmentos sobre el final del boxplot, `merge`/claves/`how` de la unión, la sintaxis de `agg` con campo y operación y el tipo de gráfico de la pivot; `np.mean` sin `axis` se describió como por columna y como global; el límite inferior del boxplot se dedujo; falta confirmar la etiqueta de Europa en `drinks.csv` y la variable ordenada en el gráfico final; la fórmula de la función del `apply` con `args` se reconstruyó.

---

## Clase 8 · Datos bursátiles, rentabilidades logarítmicas y visualización en Python
**Tema:** Descargar y tratar precios con yfinance, distinguir la rentabilidad aritmética de la logarítmica, calcular retornos por periodo y visualizar con Matplotlib, Seaborn y Plotly.

### Qué se enseñó

**Preparación**
- En la primera celda se instalan `yfinance`, `plotly` y `mplfinance`.
- Estilo: `plt.style.use('ggplot')` (lista en la style library de `matplotlib.style`).

**Yahoo Finance**
- Devuelve precios diarios: `Open`, `High`, `Low`, `Close` (cierre), `Volume`.
- Hay dos cierres: `Close` y `Adj Close` (ajustado). El ajuste corrige eventos que cambian el precio sin cambiar el valor de la inversión:
  - split (p. ej., Amazon a 2000, split de 20 a 1, pasa a 100 y quien tenía 1 acción pasa a tener 20);
  - contrasplit (lo inverso);
  - dividendos (una acción a 100 que paga 5 pasa a 95).
- **El parámetro `auto_adjust` (True/False) controla si los precios vienen ajustados.**
- (complementario) En las versiones recientes de yfinance el valor por defecto de `auto_adjust` es `True`: `Close` ya viene ajustado y `Adj Close` deja de aparecer. Comprobar la versión y el output.
- (complementario) El ajuste se propaga hacia atrás en el tiempo: en la parte antigua de la serie `Close` y `Adj Close` se separan más.
- Una acción se define por el ticker (sufijo `.MC` para el Mercado Continuo, probablemente `SAN.MC`) y las fechas de inicio y fin; el resultado es un DataFrame. Si el intervalo pedido es mayor que el histórico, solo llegan los datos que existen.
- Dividendos y splits: atributos `dividends` y `splits` del objeto `Ticker`.
- Varios índices: diccionario nombre → ticker (S&P 500, probablemente `^GSPC`; DAX; FTSE; IBEX 35), `list(dict.values())` pasado a `yf.download(...)`. `data['Close']` da el cierre de todos; `isna().sum()` cuenta los nulos por columna. Para un solo activo, se extraen las columnas de ese ticker.
- En los índices `Adj Close ≈ Close`, porque los índices no pagan dividendos.
- **Lección práctica:** los datos del S&P 500 terminaban el 19/11/2025 porque la fecha de fin estaba en 2025. Antes de concluir que un activo "se ha parado", comprobar `start` y `end`.
- Plotly: `yf.download` también admite `period="2y"` e `interval="1d"` (como alternativa a `start`/`end`) y `group_by`.

**Gráfico de velas (mplfinance)**
- `import mplfinance as mpf`; seleccionar el periodo con `.loc` (un año, un mes); parámetros: tipo `candle`, estilo `charles`, título, etiqueta del eje Y, volumen, proporción de la figura.
- Vela verde: cuerpo del `Open` (abajo) al `Close` (arriba); mechas hasta `Low` y `High`.

**Alinear y normalizar series**
- Índices con históricos y festivos distintos. Eliminar las filas que solo tienen `NaN` no cambia nada aquí; eliminar las filas con al menos un `NaN` deja el periodo común (se pierden registros) y permite una comparación justa.
- Normalizar: dividir cada columna por su primer valor, para que todas partan de 1. Normalizar día a día equivale a mirar retornos.

**IBEX con y sin dividendos**
```python
ibex = pd.read_csv('ibex.csv', index_col=0, parse_dates=True)
ibex_div = pd.read_csv('ibex_div.csv', index_col=0, parse_dates=True)
df = pd.concat([ibex, ibex_div], axis=1).dropna()
df.columns = ['ibex', 'ibex_div']
df.plot(subplots=True, figsize=(10, 6))
```
- Normalizado, el IBEX con dividendos queda muy por encima. Por regla general, los índices no incluyen dividendos (los total return sí); comparar uno con dividendos con otros sin dividendos es "injusto". Leer siempre la definición de lo que se compara.

**Calidad de los datos**
- Errores de escala (34,22 → 3428): en tiempo real, una máquina de estados que señala saltos anómalos; en histórico, comparar con el anterior y el siguiente (o con N vecinos); ventanas móviles (rolling), señalando los valores que se alejan mucho de la media móvil; comparar varios proveedores.
- Yahoo filtra bastante, pero no hay que fiarse ciegamente. El 80–95 % del tiempo se va en limpiar y entender los datos. La IA puede generar el código, pero hay que entenderlo.
- (complementario) Ejemplo con mediana móvil:
```python
mediana = precos.rolling(5, center=True).median()
anomalo = (precos / mediana - 1).abs() > 0.20   # umbral hipotético
```

**Rentabilidad y riesgo**
- Cada activo se representa por el binomio rentabilidad–riesgo: la rentabilidad se mide como la media de los retornos; el riesgo, por la volatilidad, la desviación estándar de los rendimientos. En esta clase solo se calcularon retornos; a partir de aquí se trabaja con retornos logarítmicos.

**Retorno aritmético vs logarítmico**
- Aritmético (simple): R_arit = Pf / Pi − 1. De 200 a 100: −0,5 (−50 %). Es el más intuitivo y el que se usa en comunicación.
- Logarítmico: R_log = ln(Pf / Pi), logaritmo neperiano. De 200 a 100: ln(0,5) ≈ −0,693. Es el preferido en finanzas porque es aditivo en el tiempo y más adecuado para la modelización estadística.
- Aditividad: los retornos logarítmicos se suman (Σ ln(Pt/Pt−1) = ln(Pn/P0)); los aritméticos se multiplican (1 + R = ∏(1 + Rt)).
- Relación: R_log = ln(1 + R_arit); R_arit = e^R_log − 1.
- Taylor: ln(1 + x) ≈ x − x²/2 + x³/3 − …; para x pequeño, R_log ≈ R_arit. Falla cuando la volatilidad es alta.
- Tabla: +1 % → 0,995 %; +10 % → 9,53 %; +20 % → 18,23 %; +50 % → 40,55 %; +100 % → 69,31 %; −50 % → −69,31 %.
- Los precios no pueden ser negativos (mínimo aritmético −100 %); con logaritmos los retornos van de −∞ a +∞, lo que permite asumir normalidad (requisito de modelos como el VaR).
- Ejercicio: `r_log = np.log(1 + r_arit)`; recuperarlo con `np.exp(r_log) - 1`.

**Retornos diarios, mensuales y anuales**
```python
ret_diarios = np.log(ind_fin_df).diff().dropna()   # 1.ª fila NaN → dropna pierde 1
ind_fin_año_df = ind_fin_df.resample('Y').last()   # anual: último precio del año
```
- Mensual: `resample` mensual con `.last()` (191 precios → 190 retornos); el alias no se leía bien.
- Tabla 2004–2008: 2008 fue el peor año (p. ej., `ibex_div` −0,4541, `dax` −0,5171). Se dibujó un gráfico de barras de los retornos anuales.
- (complementario) En las versiones recientes de Pandas los alias `'Y'` y `'M'` pasaron a ser `'YE'` y `'ME'` (el antiguo da aviso).
- (complementario) e^−0,454 − 1 ≈ −36,5 %.

**Matplotlib**
- Figura (ventana) con uno o más ejes (`Axes`, el área con coordenadas).
```python
fig = plt.figure()                 # figura vacía, 0 Axes
fig, ax = plt.subplots()           # figura con un eje
fig, axs = plt.subplots(2, 2)      # cuadrícula 2x2
ax.plot(x, x, label='linear')
ax.set_xlabel('x label'); ax.set_ylabel('y label')
ax.set_title("Simple Plot"); ax.legend()
```
- `plt.subplots(nrows, ncols, ...)` admite `sharex`, `sharey`, `figsize`, `layout='constrained'`, etc.
- `plt.show()`: en un notebook la figura aparece siempre; en un `.py` es necesario.
- Admite DataFrames, arrays y diccionarios: `ax.scatter('a', 'b', c='c', s='d', data=data)` (color y tamaño según una variable).
- Dos estilos: orientado a objetos (`fig`, `ax`, el que se usó) y funciones de `pyplot`.
- Formato: LaTeX entre `$...$`, `\n`, `grid`, límites, `annotate` con `arrowprops`, leyendas mediante `label`.
- `set_yscale('log')` para escala logarítmica.
- Barras: `ax.bar(..., yerr=..., label=...)`, `bottom=` para apilar, `set_xticks`, `bar_label`.
- Guardar: `fig.savefig('nombre.png')`.
- Ejercicio para casa: descargar Apple de enero a junio de 2025 y hacer/guardar un gráfico de velas.

**Seaborn y Plotly**
- `import seaborn as sns`, construido sobre Matplotlib: `load_dataset("penguins")`, `jointplot` (con KDE), `pairplot`, `relplot`, `violinplot` (tips), `heatmap` (`annot=True, fmt="d"`, pasando `ax=`); `f.savefig("heatmap.png")`.
- Plotly: `plotly.express` (`px`, rápido) y `plotly.graph_objects` (`go`, más detalle); gráficos interactivos (zoom, filtros, hover); `px.line_3d`; gráficos financieros (velas, cascada). Dash crea páginas web/dashboards.

### Avisos y errores frecuentes
- Distinguir `Close` de `Adj Close` y saber que `auto_adjust` lo controla; (complementario) en versiones recientes es `True` por defecto, y `Close` ya viene ajustado.
- Comprobar `start` y `end` antes de concluir que faltan datos. El PDF no dice si `end` es inclusivo o exclusivo.
- Los índices no incluyen dividendos (salvo los total return): confirmar la definición antes de comparar.
- `dropna` con al menos un `NaN` pierde registros.
- El primer retorno es `NaN` (no hay valor anterior).
- Sumar retornos aritméticos es incorrecto; se multiplican. Los logarítmicos se suman.
- R_log ≈ R_arit solo para variaciones pequeñas.
- Los valores de los índices son puntos, no euros.
- No fiarse ciegamente de Yahoo; los umbrales de outliers citados son ilustrativos.
- (complementario) Alias `'Y'`/`'M'` obsoletos: usar `'YE'`/`'ME'`.
- (complementario) La escala logarítmica solo funciona con valores positivos.
- `plt.show()` es necesario en un `.py`.

### Útil para el trabajo final
- **Ej1:** `calcular_retorno` sigue R = Pf / Pi − 1 (retorno aritmético); la volatilidad es la desviación estándar de los rendimientos (riesgo). Retornos diarios: la clase muestra la versión logarítmica `np.log(p).diff().dropna()`; la simple (Pf / Pi − 1 día a día) es la fórmula aritmética. Para %, multiplicar por 100. `pct_change` y `shift` no aparecen en esta clase. Para el n − 1, ver Clase 6.
- **Ej2:** `yf.download` con `start`/`end`; para el cierre no ajustado, pasar `auto_adjust=False` y usar `Close` (aplicación del aviso complementario); confirmar las columnas en el output. `data['Close']` extrae el cierre; `.loc` selecciona diciembre. Rentabilidad = último cierre / primer cierre − 1; volatilidad = desviación estándar de los retornos diarios. Comprobar que aparece el último día pedido (lección del S&P 500).
- **Ej3:** `read_csv(..., index_col=0, parse_dates=True)`; ventanas móviles (`rolling`) mencionadas en la calidad de datos (el ejemplo de código es complementario); gráfico con `fig, ax = plt.subplots()`, `ax.plot(..., label=...)`, `legend`, `set_title`, `savefig`. Nada sobre cruces ni `shift`.
- **Ej4:** `isna().sum()` para contar nulos; `resample(...).last()` para agregar; (complementario) alias mensual `'ME'`; gráfico de barras con `ax.bar` (`set_xticks`, `bar_label`) o `plot` de barras. `date_range` y `reindex` no están aquí (ver Clase 7).
- **Ej5:** nada específico.

**Puntos abiertos:** los tickers del Santander y de los índices no se leen bien (solo "GSEPC", probablemente `^GSPC`); falta confirmar el origen y la definición de `ibex_div` (el profesor dijo que el IBEX con dividendos "no existe" fuera de fondos/ETF); la duda sobre el rendimiento normalizado del S&P 500 quedó sin cerrar; la tabla anual es de 2004–2008, pero de palabra dijo 2003–2007; el alias mensual del `resample` no aparece; la diapositiva sobre distribuciones lognormal/normal es imprecisa y está cortada; el enunciado del Ejercicio 2 (cuadrado) está cortado.

---

## Clase 9 · Lectura, escritura y limpieza de datos con Pandas
**Tema:** leer y escribir datos con Pandas (CSV, Excel, archivos grandes por bloques) y limpiarlos (nulos, duplicados, valores centinela y outliers), tras corregir los ejercicios de visualización de la Clase 8.

### Qué se enseñó

**Corrección: gráfico de velas de Apple (mplfinance)**
- Descargar Apple con `yfinance` (ticker `AAPL`, del 01/01/2025 a junio de 2025), reutilizando el código del S&P 500. Variable de las diapositivas: `aapl_OHLC_df`.
- Las columnas descargadas vienen con nombre doble (campo y ticker). Para el gráfico, se reconstruye un DataFrame simple eligiendo cada campo con `[campo][ticker]`:
```python
import yfinance as yf
ticker = 'AAPL'
aapl_OHLC_df = yf.download(ticker, start='2025-01-01', end='2025-06-30')
aapl_OHLC_df = pd.DataFrame({
    'Open': aapl_OHLC_df['Open'][ticker],
    'High': aapl_OHLC_df['High'][ticker],
    'Low': aapl_OHLC_df['Low'][ticker],
    'Close': aapl_OHLC_df['Close'][ticker],
    'Adj Close': aapl_OHLC_df['Adj Close'][ticker],
    'Volume': aapl_OHLC_df['Volume'][ticker]
})
```
- `mplfinance` se importa como `mpf` (se instala con `%pip install mplfinance`). El parámetro `savefig` del propio `mpf.plot` guarda el gráfico en un archivo:
```python
mpf.plot(aapl_OHLC_df, type='candle', style='charles',
         title='Precios APPLE, 2025', ylabel='Price ($)',
         volume=True, ylabel_lower='Shares\nTraded',
         figratio=(30, 10), savefig="./grafico_de_velas.png")
```

**Corrección: puntos y cuadrado en Matplotlib**
- `fig, ax = plt.subplots()` crea figura y ejes; `ax.plot(array_x, array_y, 'o')` marca puntos con círculos; `'--'` los une con línea discontinua en el orden dado; `ax.fill(...)` rellena el interior (un parámetro controla la opacidad, probablemente `alpha`).
- (complementario) Con el orden (1,0)→(0,1)→(1,1)→(0,0) los segmentos se cruzan; para el contorno, el orden debe recorrer el perímetro.

**Corrección: análisis exploratorio con Seaborn (`tips`)**
- Matriz de gráficos separada por `smoker` (probablemente `pairplot` con `hue='smoker'`), dispersión `tip` frente a `total_bill` con tamaño según `size`, gráficos de violín por día y por comida.
- Idea del profesor: los gráficos sirven para formular hipótesis rápidamente, que luego se validan con los datos o con las reglas de negocio. Plotly/Dash se mencionan solo como complemento.

**Formatos y parámetros de lectura/escritura**
- Pandas lee con `read_*` y escribe con `to_*`: CSV, Excel, Parquet, HTML, JSON, BigQuery/Google Cloud, Amazon, SQL. Se escribe en los mismos sitios desde los que se lee. Para rendimiento: Polars o PySpark.
- Parámetros de la diapositiva: `path`, `sep` (en un CSV español típico, `sep=';'`), `header` (fila con los nombres; `None` si no la hay), `index_col` (columna(s) que se usan como índice), `names` (con `header=None`), `skiprows`, `na_values` (valores que se tratan como NaN), `dtype` (diccionario columna → tipo), `parse_dates` (interpretar columnas como fechas).
- Ejemplo `climate_data.csv`: sin `index_col`, `Year` aparece como entero y `Mo` como float; `.tail()` muestra años futuros con `NaN`. En la segunda lectura se indican las columnas de año y mes como fecha y se usan como índice; después `.loc['1979']` selecciona un año. Pandas avisó de que `keep_date_col` se va a eliminar y de que no siempre infiere el formato.

**Escritura en Excel**
```python
writer = pd.ExcelWriter('./file_2.xlsx')
frame.to_excel(writer, 'Sheet156')
frame.to_excel("./file_3.xlsx", sheet_name="Sheet1")
```
- Dos formas: con `ExcelWriter` o con ruta + `sheet_name`. Al profesor le falló `ExcelWriter` y la segunda funcionó; recomendó probar ambas. Recomienda escribir una nueva versión del archivo en lugar de sustituir el original.
- (complementario) Para `.xlsx` se suele usar `openpyxl`; es práctica habitual `with pd.ExcelWriter(...) as writer:`.

**Archivos grandes y lectura por bloques (chunks)**
- Repetir `big_file.csv` 100 veces con `pd.concat(lista_df).reset_index()` y `to_csv` dio ~1 millón de filas (escritura ~4 s, lectura 11 s). El problema mayor aparece en los cálculos, porque cada operación recorre todo el archivo.
- `chunksize` lee por bloques; cada iteración devuelve un DataFrame:
```python
chunker = pd.read_csv('./big_file.csv', chunksize=1000)
for chunk in chunker:
    ...  # procesar cada bloque
```
- No se juntan los bloques en memoria (fallaría por el mismo motivo); se agrega sobre la marcha: suma de `one` por bloque en una lista y después suma de las sumas (45,75 por bloque, 457,50 en total).
- Ejercicio 2 resuelto: `chunksize=2000` (5 bloques), media de `two` por bloque con `np.mean`, comparada con `pd.read_csv('big_file.csv')['two'].mean()`; ambas 0,00087.

**Ejercicio 1 resuelto (climate_data)**
- `Year` tenía valores no válidos: convertir a numérico con `errors='coerce'` (lo que no se convierte pasa a `NaN`) y eliminar con `dropna(subset=[...])`; `.info()` pasa de 2105 a 2094 entradas.
- Máscara booleana `df['Year'] == 1980` aplicada al DataFrame (48 filas), columna `Globe`, media por año y diferencia.
- Guardar el año 2000: `ano2000.to_excel("datos_2000.xlsx", sheet_name="Datos 2000")` (nombre de archivo ilustrativo). Con índice de fechas bastaría `.loc['2000']`.

**Valores nulos**
- Dos tipos: `np.nan` y `None`. `isnull()` e `isna()` devuelven `True` en ambos.
- `dropna` devuelve un objeto nuevo; para modificar el original se reasigna o se usa `inplace=True`. Parámetros: `axis` (filas por defecto, o columnas), `how` (`'any'` por defecto; `'all'` solo elimina si todo es nulo), `thresh` (mínimo de valores no nulos para conservar). Ej.: `thresh=2` conserva las filas con al menos 2 valores no nulos; `axis=1` con `thresh=3` puede no devolver ninguna columna.

**Rellenar nulos**
- `ffill` repite hacia delante el último valor observado; `bfill` propaga hacia atrás el siguiente. `fillna(method='ffill')` va a quedar obsoleto: usar `.ffill()` y `.bfill()`.
- Si no hay valor antes/después, el `NaN` se mantiene (el `bfill` dejó dos `NaN` al final).
- Ejemplos del profesor: en bolsa, rellenar los festivos con el último día hábil, o propagar el viernes al fin de semana.
- `fillna` con la media de cada columna (en el ejemplo 5, 7 y 3,5). Hay métodos más complejos (`apply`).

**Duplicados**
- `duplicated()` marca `True` a partir de la segunda aparición; `drop_duplicates()` los elimina. `subset=['k1']` considera solo esa columna (se queda la primera aparición); `keep='last'` se queda la última.

**Valores centinela**
- Algunos sistemas (por ejemplo bancarios) usan −999 en lugar de nulo. `replace([valores], np.nan)` cambia una lista por `NaN`; con un diccionario se asigna cada valor (ej.: `-999 → NaN`, `-1000 → 0`). También hay errores de escala (3,4 que aparece como 34 000).

**Outliers**
- Valores extremos de una columna: `col[np.abs(col) > 3]`.
- Filas con algún outlier: `np.abs(df) > 3` da una matriz booleana; `.any(axis=1)` da `True` si la fila tiene alguno; se filtra el DataFrame con esa máscara.
- Se puede usar `np.quantile` en lugar de un umbral fijo. Limitar valores: por encima de 3 pasa a 3, por debajo de −3 pasa a −3 (código exacto no legible). (complementario) `df.clip(-3, 3)`.

### Avisos y errores frecuentes
- Una columna de fecha con valores no válidos (texto, `None`) impide combinar año y mes: limpiar primero con `errors='coerce'` + `dropna(subset=...)`.
- El profesor insistió en leer y entender el código generado por la IA de Colab.
- La media de `Globe` por año mezcla capas de la troposfera; sin saber qué mide la columna, no se sacan conclusiones.
- El iterador de `chunksize` solo se recorre una vez: al repetir el bucle estaba agotado y hubo que recrear el `chunker`. Otro error en clase: usar la suma en lugar de la media.
- (complementario) La media de las medias por bloque solo coincide con la media global si los bloques tienen el mismo tamaño; si no, acumular suma y recuento.
- `dropna` simple es la forma "más tosca": borra todo lo que tiene `NaN`.
- `fillna(method=...)` está quedando obsoleto.
- (complementario) En `yfinance`, `end` suele ser exclusivo: para incluir el 30 de junio sería `end='2025-07-01'`.
- (complementario) Un centinela no sustituido entra en las medias y las distorsiona.
- (complementario) Limitar mantiene la fila pero altera el valor; eliminar pierde las demás columnas.

### Útil para el trabajo final
- **Ej1:** nada específico de esta clase.
- **Ej2:** patrón `yf.download(ticker, start=..., end=...)` y acceso `df['Close'][ticker]` a las columnas dobles (campo/ticker); (complementario) `end` es exclusivo, así que para incluir el 31/12/2024 pedir hasta 2025-01-01 o comprobar el último día devuelto.
- **Ej3:** `read_csv` con `index_col` y `parse_dates` para tener la fecha como índice, y `.loc['año']` para seleccionar por año; máscaras booleanas aplicadas al DataFrame.
- **Ej4:** `isnull()`/`isna()` para detectar nulos (contar con `.sum()`, no mostrado explícitamente); `.ffill()`/`.bfill()` en lugar de `fillna(method=...)`; idea del profesor de propagar el cierre del viernes al fin de semana.
- **Ej5:** `to_csv` para guardar las tablas; Pandas lee HTML (`read_*`), pero `read_html` no se muestra en esta clase; `value_counts` tampoco aparece.

**Puntos abiertos:** librería de Excel ("XLDR": ¿`xlrd`, `openpyxl`?); nombre del parámetro de opacidad de `fill`; código exacto de `parse_dates`/`index_col` para el índice año-mes de `climate_data.csv`; si las filas no válidas aparecían en `.loc['2000']` o pasaban a `NaT`; contradicción sobre fumadores y propinas en `tips`; valor centinela −999 frente a 999; fechas, datos financieros y ventanas móviles anunciados pero no vistos.

---

## Clase 10 · Limpieza de datos en Pandas y fechas/horas en Python
**Tema:** cierre de la limpieza de datos (con el ejercicio `train.csv`) y manejo de fechas y horas, primero con `datetime`/`dateutil` y después con las series temporales de Pandas.

### Qué se enseñó

**Repaso de la limpieza (amplía la Clase 9)**
- `isnull()`/`isna()` son equivalentes y devuelven una máscara booleana; `pd.Series([1, np.nan, 'hello', None])` tiene `dtype object` y se detectan ambos nulos.
- `dropna`: `axis`, `how` (`'all'` solo elimina filas totalmente nulas), `thresh=n`, `inplace=True`.
- `fillna`: forward fill (`fillna(method='ffill')` o `.ffill()`) y backward fill (`bfill`). El parámetro `method` está deprecated. Se puede limitar cuántos nulos seguidos se rellenan (con límite 1, solo un nulo por hueco). Se puede propagar una columna hacia atrás y otra hacia delante, indicando la columna.
- Rellenar con un valor por columna: `datos.fillna(datos.mean())` (medias 7, 1,5 y 3,5 en el ejemplo).
- `duplicated()`/`drop_duplicates()`; con una lista de columnas las compara en conjunto; `keep='last'`.
- `replace` con un valor, una lista o un diccionario `{valor_antiguo: valor_nuevo}`; ejemplo de bases bancarias con −999 o −1000 para marcar registros incorrectos.
- Outliers: máscara `np.abs(df) > 3`; `.any()` por fila (entra la fila si algún valor lo cumple); limitar a ±3 (el `describe` muestra mín. −3 y máx. 3). (complementario) `df.clip(-3, 3)`.

**Ejercicio `train.csv` (Titanic)**
```python
import pandas as pd
import numpy as np
train_df = pd.read_csv('./train.csv')
train_no_nan = train_df.dropna()   # 183 filas × 12 columnas
```
- 891 entradas; `Age` 714 no nulos, `Cabin` 204, `Embarked` 889. Inspeccionar antes: cabecera, columna candidata a índice (`PassengerId`, no usada), `info()`, `describe()`.
- El `dropna()` global pierde mucho por culpa de `Cabin`. Alternativas: `thresh`, eliminar la columna `Cabin`, analizarla aparte.
- Percentil 90 = cuantil 0,90 (`np.quantile` usa fracciones 0–1). `np.quantile(train_df.Age, 0.90)` devuelve `nan`: basta un `NaN` para contaminarlo. Solución:
```python
train_df_age_no_na = train_df.dropna(subset=['Age'])
np.quantile(train_df_age_no_na.Age, 0.90)   # 50.0
filtro = train_df_age_no_na["Age"] <= np.quantile(train_df_age_no_na.Age, 0.90)
train_df_age_no_na[filtro].describe()       # 650 registros, máx. 50
```
- "Eliminar los superiores al percentil 90" equivale a conservar los `<=`.

**Fechas y horas nativas: `datetime`**
- Clases: `datetime` (fecha y hora), `date`, `time`, `timedelta` (periodo), `tzinfo` (zonas horarias).
```python
from datetime import datetime, date, time, timedelta
date(year=2021, month=1, day=10)
time(hour=14, minute=15, second=25)
datetime(year=2021, month=1, day=10, hour=14, minute=15, second=25)
```
- `datetime.now()`/`datetime.today()`; atributos `.year`, `.month`, `.day`; restar fechas da un `timedelta`; edad aproximada con `datetime.today().year - nacimiento.year`.
- Zonas horarias/UTC: las máquinas en la nube (Google, Azure, AWS) usan UTC por defecto; Colab mostraba una hora menos. Caso del profesor: datos duplicados durante 4 h por la "fecha de hoy" en UTC en un proyecto con Brasil. Portugal: UTC en invierno, UTC+1 en verano.
- `Timestamp` de Pandas: `day_name()` da el día de la semana en inglés.
- `datetime.strptime(texto, formato)` lee string → fecha (`%d`, `%m`, `%Y`; los separadores deben coincidir); `strftime(formato)` hace fecha → string. Para listas, bucle `for`.

**`dateutil`**
- `parser.parse` lee fechas sin indicar el formato (incluso escritas con letras y con hora). La ambigüedad día/mes (ej. 6/12) se resuelve con `dayfirst`.
- `datetime.today() + timedelta(days=1)`; meses con `relativedelta`:
```python
from dateutil.relativedelta import relativedelta
futura = datetime.today() + relativedelta(months=6, days=3)
```
- (complementario) `timedelta` no admite meses ni años.

**Series temporales en Pandas**
- Objetos vectorizados: `Timestamp` (basado en `datetime64`), `DatetimeIndex`, `Period`, `Timedelta`.
- Datos de energía: `pd.to_datetime` convierte columnas `object` en `datetime64`; accesor `.dt` (`df['Date'].dt.year`, `.dt.month`, `.dt.day`); juntar fecha y hora en un índice:
```python
df['DateTime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
df = df.set_index('DateTime')
```
- Leer ya con fechas: `read_csv` con `parse_dates` y columna de índice (combinar columnas en `parse_dates` está deprecated; alternativa `pd.to_datetime`).
- `df.plot()`; filtrar por fecha con `.loc` pasando día, mes o año (ej. `'2012'`).

**`date_range` y frecuencias**
- `pd.date_range(inicio, fin, freq=...)` o con número de periodos. Códigos: `D` días naturales; `B` días hábiles; `ME` fin de mes (E = end); business month/quarter/year end; `bh` (minúsculas) horas hábiles (9h–16h en el ejemplo).
- Usos: filtrar un índice (por ejemplo, datos de Yahoo de un año), ver cierres mensuales.
- (complementario) `B` solo excluye sábados y domingos, no festivos ni días sin sesión.

**Datos NO2, índices duplicados y offsets**
- `.unique()`, `.dt.month`, `.dt.isocalendar().week`; `groupby` por `weekday` (0 = lunes, 6 = domingo; `dayofweek` equivalente) y por hora con media y `plot`; con un pivot con índice datetime, `.loc` elige un mes o un intervalo.
- `df.index.is_unique`; si hay repeticiones, `groupby(level=0)` con `mean()`, `first()` o `count()`; `duplicated()` también ayuda.
- `pandas.tseries.offsets`: sumar `Hour(2) + Minute(30)` desplaza todo el intervalo.

**Ejercicio final**
- `dates = pd.date_range(start, end, freq='D')` del 1/1 al 1/6/2026 da 152 fechas; DataFrame con valores aleatorios y `dates` como índice.
- Lunes: `df[df.index.weekday == 0]`. Días hábiles: filtrar por `weekday` o generar la lista con `B` y filtrar el índice.

### Avisos y errores frecuentes
- No calcular estadísticas sobre lo que queda de un `dropna()` global (183 edades en lugar de 714): usar el DataFrame original y `dropna(subset=[...])`.
- `np.quantile` con `NaN` devuelve `nan`. (complementario) `Series.quantile` y `np.nanquantile` ignoran los `NaN`.
- `method` de `fillna` está deprecated. (complementario) `df[0].fillna(..., inplace=True)` puede no modificar el original; es más seguro `df[0] = df[0].ffill()`.
- Zonas horarias: servidores en UTC; saber la zona horaria de cada paso.
- `strptime`: los separadores del formato deben coincidir con el texto. Las fechas ambiguas exigen `dayfirst`.
- `weekday` empieza en 0 el lunes (distinto de otros sistemas).
- Pandas pasó `bh` a minúsculas; los códigos de frecuencia cambian entre versiones.
- La IA sugirió código con fechas de 2022: comprobar siempre lo que se genera.
- (complementario) La edad por resta de años es aproximada.

### Útil para el trabajo final
- **Ej1:** nada específico de esta clase.
- **Ej2:** filtrar diciembre de 2024 con `.loc` por mes en un `DatetimeIndex` (ej. `.loc['2024-12']`, mismo mecanismo que `.loc['2012']`); `date_range` para filtrar un año de datos de Yahoo.
- **Ej3:** `read_csv` con `parse_dates`/índice de fechas (o `pd.to_datetime` + `set_index`) y `.loc` por intervalo para quedarse con 2014–2018; máscaras booleanas.
- **Ej4:** `pd.date_range(inicio, fin, freq='D')` para los días naturales; `isna()` para contar los nulos; `.ffill()` (y límite de nulos seguidos); alias `ME` para fin de mes.
- **Ej5:** nada específico de esta clase.

**Puntos abiertos:** explicación de `tzinfo`/UTC incompleta en la transcripción; ¿"parámetro 3" = `thresh`?; código exacto de `.any(axis=1)`; `fillna` con `inplace` en una sola columna; por qué 650 y no ~642 registros; código del primer día hábil del mes; final del intervalo de 4 h (12h59 frente a 23h59); discrepancia de los días hábiles el 3 de enero; listas de fechas del ejercicio 2 no disponibles; fecha de la clase de web scraping (2/12 o 9/12).

---

## Clase 11 · Series temporales en pandas e introducción al web scraping
**Tema:** herramientas de pandas para series temporales (`shift`, `resample`/`asfreq`, ventanas móviles) aplicadas a acciones españolas y al IBEX, e introducción al web scraping con Selenium, BeautifulSoup y `requests`.

### Qué se enseñó

**Desplazamientos con `shift`**
- Mueve los datos hacia abajo/arriba manteniendo fijo el índice; permite comparar cada observación con la anterior sin bucles.
- `df.shift(1)`: la primera fila queda `NaN` y la última original se pierde. `df.shift(periods=2)` (`periods` es el primer parámetro). `fill_value=` sustituye los `NaN` creados. Un número negativo desplaza hacia arriba. `axis=1` desplaza entre columnas.
- Con índice de fechas (`pd.date_range("2020-01-01", freq='D', periods=5)`): `df.shift(freq='10D')` no mueve los valores, cambia el índice (01…05 → 11…15 de enero); equivale a `df.shift(periods=10, freq='D')`. Sin `freq`, `shift(periods=10)` en un DataFrame de 5 filas lo deja todo `NaN`.
- Ejercicios para casa (Cisco desde 2020-01-01 vía `yfinance`): diferencia respecto a 7 días, rentabilidades diarias, logarítmicas y mensuales (componer las diarias, o comparar el primer y el último día del mes). El profesor habló de dividir por el día anterior (`.div`) y aplicar el logaritmo.
- (complementario) `Rt = Pt/Pt−1 − 1`, con `Pt−1 = p.shift(1)`; `p.pct_change()` lo calcula directamente. En bolsa, `shift(7)` son 7 sesiones; `shift(freq='7D')` alinea por fecha.

**Remuestreo: `resample` y `asfreq`**
- `resample()` remuestrea y aplica una función a cada intervalo; `asfreq()` devuelve uno de los valores del grupo y permite relleno. Ambos exigen un índice temporal.
- Serie de 100 días: `resample('ME').mean()` da la media mensual (el profesor corrigió el alias a `'ME'`). `resample('15D').first()`; también `.mean()` o `.apply(...)`. Business month end da el último día hábil del mes.
- `resample('5D').first()` equivale a `asfreq('5D')`.
- `asfreq('12h')` sobre datos diarios: 199 filas, `NaN` a las 12:00; con `fill_value=0` quedan a 0.
- Regla del profesor: bajar la frecuencia (diario → mensual) siempre es posible; subirla (diario → intradía) no crea información.
- (complementario) Alias recientes: `'ME'`, `'BME'`, `'MS'`, `'YS'`, `'h'`; antiguos `'M'`, `'BM'`, `'H'`.
- Ejercicios NO2 para casa: una columna por `location`, medias mensuales, medias diarias, frecuencia de 30 min (con y sin relleno a 0).

**Ventanas móviles**
- `rolling()` (ventana fija deslizante), `expanding()` (crece desde el inicio), `ewm()` (ponderación exponencial; solo mencionada).
- Parámetros de `rolling`: `window` (el primero), `min_periods` (mínimo de observaciones para devolver un valor), `center` (por defecto `False`). `rolling(5).mean()` da `NaN` en los primeros días hasta que la ventana está completa. Se puede aplicar a una columna: `df["col"].rolling(...)`.
- Media móvil de w días: `P̄t = (1/w) Σ_{i=0}^{w−1} Pt−i`.
- Regla: cuanto mayor es la ventana, más suave y más retrasada respecto al precio. Volatilidad móvil: desviación estándar de las rentabilidades en ventanas de 3, 5 y 10 días. Las estrategias compran/venden cuando dos medias se cruzan (o en las bandas de Bollinger, no detalladas).
- (complementario) El `std` de `rolling` usa n − 1 (`ddof=1`); anualizar la volatilidad diaria es multiplicar por √252 (no se hizo en clase).
- `expanding().max()` da el máximo acumulado; drawdown `close / expanding().max() - 1` (≤ 0), mostrado con `plt.fill_between(índice, drawdown)`.

**Ejercicios corregidos (IBEX y acciones españolas)**
- CSV con `Close`, `High`, `Low`, `Open`, `Volume`; se usó `Close`.
- Rentabilidades anuales del IBEX: `resample` anual con el primer valor de cada año y `pct_change()` (× 100 para %).
- Juntar dos series con el mismo nombre `Close`: darles nombres distintos con `.name` antes del `concat`. Error con la frecuencia de inicio de año: resuelto con un índice solo con el año (`.index.year`).
- Correlación: `pct_change()` de los `Close` y `returns.corr()` (diagonal 1, simétrica), mapa de calor de Seaborn. Correlación móvil con `rolling(100)` y `corr` por pares.
- Red Eléctrica: `rolling(30).mean()` y `rolling(200).mean()` sobre el cierre; la de 30 se pega al precio, la de 200 es más suave; cuando el precio sube deprisa cruza la media.
- Velas mensuales con `resample('MS')`: open `first`, close `last`, high `max`, low `min`; `concat` y renombrar con `.name`; dibujo con `mplfinance`.

**Web scraping: herramientas**
- Extraer datos de páginas cuando no hay librería/API. Entorno virtual: `python -m venv venv`, activar (`source ./venv/Scripts/activate` en Windows/Bash), `pip install -r requirements.txt`. (complementario) macOS/Linux: `source venv/bin/activate`.
- **Selenium:** `webdriver.Chrome()`, `driver.implicitly_wait(10)`, `driver.get(url)`, `driver.title`, `find_element(By.NAME, 'q')`, `clear()`, `send_keys("pycon")`, `send_keys(Keys.RETURN)`, `find_elements(By.CSS_SELECTOR, ...)` (lista) y `.text`, `driver.quit()`. Usar solo en páginas muy reactivas (scroll, clics, login).
- **BeautifulSoup:** `pip install beautifulsoup4`, se importa `from bs4 import BeautifulSoup`; `soup = BeautifulSoup(html, "html.parser")`. Flujo híbrido: `driver.page_source` → BeautifulSoup. (complementario) Búsqueda con `soup.find_all("div", class_="country")` y `.find(...).text.strip()`.
- **requests:** páginas estáticas y APIs. `requests.get()` devuelve `Response` con `status_code` (200 OK, 404, 403 prohibido, 500), `text`, `content`, `headers`. `raise_for_status()` lanza una excepción en 4xx/5xx:
```python
respuesta = requests.get("https://quotes.toscrape.com/pagina-que-no-existe")
try:
    respuesta.raise_for_status()
except requests.exceptions.HTTPError as e:
    print("Error en la petición:", e)
```
- Cabeceras, parámetros y timeout (muchos sitios bloquean peticiones que no parecen de un navegador):
```python
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CursoPython/1.0",
           "Accept-Language": "es-ES,es;q=0.9"}
params = {"busqueda": "python", "pagina": 2}
r = requests.get("https://httpbin.org/get", headers=headers, params=params, timeout=10)
```
- `r.json()` convierte JSON en diccionario. Paginación: seguir el `<a href>` del "Next" o construir la URL de cada página.
- Criterio: si al hacer clic cambia la URL, sirve `requests`; si recarga sin cambiar la URL, Selenium.
- Avanzado (no exigido): `requests.post`, `requests.Session()` con `csrf_token`; "API oculta" en Network → Fetch/XHR y `pd.json_normalize(datos["quotes"])`.
- Buenas prácticas: `robots.txt`, términos de uso, `time.sleep()` entre peticiones, `User-Agent` razonable, `timeout` y `raise_for_status`/`try/except`, preferir la API oficial, RGPD. Los datos públicos no son necesariamente gratuitos.

### Avisos y errores frecuentes
- `shift` sin `freq` trabaja por posiciones; con `freq` cambia el índice. La primera fila de rentabilidades siempre es `NaN`.
- Alias de frecuencia: usar `'ME'` (el profesor lo corrigió).
- Subir de frecuencia solo genera `NaN`/ceros/datos inventados.
- `rolling` da `NaN` hasta que la ventana está completa (con `min_periods` por defecto).
- Dos series llamadas `Close` chocan al juntarlas: renombrar con `.name`.
- El índice anual de inicio de año dio error en el gráfico: usar `.index.year`.
- Correlacionar rentabilidades, no precios. (complementario) Los precios con tendencia dan correlaciones espurias.
- No cerrar a mano el Chrome de Selenium; después de `quit()`, `driver.get` da `ConnectionRefusedError`.
- Pausas entre peticiones: muchos sitios bloquean el exceso de peticiones; `robots.txt` es solo buena conducta.
- Definir siempre un `timeout` para que el programa no se quede colgado.
- Comprobar los paquetes en PyPI (maintainer, licencia, descargas) antes de instalarlos.
- Entender primero el concepto y después pedir ayuda a Claude Code/Copilot.

### Útil para el trabajo final
- **Ej1:** volatilidad = desviación estándar de las rentabilidades; (complementario) el `std` de pandas usa n − 1 por defecto.
- **Ej2:** rentabilidades diarias con `shift(1)` o `pct_change()`; el profesor mencionó `shift` también en el enunciado del Ej2.
- **Ej3:** `rolling(50).mean()` y `rolling(200).mean()` sobre `close` (como las de 30/200 de Red Eléctrica); `min_periods` por defecto deja `NaN` en los primeros días; `shift` para comparar con el día anterior; gráfico del precio con las dos medias.
- **Ej4:** `resample('ME')` con `.mean()` o `.last()` (`first`/`last` vistos en las velas); `asfreq` como alternativa.
- **Ej5:** `requests.get` con `headers` (`User-Agent`) y `timeout`, `status_code`, `raise_for_status()`, `BeautifulSoup`. `read_html`, `to_csv` y `value_counts` no aparecen en esta clase.

**Puntos abiertos:** las fechas del texto de la diapositiva 5 no corresponden al ejemplo; código exacto de las rentabilidades logarítmicas y mensuales; método para "anualizar" (× 252 y componer frente a rentabilidad entre inicios de año); fechas del IBEX (2000–2019, con dividendos desde 2003); causa del error de la frecuencia anual; si las velas usaron solo `Close` o también Open/High/Low; "scatterplot" en la correlación móvil; publicación de las soluciones; captcha de la diapositiva 28; qué parte de los ejercicios de Selenium está resuelta; plazo de "un mes" y si "práctica" es el proyecto final.

---

## Clase 12 · Trabajo final: enunciado y ejercicios
**Tema:** presentación del trabajo final evaluable, con cinco ejercicios, los datos proporcionados y los consejos del profesor.

### Qué se enseñó

**Estructura y datos**
- El PDF del enunciado tiene "Entregables", "Puntuación" y "Aclaraciones"; los entregables y la puntuación están en "Sobre la asignatura" (no en este texto).
- Ej3 y Ej4 no descargan nada: datos en la carpeta `datos/` — `SAN.csv` (Santander), `NTGY.csv` (Naturgy), `REE.csv` (Red Eléctrica). Ej2 (yfinance) y Ej5 (Wikipedia) necesitan internet.
- Los CSV tienen la fecha como índice y las columnas `close`, `high`, `low`, `open`, `ticker`, `vol`. Se trabaja siempre con `close`.
- La carpeta debe llamarse `datos` (`data` también vale): el profesor tiene automatismos de verificación; con otra carpeta no se pierden puntos.
- (complementario) El resultado solo es único si el periodo, la columna y la fórmula son exactamente los del enunciado.

**Ejercicio 1 — Modularización y funciones**
- Crear `finanzas_utils.py` con las funciones del enunciado (nombres y firmas en el PDF, no leídos en clase): desviación estándar muestral, categorizar la volatilidad, calcular la volatilidad, calcular la rentabilidad.
- Desviación estándar muestral: dividir por N − 1, `s = √( Σ(xi − x̄)² / (n − 1) )`.
- El enunciado incluye valores de referencia (calculables "en papel") para comprobar las funciones.
- Entregar un `.py` y un notebook que lo importe y lo use; el profesor comprueba en el notebook si el módulo se importa y se usa. A partir de ahí puede hacerse todo en notebooks.
- (complementario) `Series.std()` usa n − 1 por defecto; `np.std` usa n (`ddof=0`).

**Ejercicio 2 — Tickers, Yahoo Finance y comparación**
- Pedir dos tickers por pantalla; mientras no haya dos válidos (con datos descargables de Yahoo Finance), seguir pidiendo.
- Descargar del 1/1/2024 al 31/12/2024, ambos incluidos; usar el cierre no ajustado (hay un parámetro para ello).
- Usar las funciones de `finanzas_utils.py`; si da muchos problemas, seguir de otra forma para que se evalúe el resto.
- Dos periodos por activo: diciembre de 2024 y el año 2024. En cada uno: rentabilidad (variación porcentual entre el primer y el último cierre, `R = P_último / P_primero − 1`) y volatilidad.
- Salida: frases comparativas (ej.: volatilidad y rentabilidad de cada activo en 2024 y en diciembre, y conclusión sobre cuál sería más rentable), generadas por código, no con un `print` fijo. El profesor mencionó el uso de `shift`.
- (complementario) En `yfinance`, el parámetro suele ser `auto_adjust` (por defecto `True` en las versiones recientes); `end` es exclusivo, comprobar el último día devuelto. La definición exacta de volatilidad está en el PDF.

**Ejercicio 3 — Cruce de medias móviles**
- `SAN.csv` del 1/1/2014 al 31/12/2018; medias móviles de 50 y 200 días; gráfico.
- Gráfico cuidado, con ejes legibles; se puede exportar como PNG, pero el código debe estar en el notebook.
- Cruce: día en que la media de 50 pasa por debajo o por encima de la de 200. Mínimo: clasificar cada uno como golden cross (la de 50 pasa por encima) o dead cross (lo contrario) y presentarlos en una tabla con fecha y tipo. Un gráfico de los cruces es bienvenido, no obligatorio.
- Consejo: comparar series con índices booleanos; se puede buscar el concepto, el PDF va guiando.
- (complementario)
```python
acima = ma50 > ma200
cruzou = acima != acima.shift(1)
```
  `False → True` es golden cross, `True → False` dead cross; ignorar la primera fila y los primeros días sin media de 200 (las comparaciones con `NaN` dan `False`).

**Ejercicio 4 — Serie temporal de Naturgy**
- Tres partes mínimas; el profesor valora ir un poco más allá.
- 1) Generar huecos: rango de fechas (probablemente "días naturales") y reindexar; las fechas sin precio son los nulos.
- 2) Contar los nulos y ejecutar un proceso de relleno visto en clase.
- 3) Reducir el ruido: `resample` de diario a mensual con datos de fin de mes, calcular medias, hacer un par de gráficos legibles y explicar lo que se ve (incluso si no hay nada claro).
- (complementario) `.last()` da el valor de cierre del mes, `.mean()` la media (suaviza más); alias `'ME'` (`'M'` obsoleto).

**Ejercicio 5 — Web scraping de Wikipedia**
- El más difícil, vale 2 puntos.
- Dos tablas: componentes del S&P 500 y cambios en el índice (fecha, quién entra, quién sale, motivo).
- Consejos: si Wikipedia da error 403, añadir `User-Agent` en los `headers` (explicado en el notebook de `requests` de la "clase 12"); las IA son muy buenas en scraping: se pueden usar y después revisar el código.
- Tareas: guardar cada tabla en un CSV (entregables); mostrar filas y columnas de cada una; empresa más antigua según la columna `Founded` (algunas celdas tienen varios años); empresa que más veces salió y que más veces entró (en caso de empate, máximo o mínimo según el enunciado).
- Los resultados pueden variar con el tiempo; no es un problema.
- (complementario) Definir y explicar en el notebook el criterio para `Founded` con varios años; `value_counts()` y la comparación con el máximo listan los empates.

**Entrega y evaluación (lo que consta en este texto)**
- Reglas detalladas en "Sobre la asignatura". De aquí: el Ej1 exige `.py` + notebook; código de los gráficos en el notebook; nombres de carpetas iguales facilitan la verificación automática; se valora ir más allá del mínimo y explicar lo que se ve; el Ej5 vale 2 puntos.

### Avisos y errores frecuentes
- Cambiar el periodo, la columna o la fórmula cambia el resultado: seguir el enunciado al pie de la letra.
- El diciembre "2004" que dijo el profesor es un lapsus: es diciembre de 2024.
- Cierre no ajustado en el Ej2 (`yfinance` ajusta por defecto, complementario).
- Comparaciones del Ej2 por código, no con frases fijas.
- Los primeros 199 días de la media de 200 son `NaN`; cuidado con los falsos cruces (complementario).
- Usar `np.std` sin `ddof=1` da la desviación poblacional (complementario).
- Con IA, revisar el código generado.

**Puntos abiertos:** plazo "el 24" (probablemente 24 de enero; confirmar en el campus); nombres, parámetros, definición de volatilidad (periodicidad, anualización) y umbrales de la categorización están en el PDF; uso de `REE.csv` por confirmar; el profesor dijo "3, 4 y 1" sin descarga, la diapositiva dice 3 y 4; en qué paso del Ej2 entra `shift`; si las medias del Ej3 usan histórico anterior a 2014; ¿"10 naturales" = días naturales?; criterio para `Founded` con varios años; nombre exacto del notebook de `requests` ("clase 12").
