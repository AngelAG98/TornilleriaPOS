from database.conexion import obtener_conexion


def crear_tablas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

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

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        folio INTEGER NOT NULL UNIQUE,
        fecha TEXT NOT NULL,
        total REAL NOT NULL,
        estado TEXT NOT NULL DEFAULT 'COMPLETADA'
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detalle_ventas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venta_id INTEGER NOT NULL,
        producto_id INTEGER NOT NULL,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        subtotal REAL NOT NULL,

        FOREIGN KEY (venta_id)
            REFERENCES ventas(id),

        FOREIGN KEY (producto_id)
            REFERENCES productos(id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS devoluciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venta_id INTEGER NOT NULL,
        fecha TEXT NOT NULL,
        total REAL NOT NULL,

        FOREIGN KEY (venta_id)
            REFERENCES ventas(id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detalle_devoluciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        devolucion_id INTEGER NOT NULL,
        detalle_venta_id INTEGER NOT NULL,
        producto_id INTEGER NOT NULL,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        subtotal REAL NOT NULL,

        FOREIGN KEY (devolucion_id)
            REFERENCES devoluciones(id),

        FOREIGN KEY (detalle_venta_id)
            REFERENCES detalle_ventas(id),

        FOREIGN KEY (producto_id)
            REFERENCES productos(id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS compras (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        folio INTEGER NOT NULL UNIQUE,
        fecha TEXT NOT NULL,
        proveedor TEXT,
        total REAL NOT NULL,
        estado TEXT NOT NULL DEFAULT 'COMPLETADA'
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detalle_compras (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        compra_id INTEGER NOT NULL,
        producto_id INTEGER NOT NULL,
        cantidad INTEGER NOT NULL,
        costo REAL NOT NULL,
        subtotal REAL NOT NULL,

        FOREIGN KEY (compra_id)
            REFERENCES compras(id),

        FOREIGN KEY (producto_id)
            REFERENCES productos(id)
    );
    """)
    
    conexion.commit()
    conexion.close()

    print("✅ Base de datos creada correctamente.")


if __name__ == "__main__":
    crear_tablas()