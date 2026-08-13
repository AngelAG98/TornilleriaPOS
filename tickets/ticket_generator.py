from datetime import datetime

import os
import subprocess
import sys

from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from controllers.historial_controller import (
    obtener_venta,
    obtener_detalle_venta,
)

ANCHO_TICKET = 80 * mm
MARGEN_X = 5 * mm


class TicketPDF:
    def __init__(self, ruta_salida, alto_ticket):
        self.ruta_salida = ruta_salida
        self.alto_ticket = alto_ticket

        self.pdf = canvas.Canvas(
            ruta_salida,
            pagesize=(ANCHO_TICKET, alto_ticket),
        )

        self.y = alto_ticket - 8 * mm

    def espacio(self, milimetros=3):
        self.y -= milimetros * mm

    def linea(self):
        self.pdf.line(
            MARGEN_X,
            self.y,
            ANCHO_TICKET - MARGEN_X,
            self.y,
        )

        self.espacio(3)

    def texto(
        self,
        texto,
        fuente="Helvetica",
        tamano=8,
    ):
        self.pdf.setFont(fuente, tamano)

        self.pdf.drawString(
            MARGEN_X,
            self.y,
            texto,
        )

        self.y -= 4 * mm

    def texto_derecha(
        self,
        texto,
        fuente="Helvetica",
        tamano=8,
    ):
        self.pdf.setFont(fuente, tamano)

        self.pdf.drawRightString(
            ANCHO_TICKET - MARGEN_X,
            self.y,
            texto,
        )

        self.y -= 4 * mm

    def centrado(
        self,
        texto,
        fuente="Helvetica",
        tamano=8,
    ):
        self.pdf.setFont(fuente, tamano)

        self.pdf.drawCentredString(
            ANCHO_TICKET / 2,
            self.y,
            texto,
        )

        self.y -= 4 * mm

    def encabezado(self):
        self.centrado(
            "TORNICENTRO DE ACÁMBARO",
            "Helvetica-Bold",
            11,
        )

        self.centrado(
            "Tornillos, Tuercas, Birlos y Perno Agrícola",
            "Helvetica",
            7,
        )

        self.espacio(2)
        self.linea()

    def datos_venta(self, folio, fecha, hora):
        self.texto(f"Folio: {folio:06d}")
        self.texto(f"Fecha: {fecha}")
        self.texto(f"Hora: {hora}")

        self.linea()

    def encabezado_productos(self):
        self.pdf.setFont("Helvetica-Bold", 7)

        self.pdf.drawString(
            MARGEN_X + 30 * mm,
            self.y,
            "Unit."
        )

        self.pdf.drawRightString(
            ANCHO_TICKET - MARGEN_X,
            self.y,
            "Importe"
        )

        self.y -= 4 * mm

    def producto(self, producto):
        descripcion = construir_descripcion(producto)

        encabezado = (
            f'{producto["cantidad"]} x '
            f"{descripcion}"
        )

        lineas = dividir_texto(
            encabezado,
            ANCHO_TICKET - 10 * mm,
            "Helvetica",
            8,
        )

        for linea in lineas:
            self.texto(linea)

        self.pdf.setFont("Helvetica", 8)

        self.pdf.drawString(
            MARGEN_X + 30 * mm,
            self.y,
            f'${producto["precio"]:.2f}'
        )

        self.pdf.drawRightString(
            ANCHO_TICKET - MARGEN_X,
            self.y,
            f'${producto["subtotal"]:.2f}'
        )

        self.y -= 4 * mm

        self.espacio(2)

    def total(self, total):
        self.linea()

        self.espacio(5)

        self.texto_derecha(
            f"TOTAL: ${total:.2f}",
            "Helvetica-Bold",
            11,
        )

        self.espacio(3)

        self.linea()

    def pie(self):
        self.espacio(2)

        self.centrado(
            "Gracias por su compra",
            "Helvetica-Bold",
            8,
        )

    def guardar(self):
        self.pdf.save()


def construir_descripcion(producto):
    partes = [
        producto["descripcion"],
        producto["cabeza"],
        producto["rosca"],
        producto["diametro"],
    ]

    if producto["largo"]:
        partes.append(
            f'x {producto["largo"]}'
        )

    partes.append(
        producto["material"]
    )

    return " ".join(
        str(parte).strip()
        for parte in partes
        if parte and str(parte).strip()
    )


def dividir_texto(
    texto,
    ancho_maximo,
    fuente="Helvetica",
    tamano=8,
):
    palabras = texto.split()
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        prueba = f"{linea_actual} {palabra}".strip()

        ancho = stringWidth(
            prueba,
            fuente,
            tamano,
        )

        if ancho <= ancho_maximo:
            linea_actual = prueba
        else:
            if linea_actual:
                lineas.append(linea_actual)

            linea_actual = palabra

    if linea_actual:
        lineas.append(linea_actual)

    return lineas


