from database.conexion import obtener_conexion


def obtener_ventas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            total,
            estado
        FROM ventas
        ORDER BY id DESC
    """)

    ventas = cursor.fetchall()

    conexion.close()

    return ventas

def obtener_venta(venta_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            total,
            estado
        FROM ventas
        WHERE id = ?
    """, (venta_id,))

    venta = cursor.fetchone()

    conexion.close()

    return venta

def obtener_detalle_venta(venta_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            p.codigo,
            p.descripcion,
            p.cabeza,
            p.rosca,
            p.diametro,
            p.largo,
            p.material,
            dv.cantidad,
            dv.precio,
            dv.subtotal
        FROM detalle_ventas dv
        JOIN productos p
            ON dv.producto_id = p.id
        WHERE dv.venta_id = ?
    """, (venta_id,))

    detalle = cursor.fetchall()

    conexion.close()

    return detalle
