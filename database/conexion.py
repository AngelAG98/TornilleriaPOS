import sqlite3
from pathlib import Path

#Ruta donde se guarda la base de datos
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "tornilleria.db"

def obtener_conexion():
    """Devuelve una conexion a la base de datos SQLite."""
    conexion = sqlite3.connect(DB_PATH)
    conexion.row_factory = sqlite3.Row #Permite acceder a columnas por nombre
    return conexion