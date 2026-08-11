from database.conexion import obtener_conexion
from datetime import datetime


def obtener_siguiente_folio_compra():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT MAX(folio)
        FROM compras
    """)

    resultado = cursor.fetchone()

    conexion.close()

    if resultado[0] is None:
        return 1

    return resultado[0] + 1

def guardar_compra(conexion, folio, proveedor, total):
    cursor = conexion.cursor()

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO compras (
            folio,
            fecha,
            proveedor,
            total,
            estado
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        folio,
        fecha,
        proveedor,
        total,
        "COMPLETADA"
    ))

    return cursor.lastrowid

def guardar_detalle_compra(conexion, compra_id, productos):
    cursor = conexion.cursor()

    for producto in productos:
        cursor.execute("""
            INSERT INTO detalle_compras (
                compra_id,
                producto_id,
                cantidad,
                costo,
                subtotal
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            compra_id,
            producto["producto_id"],
            producto["cantidad"],
            producto["costo"],
            producto["subtotal"]
        ))

def actualizar_inventario_compra(conexion, productos):
    cursor = conexion.cursor()

    for producto in productos:
        cursor.execute("""
            SELECT
                existencia,
                costo
            FROM productos
            WHERE id = ?
        """, (
            producto["producto_id"],
        ))

        producto_actual = cursor.fetchone()

        existencia_actual = producto_actual["existencia"]
        costo_actual = producto_actual["costo"] or 0

        cantidad_nueva = producto["cantidad"]
        costo_nuevo = producto["costo"]

        existencia_total = (
            existencia_actual + cantidad_nueva
        )

        # Si no existe un costo anterior,
        # usar directamente el costo nuevo
        if costo_actual == 0:
            costo_final = costo_nuevo

        # Si el costo nuevo es mayor,
        # actualizar al costo más alto
        elif costo_nuevo > costo_actual:
            costo_final = costo_nuevo

        # Si el costo nuevo es menor,
        # calcular promedio ponderado
        elif costo_nuevo < costo_actual:
            costo_final = (
                (existencia_actual * costo_actual)
                + (cantidad_nueva * costo_nuevo)
            ) / existencia_total

        # Si ambos costos son iguales,
        # mantener el costo actual
        else:
            costo_final = costo_actual

        cursor.execute("""
            UPDATE productos
            SET
                existencia = ?,
                costo = ?
            WHERE id = ?
        """, (
            existencia_total,
            costo_final,
            producto["producto_id"]
        ))

def registrar_compra(folio, proveedor, total, productos):
    conexion = obtener_conexion()

    try:
        compra_id = guardar_compra(
            conexion,
            folio,
            proveedor,
            total
        )

        guardar_detalle_compra(
            conexion,
            compra_id,
            productos
        )

        actualizar_inventario_compra(
            conexion,
            productos
        )

        conexion.commit()

        return compra_id


    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()

def obtener_compras():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            proveedor,
            total,
            estado
        FROM compras
        ORDER BY fecha DESC
    """)

    compras = cursor.fetchall()

    conexion.close()

    return compras

def obtener_detalle_compra(compra_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            detalle_compras.id,
            detalle_compras.producto_id,
            productos.codigo,
            productos.descripcion,
            productos.cabeza,
            productos.rosca,
            productos.diametro,
            productos.largo,
            productos.material,
            detalle_compras.cantidad,
            detalle_compras.costo,
            detalle_compras.subtotal
        FROM detalle_compras
        INNER JOIN productos
            ON productos.id = detalle_compras.producto_id
        WHERE detalle_compras.compra_id = ?
        ORDER BY detalle_compras.id
    """, (
        compra_id,
    ))

    productos = cursor.fetchall()

    conexion.close()

    return productos

def obtener_compras_por_fechas(fecha_desde, fecha_hasta):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            proveedor,
            total,
            estado
        FROM compras
        WHERE DATE(fecha) BETWEEN DATE(?) AND DATE(?)
        ORDER BY fecha DESC
    """, (
        fecha_desde,
        fecha_hasta
    ))

    compras = cursor.fetchall()

    conexion.close()

    return compras