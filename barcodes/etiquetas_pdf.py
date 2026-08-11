import os
import tempfile

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

from barcodes.barcode_generator import generar_codigo_barras


ANCHO_ETIQUETA = 40 * mm
ALTO_ETIQUETA = 20 * mm

MARGEN_X = 10 * mm
MARGEN_Y = 10 * mm

ESPACIO_X = 5 * mm
ESPACIO_Y = 5 * mm


def generar_pdf_etiquetas(productos, ruta_salida="etiquetas.pdf"):
    ancho_pagina, alto_pagina = letter

    pdf = canvas.Canvas(
        ruta_salida,
        pagesize=letter
    )

    x = MARGEN_X
    y = alto_pagina - MARGEN_Y - ALTO_ETIQUETA

    for producto in productos:
        codigo = producto["codigo"]
        copias = producto["copias"]

        ruta_codigo = generar_codigo_barras(codigo)

        for _ in range(copias):
            pdf.drawImage(
                ruta_codigo,
                x,
                y,
                width=ANCHO_ETIQUETA,
                height=ALTO_ETIQUETA,
                preserveAspectRatio=True,
                anchor="c"
            )

            x += ANCHO_ETIQUETA + ESPACIO_X

            if x + ANCHO_ETIQUETA > ancho_pagina - MARGEN_X:
                x = MARGEN_X
                y -= ALTO_ETIQUETA + ESPACIO_Y

            if y < MARGEN_Y:
                pdf.showPage()

                x = MARGEN_X
                y = alto_pagina - MARGEN_Y - ALTO_ETIQUETA

    pdf.save()

    return ruta_salida