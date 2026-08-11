import os

from barcode import Code128
from barcode.writer import ImageWriter


CARPETA_BARCODES = "barcodes/generados"


def generar_codigo_barras(codigo):
    os.makedirs(
        CARPETA_BARCODES,
        exist_ok=True
    )

    ruta = os.path.join(
        CARPETA_BARCODES,
        codigo
    )

    barcode = Code128(
        codigo,
        writer=ImageWriter()
    )

    ruta_generada = barcode.save(
        ruta,
        options={
            "write_text": True,
            "module_height": 10.0,
            "font_size": 8,
            "text_distance": 5.0,
            "quiet_zone": 2.0
        }
    )

    return ruta_generada