def calcular_alto_ticket(productos):
    alto = 90 * mm
    ancho_descripcion = ANCHO_TICKET - 10 * mm

    for producto in productos:
        descripcion = construir_descripcion(producto)

        encabezado = (
            f'{producto["cantidad"]} x '
            f"{descripcion}"
        )

        lineas = dividir_texto(
            encabezado,
            ancho_descripcion,
            "Helvetica",
            8,
        )

        alto += len(lineas) * 4 * mm
        alto += 10 * mm

    return alto

def abrir_archivo(ruta):
    ruta_absoluta = os.path.abspath(ruta)

    try:
        if sys.platform == "win32":
            os.startfile(ruta_absoluta)

        elif sys.platform == "darwin":
            subprocess.Popen(["open", ruta_absoluta])

        else:
            subprocess.Popen(["xdg-open", ruta_absoluta])

    except Exception as e:
        print(f"No fue posible abrir el ticket: {e}")

def imprimir_archivo(ruta):
    ruta_absoluta = os.path.abspath(ruta)

    try:
        if sys.platform == "win32":
            os.startfile(ruta_absoluta, "print")
        else:
            subprocess.run(
                ["lp", ruta_absoluta],
                check=True
            )

    except Exception as e:
        print(f"No fue posible imprimir el ticket: {e}")

def imprimir_ticket_termico(venta, productos):
    ESC = b"\x1b"
    GS = b"\x1d"

    datos = bytearray()

    datos += ESC + b"@"

    datos += ESC + b"a\x01"

    datos += "TORNICENTRO DE ACAMBARO\n".encode(
        "cp850",
        errors="replace"
    )

    datos += "Tornillos, Tuercas, Birlos\n".encode(
        "cp850",
        errors="replace"
    )

    datos += "y Perno Agricola\n".encode(
        "cp850",
        errors="replace"
    )

    datos += b"\n"

    datos += ESC + b"a\x00"

    fecha_hora = datetime.strptime(
        venta["fecha"],
        "%Y-%m-%d %H:%M:%S"
    )

    fecha = fecha_hora.strftime("%d/%m/%Y")
    hora = fecha_hora.strftime("%H:%M:%S")

    datos += f'Folio: {venta["folio"]:06d}\n'.encode("cp850")
    datos += f"Fecha: {fecha}\n".encode("cp850")
    datos += f"Hora: {hora}\n".encode("cp850")

    datos += b"------------------------------------------\n"

    for producto in productos:
        descripcion = construir_descripcion(producto)

        datos += (
            f'{producto["cantidad"]} x {descripcion}\n'
        ).encode("cp850", errors="replace")

        datos += (
            f'Unit: ${producto["precio"]:.2f}   '
            f'Importe: ${producto["subtotal"]:.2f}\n'
        ).encode("cp850")

        datos += b"\n"

    datos += b"------------------------------------------\n"

    # Negrita
    datos += ESC + b"E\x01"

    datos += (
        f'TOTAL: ${venta["total"]:.2f}\n'
    ).encode("cp850")

    datos += ESC + b"E\x00"

    datos += b"\n"

    # Centrar
    datos += ESC + b"a\x01"
    datos += "Gracias por su compra\n".encode("cp850")

    # Avanzar papel
    datos += b"\n\n\n"

    # Corte
    datos += GS + b"V\x00"

    proceso = subprocess.run(
        ["lp", "-d", "PDV-80I", "-o", "raw"],
        input=bytes(datos),
        check=True
    )

    return proceso

def generar_ticket(
    venta_id,
    imprimir=False,
    abrir=False
):
    venta = obtener_venta(venta_id)

    if venta is None:
        raise ValueError(
            f"No existe la venta con id {venta_id}."
        )

    productos = obtener_detalle_venta(venta_id)

    fecha_hora = datetime.strptime(
        venta["fecha"],
        "%Y-%m-%d %H:%M:%S",
    )

    fecha = fecha_hora.strftime("%d/%m/%Y")
    hora = fecha_hora.strftime("%H:%M:%S")

    alto_ticket = calcular_alto_ticket(productos)

    ruta_salida = (
        f'tickets/ticket_{venta["folio"]:06d}.pdf'
    )

    ticket = TicketPDF(
        ruta_salida,
        alto_ticket,
    )

    ticket.encabezado()

    ticket.datos_venta(
        venta["folio"],
        fecha,
        hora,
    )

    ticket.encabezado_productos()

    for producto in productos:
        ticket.producto(producto)

    ticket.total(
        venta["total"]
    )

    ticket.pie()
    ticket.guardar()

    if imprimir:
        imprimir_ticket_termico(
            venta,
            productos
        )

    if abrir:
        abrir_archivo(ruta_salida)

    return ruta_salida

if __name__ == "__main__":
    ruta = generar_ticket(3)
    print(f"Ticket generado: {ruta}")
