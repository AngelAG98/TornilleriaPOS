from database.conexion import obtener_conexion


def obtener_productos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM productos
        ORDER BY descripcion
    """)

    productos = cursor.fetchall()
    conexion.close()

    return productos


def guardar_producto(
    codigo,
    categoria,
    descripcion,
    diametro,
    largo,
    material,
    cabeza,
    rosca,
    existencia,
    precio_pieza,
    precio_ciento,
    costo,
    minimo,
    ubicacion
):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos (
            codigo,
            categoria,
            descripcion,
            diametro,
            largo,
            material,
            cabeza,
            rosca,
            existencia,
            precio_pieza,
            precio_ciento,
            costo,
            minimo,
            ubicacion
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        codigo,
        categoria,
        descripcion,
        diametro,
        largo,
        material,
        cabeza,
        rosca,
        existencia,
        precio_pieza,
        precio_ciento,
        costo,
        minimo,
        ubicacion
    ))

    conexion.commit()
    conexion.close()