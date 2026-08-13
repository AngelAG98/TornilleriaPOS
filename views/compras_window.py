import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QHeaderView,
    QAbstractItemView,
    QTableWidgetItem,
    QDialog,
    QMessageBox,
    QPushButton
)
from PySide6.QtCore import Signal

from views.compras import Ui_MainWindow
from controllers.compra_controller import obtener_siguiente_folio_compra
from controllers.producto_controller import obtener_producto_por_codigo
from views.agregar_compra_window import AgregarCompraDialog
from controllers.compra_controller import registrar_compra
from views.cambiar_cantidad import CambiarCantidad

class ComprasWindow(QMainWindow):
    compra_registrada = Signal()
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.configurar_tabla()
        self.cargar_folio()

        self.ui.txtBuscarProducto.setFocus()

        self.ui.btnBuscarProducto.clicked.connect(
            self.buscar_producto
        )

        self.ui.txtBuscarProducto.returnPressed.connect(
            self.buscar_producto
        )
        
        self.ui.btnGuardarCompra.clicked.connect(
            self.guardar_compra
        )

        self.ui.tblProductosCompra.cellDoubleClicked.connect(
            self.cambiar_cantidad_producto
        )
                

    def configurar_tabla(self):
        self.ui.tblProductosCompra.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblProductosCompra.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblProductosCompra.verticalHeader().setVisible(False)

        header = self.ui.tblProductosCompra.horizontalHeader()

        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Fixed
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.Fixed
        )

        header.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.Fixed
        )

        header.setSectionResizeMode(
            4,
            QHeaderView.ResizeMode.Fixed
        )

        header.setSectionResizeMode(
            5,
            QHeaderView.ResizeMode.Fixed
        )

        self.ui.tblProductosCompra.setColumnWidth(0, 110)
        self.ui.tblProductosCompra.setColumnWidth(2, 90)
        self.ui.tblProductosCompra.setColumnWidth(3, 100)
        self.ui.tblProductosCompra.setColumnWidth(4, 110)
        self.ui.tblProductosCompra.setColumnWidth(5, 100)

    def cargar_folio(self):
        folio = obtener_siguiente_folio_compra()

        self.ui.txtFolio.setText(
            f"{folio:06d}"
        )

    def buscar_producto(self):
        codigo = self.ui.txtBuscarProducto.text().strip()

        if not codigo:
            return

        producto = obtener_producto_por_codigo(codigo)

        if producto is None:
            print(f"No se encontró el producto: {codigo}")
            return

        for fila in range(self.ui.tblProductosCompra.rowCount()):
            codigo_existente = self.ui.tblProductosCompra.item(
                fila,
                0
            ).text()

            if codigo_existente == producto["codigo"]:
                dialogo = CambiarCantidad()

                resultado = dialogo.exec()

                if resultado == QDialog.DialogCode.Accepted:
                    cantidad_extra = dialogo.obtener_cantidad()

                    cantidad_actual = int(
                        self.ui.tblProductosCompra.item(
                            fila,
                            2
                        ).text()
                    )

                    costo_actual = float(
                        self.ui.tblProductosCompra.item(
                            fila,
                            3
                        ).text()
                    )

                    nueva_cantidad = cantidad_actual + cantidad_extra
                    nuevo_subtotal = nueva_cantidad * costo_actual

                    self.ui.tblProductosCompra.setItem(
                        fila,
                        2,
                        QTableWidgetItem(str(nueva_cantidad))
                    )

                    self.ui.tblProductosCompra.setItem(
                        fila,
                        4,
                        QTableWidgetItem(f"{nuevo_subtotal:.2f}")
                    )

                    self.actualizar_total()

                self.ui.txtBuscarProducto.clear()
                self.ui.txtBuscarProducto.setFocus()
                return

        dialogo = AgregarCompraDialog(
            cantidad_actual=1,
            costo_actual=producto["costo"] or 0
        )

        resultado = dialogo.exec()

        if resultado == QDialog.DialogCode.Accepted:
            datos = dialogo.obtener_datos()

            self.agregar_producto_tabla(
                producto,
                datos["cantidad"],
                datos["costo"]
            )

        self.ui.txtBuscarProducto.clear()
        self.ui.txtBuscarProducto.setFocus()

    def agregar_producto_tabla(self, producto, cantidad, costo):
        
        fila = self.ui.tblProductosCompra.rowCount()
        self.ui.tblProductosCompra.insertRow(fila)

        subtotal = cantidad * costo

        self.ui.tblProductosCompra.setItem(
            fila,
            0,
            QTableWidgetItem(producto["codigo"])
        )

        self.ui.tblProductosCompra.setItem(
            fila,
            1,
            QTableWidgetItem(producto["descripcion"])
        )

        self.ui.tblProductosCompra.setItem(
            fila,
            2,
            QTableWidgetItem(str(cantidad))
        )

        self.ui.tblProductosCompra.setItem(
            fila,
            3,
            QTableWidgetItem(f"{costo:.4f}")
        )

        self.ui.tblProductosCompra.setItem(
            fila,
            4,
            QTableWidgetItem(f"{subtotal:.2f}")
        )

        btn_eliminar = QPushButton("Eliminar")

        btn_eliminar.clicked.connect(
            lambda _, boton=btn_eliminar: self.eliminar_producto(boton)
        )

        self.ui.tblProductosCompra.setCellWidget(
            fila,
            5,
            btn_eliminar
        )

        self.actualizar_total()

    def actualizar_total(self):
        total = 0

        for fila in range(self.ui.tblProductosCompra.rowCount()):
            item_subtotal = self.ui.tblProductosCompra.item(fila, 4)

            if item_subtotal is not None:
                total += float(item_subtotal.text())

        self.ui.lblTotalCompra.setText(
            f"TOTAL: ${total:.2f}"
        )

    def guardar_compra(self):
        if self.ui.tblProductosCompra.rowCount() == 0:
            QMessageBox.warning(
                self,
                "Compra vacía",
                "Agrega al menos un producto antes de guardar la compra."
            )
            return

        folio = int(self.ui.txtFolio.text())
        proveedor = self.ui.txtProveedor.text().strip()

        productos = []
        total = 0

        for fila in range(self.ui.tblProductosCompra.rowCount()):
            codigo = self.ui.tblProductosCompra.item(fila, 0).text()
            cantidad = int(self.ui.tblProductosCompra.item(fila, 2).text())
            costo = float(self.ui.tblProductosCompra.item(fila, 3).text())
            subtotal = float(self.ui.tblProductosCompra.item(fila, 4).text())

            producto = obtener_producto_por_codigo(codigo)

            productos.append({
                "producto_id": producto["id"],
                "cantidad": cantidad,
                "costo": costo,
                "subtotal": subtotal
            })

            total += subtotal

        compra_id = registrar_compra(
            folio,
            proveedor,
            total,
            productos
        )

        self.compra_registrada.emit()

        QMessageBox.information(
            self,
            "Compra registrada",
            f"La compra {folio:06d} se registró correctamente."
        )

        self.ui.tblProductosCompra.setRowCount(0)
        self.ui.txtProveedor.clear()
        self.ui.txtBuscarProducto.clear()
        self.ui.lblTotalCompra.setText("TOTAL: $0.00")

        self.cargar_folio()

        self.ui.txtBuscarProducto.setFocus()

    def eliminar_producto(self, boton):
        for fila in range(self.ui.tblProductosCompra.rowCount()):
            if self.ui.tblProductosCompra.cellWidget(fila, 5) == boton:
                self.ui.tblProductosCompra.removeRow(fila)
                break

        self.actualizar_total()
        self.ui.txtBuscarProducto.setFocus()

    def cambiar_cantidad_producto(self, fila, columna):
    # Solo permitir cambiar cantidad al hacer doble clic
    # sobre la columna Cantidad
        if columna != 2:
            return

        cantidad_actual = int(
            self.ui.tblProductosCompra.item(
                fila,
                2
            ).text()
        )

        dialogo = CambiarCantidad(
            cantidad_actual=cantidad_actual
        )

        resultado = dialogo.exec()

        if resultado == QDialog.DialogCode.Accepted:
            nueva_cantidad = dialogo.obtener_cantidad()

            costo = float(
                self.ui.tblProductosCompra.item(
                    fila,
                    3
                ).text()
            )

            nuevo_subtotal = nueva_cantidad * costo

            self.ui.tblProductosCompra.setItem(
                fila,
                2,
                QTableWidgetItem(str(nueva_cantidad))
            )

            self.ui.tblProductosCompra.setItem(
                fila,
                4,
                QTableWidgetItem(f"{nuevo_subtotal:.2f}")
            )

            self.actualizar_total()

        self.ui.txtBuscarProducto.setFocus()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = ComprasWindow()
    ventana.show()

    sys.exit(app.exec())