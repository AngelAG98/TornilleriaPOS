import sys
import os
import subprocess
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QDialog,
    QPushButton,
    QMessageBox
)

from views.cambiar_cantidad import CambiarCantidad
from views.etiquetas import Ui_MainWindow
from controllers.producto_controller import obtener_producto_por_codigo
from barcodes.etiquetas_pdf import generar_pdf_etiquetas
from datetime import datetime


class EtiquetasWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.configurar_tabla()

        # El cursor inicia automáticamente en buscar producto
        self.ui.txtBuscarProducto.setFocus()
        self.ui.btnAgregar.clicked.connect(
            self.buscar_producto
        )

        self.ui.txtBuscarProducto.returnPressed.connect(
            self.buscar_producto
        )

        self.ui.btnGenerarPDF.clicked.connect(
            self.generar_pdf
        )

        self.ui.btnImprimir.clicked.connect(
            self.imprimir_etiquetas
        )



    def configurar_tabla(self):
        self.ui.tblEtiquetas.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblEtiquetas.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblEtiquetas.verticalHeader().setVisible(False)

        header = self.ui.tblEtiquetas.horizontalHeader()

        # Código
        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Fixed
        )

        # Producto ocupa el espacio disponible
        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )

        # Etiquetas
        header.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.Fixed
        )

        # Acción
        header.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.Fixed
        )

        self.ui.tblEtiquetas.setColumnWidth(0, 110)
        self.ui.tblEtiquetas.setColumnWidth(2, 100)
        self.ui.tblEtiquetas.setColumnWidth(3, 100)

    def buscar_producto(self):
        codigo = self.ui.txtBuscarProducto.text().strip()

        if not codigo:
            return

        producto = obtener_producto_por_codigo(codigo)

        if producto is None:
            print(f"No se encontró el producto: {codigo}")
            return
        
        for fila in range(self.ui.tblEtiquetas.rowCount()):
            codigo_existente = self.ui.tblEtiquetas.item(
                fila,
                0
            ).text()

            if codigo_existente == producto["codigo"]:
                dialogo = CambiarCantidad()

                resultado = dialogo.exec()

                if resultado == QDialog.DialogCode.Accepted:
                    cantidad_extra = dialogo.obtener_cantidad()

                    cantidad_actual = int(
                        self.ui.tblEtiquetas.item(
                            fila,
                            2
                        ).text()
                    )

                    nueva_cantidad = cantidad_actual + cantidad_extra

                    self.ui.tblEtiquetas.setItem(
                        fila,
                        2,
                        QTableWidgetItem(str(nueva_cantidad))
                    )

                    self.actualizar_total_etiquetas()

                self.ui.txtBuscarProducto.clear()
                self.ui.txtBuscarProducto.setFocus()
                return

        dialogo = CambiarCantidad()

        resultado = dialogo.exec()

        if resultado == QDialog.DialogCode.Accepted:
            cantidad = dialogo.obtener_cantidad()

            self.agregar_producto_tabla(
                producto,
                cantidad
            )

        self.ui.txtBuscarProducto.clear()
        self.ui.txtBuscarProducto.setFocus()

    def agregar_producto_tabla(self, producto, cantidad):
        fila = self.ui.tblEtiquetas.rowCount()
        self.ui.tblEtiquetas.insertRow(fila)

        partes_descripcion = [
            producto["descripcion"],
            producto["cabeza"],
            producto["rosca"],
            producto["diametro"],
        ]

        if producto["largo"]:
            partes_descripcion.append(
                f'x {producto["largo"]}'
            )

        partes_descripcion.append(
            producto["material"]
        )

        descripcion_completa = " ".join(
            str(parte).strip()
            for parte in partes_descripcion
            if parte and str(parte).strip()
        )

        self.ui.tblEtiquetas.setItem(
            fila,
            0,
            QTableWidgetItem(
                producto["codigo"]
            )
        )

        self.ui.tblEtiquetas.setItem(
            fila,
            1,
            QTableWidgetItem(
                descripcion_completa
            )
        )

        self.ui.tblEtiquetas.setItem(
            fila,
            2,
            QTableWidgetItem(
                str(cantidad)
            )
        )

        btn_eliminar = QPushButton(
            "Eliminar"
        )

        btn_eliminar.clicked.connect(
            lambda _, boton=btn_eliminar: self.eliminar_producto(boton)
        )

        self.ui.tblEtiquetas.setCellWidget(
            fila,
            3,
            btn_eliminar
        )

        self.actualizar_total_etiquetas()

    def eliminar_producto(self, boton):
        for fila in range(self.ui.tblEtiquetas.rowCount()):
            if self.ui.tblEtiquetas.cellWidget(fila, 3) == boton:
                self.ui.tblEtiquetas.removeRow(fila)
                break

        self.actualizar_total_etiquetas()
        self.ui.txtBuscarProducto.setFocus()

    def actualizar_total_etiquetas(self):
        total = 0

        for fila in range(self.ui.tblEtiquetas.rowCount()):
            item_cantidad = self.ui.tblEtiquetas.item(
                fila,
                2
            )

            if item_cantidad is not None:
                total += int(item_cantidad.text())

        self.ui.lblTotalEtiquetas.setText(
            f"Total de etiquetas: {total}"
        )

    def generar_pdf(self):
        if self.ui.tblEtiquetas.rowCount() == 0:
            return

        productos = []

        for fila in range(self.ui.tblEtiquetas.rowCount()):
            codigo = self.ui.tblEtiquetas.item(
                fila,
                0
            ).text()

            cantidad = int(
                self.ui.tblEtiquetas.item(
                    fila,
                    2
                ).text()
            )

            productos.append({
                "codigo": codigo,
                "copias": cantidad
            })

        carpeta = "etiquetas_generadas"

        os.makedirs(
            carpeta,
            exist_ok=True
        )

        fecha_hora = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        nombre_archivo = f"etiquetas_{fecha_hora}.pdf"

        ruta = os.path.join(
            carpeta,
            nombre_archivo
        )

        ruta = generar_pdf_etiquetas(
            productos,
            ruta
        )

        QMessageBox.information(
            self,
            "PDF generado",
            f"Las etiquetas se generaron correctamente.\n\n{ruta}"
        )

        self.ui.tblEtiquetas.setRowCount(0)

        self.actualizar_total_etiquetas()

        self.ui.txtBuscarProducto.clear()
        self.ui.txtBuscarProducto.setFocus()

    def imprimir_etiquetas(self):
        if self.ui.tblEtiquetas.rowCount() == 0:
            QMessageBox.warning(
                self,
                "Sin etiquetas",
                "Agrega al menos un producto antes de imprimir."
            )
            return

        productos = []

        for fila in range(self.ui.tblEtiquetas.rowCount()):
            codigo = self.ui.tblEtiquetas.item(
                fila,
                0
            ).text()

            cantidad = int(
                self.ui.tblEtiquetas.item(
                    fila,
                    2
                ).text()
            )

            productos.append({
                "codigo": codigo,
                "copias": cantidad
            })

        carpeta = "etiquetas_generadas"

        os.makedirs(
            carpeta,
            exist_ok=True
        )

        fecha_hora = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        nombre_archivo = (
            f"etiquetas_{fecha_hora}.pdf"
        )

        ruta = os.path.join(
            carpeta,
            nombre_archivo
        )

        generar_pdf_etiquetas(
            productos,
            ruta
        )

        subprocess.run(
            [
                "lp",
                "-d",
                "Brother_DCP_T730DW",
                ruta
            ],
            check=True
        )

        QMessageBox.information(
            self,
            "Etiquetas impresas",
            "Las etiquetas se enviaron correctamente a la impresora."
        )

        self.ui.tblEtiquetas.setRowCount(0)
        self.actualizar_total_etiquetas()

        self.ui.txtBuscarProducto.clear()
        self.ui.txtBuscarProducto.setFocus()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = EtiquetasWindow()
    ventana.show()

    sys.exit(app.exec())