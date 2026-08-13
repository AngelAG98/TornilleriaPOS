from database.conexion import obtener_conexion


def obtener_resumen_del_dia():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS cantidad_ventas,

            COALESCE(SUM(v.total), 0) AS total_bruto,

            COALESCE(
                SUM(
                    (
                        SELECT COALESCE(SUM(d.total), 0)
                        FROM devoluciones d
                        WHERE d.venta_id = v.id
                    )
                ),
                0
            ) AS total_devuelto

        FROM ventas v
        WHERE DATE(v.fecha) = DATE('now', 'localtime')
          AND v.estado = 'COMPLETADA'
    """)

    resumen = cursor.fetchone()

    conexion.close()

    return resumen

def obtener_ventas_del_dia():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            total
        FROM ventas
        WHERE DATE(fecha) = DATE('now', 'localtime')
          AND estado = 'COMPLETADA'
        ORDER BY fecha DESC
    """)

    ventas = cursor.fetchall()

    conexion.close()

    return ventas

def obtener_resumen_por_fechas(fecha_desde, fecha_hasta):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS cantidad_ventas,

            COALESCE(SUM(v.total), 0) AS total_bruto,

            COALESCE(
                SUM(
                    (
                        SELECT COALESCE(SUM(d.total), 0)
                        FROM devoluciones d
                        WHERE d.venta_id = v.id
                    )
                ),
                0
            ) AS total_devuelto

        FROM ventas v
        WHERE DATE(v.fecha) BETWEEN DATE(?) AND DATE(?)
          AND v.estado = 'COMPLETADA'
    """, (
        fecha_desde,
        fecha_hasta
    ))

    resumen = cursor.fetchone()

    conexion.close()

    return resumen

def obtener_ventas_por_fechas(fecha_desde, fecha_hasta):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            folio,
            fecha,
            total
        FROM ventas
        WHERE DATE(fecha) BETWEEN DATE(?) AND DATE(?)
          AND estado = 'COMPLETADA'
        ORDER BY fecha DESC
    """, (
        fecha_desde,
        fecha_hasta
    ))

    ventas = cursor.fetchall()

    conexion.close()

    return ventas