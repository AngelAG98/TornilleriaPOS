from database.conexion import obtener_conexion
from datetime import datetime


def obtener_productos_devolucion(venta_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            dv.id AS detalle_venta_id,
            dv.producto_id,
            p.codigo,
            p.descripcion,
            p.cabeza,
            p.rosca,
            p.diametro,
            p.largo,
            p.material,
            dv.cantidad,
            dv.precio,
            dv.subtotal,
            COALESCE(
                (
                    SELECT SUM(dd.cantidad)
                    FROM detalle_devoluciones dd
                    WHERE dd.detalle_venta_id = dv.id
                ),
                0
            ) AS cantidad_devuelta
        FROM detalle_ventas dv
        JOIN productos p
            ON p.id = dv.producto_id
        WHERE dv.venta_id = ?
        ORDER BY dv.id
    """, (
        venta_id,
    ))

    productos = cursor.fetchall()

    conexion.close()

    return productos

def registrar_devolucion(venta_id, productos):
    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        total = sum(
            producto["subtotal"]
            for producto in productos
        )

        cursor.execute("""
            INSERT INTO devoluciones (
                venta_id,
                fecha,
                total
            )
            VALUES (?, ?, ?)
        """, (
            venta_id,
            fecha,
            total
        ))

        devolucion_id = cursor.lastrowid

        for producto in productos:
            cursor.execute("""
                SELECT
                    cantidad
                FROM detalle_ventas
                WHERE id = ?
            """, (
                producto["detalle_venta_id"],
            ))

            detalle_venta = cursor.fetchone()

            cantidad_vendida = detalle_venta["cantidad"]

            cursor.execute("""
                SELECT
                    COALESCE(SUM(cantidad), 0) AS cantidad_devuelta
                FROM detalle_devoluciones
                WHERE detalle_venta_id = ?
            """, (
                producto["detalle_venta_id"],
            ))

            resultado = cursor.fetchone()

            cantidad_devuelta = resultado["cantidad_devuelta"]

            disponible = (
                cantidad_vendida
                - cantidad_devuelta
            )

            if producto["cantidad"] > disponible:
                raise Exception(
                    "La cantidad a devolver supera "
                    "la cantidad disponible."
                )

            cursor.execute("""
                INSERT INTO detalle_devoluciones (
                    devolucion_id,
                    detalle_venta_id,
                    producto_id,
                    cantidad,
                    precio,
                    subtotal
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                devolucion_id,
                producto["detalle_venta_id"],
                producto["producto_id"],
                producto["cantidad"],
                producto["precio"],
                producto["subtotal"]
            ))

            cursor.execute("""
                UPDATE productos
                SET existencia = existencia + ?
                WHERE id = ?
            """, (
                producto["cantidad"],
                producto["producto_id"]
            ))

        conexion.commit()

        return devolucion_id

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()