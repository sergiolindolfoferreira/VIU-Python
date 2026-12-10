"""
Conexión de la app con la carpeta entrega/.

La app no copia las funciones del Ejercicio 1: importa el mismo
finanzas_utils.py que se entrega, para que la app y los notebooks
calculen siempre con el mismo código.
"""

import sys
from pathlib import Path

# app/logica/entrega.py -> la raíz del repositorio está dos niveles por encima de app/
RAIZ_REPO = Path(__file__).resolve().parents[2]
RUTA_ENTREGA = RAIZ_REPO / "entrega"
RUTA_DATOS = RUTA_ENTREGA / "datos"

# Añadimos entrega/ a la ruta de búsqueda de módulos para poder hacer "import finanzas_utils"
if str(RUTA_ENTREGA) not in sys.path:
    sys.path.insert(0, str(RUTA_ENTREGA))

import finanzas_utils as fu  # noqa: E402  (tiene que ir después de ajustar sys.path)

__all__ = ["fu", "RAIZ_REPO", "RUTA_ENTREGA", "RUTA_DATOS"]
