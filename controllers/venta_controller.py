from database.conexion import obtener_conexion
from datetime import datetime
from tickets.ticket_generator import generar_ticket

def obtener_siguiente_folio():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT MAX(folio)
        FROM ventas
    """)

    resultado = cursor.fetchone()

    conexion.close()

    if resultado[0] is None:
        return 1

    return resultado[0] + 1


def guardar_venta(conexion, folio, total):
    cursor = conexion.cursor()

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO ventas (
            folio,
            fecha,
            total,
            estado
        )
        VALUES (?, ?, ?, ?)
    """, (
        folio,
        fecha,
        total,
        "COMPLETADA"
    ))

    return cursor.lastrowid


def guardar_detalle(conexion, venta_id, productos):
    cursor = conexion.cursor()

    for producto in productos:
        cursor.execute("""
            INSERT INTO detalle_ventas (
                venta_id,
                producto_id,
                cantidad,
                precio,
                subtotal
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            venta_id,
            producto["producto_id"],
            producto["cantidad"],
            producto["precio"],
            producto["subtotal"]
        ))


def descontar_existencias(conexion, productos):
    cursor = conexion.cursor()

    for producto in productos:

        cursor.execute("""
            SELECT existencia
            FROM productos
            WHERE id = ?
        """, (
            producto["producto_id"],
        ))

        existencia = cursor.fetchone()["existencia"]

        if existencia < producto["cantidad"]:
            raise Exception(
                f"No hay suficiente existencia para el producto {producto['producto_id']}"
            )

        cursor.execute("""
            UPDATE productos
            SET existencia = existencia - ?
            WHERE id = ?
        """, (
            producto["cantidad"],
            producto["producto_id"]
        ))

def registrar_venta(folio, total, productos):
    conexion = obtener_conexion()

    try:
        venta_id = guardar_venta(
            conexion,
            folio,
            total
        )

        guardar_detalle(
            conexion,
            venta_id,
            productos
        )

        descontar_existencias(
            conexion,
            productos
        )

        conexion.commit()

        generar_ticket(
            venta_id,
            imprimir=True,
            abrir=True
        )

        return venta_id

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()