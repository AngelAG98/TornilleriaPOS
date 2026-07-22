from database.conexion import obtener_conexion

def crear_tablas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT UNIQUE,
        categoria TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        diametro TEXT,
        largo TEXT,
        material TEXT,
        cabeza TEXT,
        rosca TEXT,
        existencia INTEGER DEFAULT 0,
        precio_pieza REAL NOT NULL,
        precio_ciento REAL,
        costo REAL,
        minimo INTEGER DEFAULT 0,
        ubicacion TEXT,
        activo INTEGER DEFAULT 1
    );
    """)

    conexion.commit()
    conexion.close()

    print("✅ Base de datos creada correctamente.")

if __name__ == "__main__":
    crear_tablas()