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

def codigo_existe(codigo):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id
        FROM productos
        WHERE codigo = ?
    """, (codigo,))

    producto = cursor.fetchone()
    conexion.close()

    return producto is not None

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