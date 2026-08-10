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

def obtener_producto_por_codigo(codigo):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM productos
        WHERE LOWER(codigo) = LOWER(?)
    """, (codigo,))

    producto = cursor.fetchone()
    conexion.close()

    return producto

def actualizar_producto(
    producto_id,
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
        UPDATE productos
        SET
            codigo = ?,
            categoria = ?,
            descripcion = ?,
            diametro = ?,
            largo = ?,
            material = ?,
            cabeza = ?,
            rosca = ?,
            existencia = ?,
            precio_pieza = ?,
            precio_ciento = ?,
            costo = ?,
            minimo = ?,
            ubicacion = ?
        WHERE id = ?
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
        ubicacion,
        producto_id
    ))

    conexion.commit()
    conexion.close()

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

def eliminar_producto(producto_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM productos
        WHERE id = ?
    """, (producto_id,))

    conexion.commit()
    conexion.close()