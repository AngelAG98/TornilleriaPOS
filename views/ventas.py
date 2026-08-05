from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QAbstractItemView,
    QHeaderView,
    QMessageBox
)
from PySide6.QtGui import QShortcut, QKeySequence
from PySide6.QtCore import Qt, Signal, QTimer
from views.ventas_window import Ui_MainWindow
from controllers.producto_controller import obtener_producto_por_codigo
from controllers.venta_controller import (
    obtener_siguiente_folio,
    registrar_venta
)


from views.cambiar_cantidad import CambiarCantidad


class VentasWindow(QMainWindow):
    venta_registrada = Signal()

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.configurar_tabla()
        self.nueva_venta()
        self.conectar_eventos()
        self.configurar_atajos()

    def configurar_tabla(self):
        self.ui.tblVenta.setColumnCount(5)

        self.ui.tblVenta.setHorizontalHeaderLabels([
            "Código",
            "Descripción",
            "Cantidad",
            "Precio",
            "Importe"
        ])

        header = self.ui.tblVenta.horizontalHeader()

        # Columnas con ancho fijo
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)

        # La descripción ocupa el espacio restante
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        self.ui.tblVenta.setColumnWidth(0, 110)
        self.ui.tblVenta.setColumnWidth(2, 90)
        self.ui.tblVenta.setColumnWidth(3, 90)
        self.ui.tblVenta.setColumnWidth(4, 100)

        
        self.ui.tblVenta.setRowCount(0)

        self.ui.tblVenta.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblVenta.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

    def conectar_eventos(self):
        self.ui.txtCodigoVenta.returnPressed.connect(
            self.buscar_producto
        )

        self.ui.btnEliminar.clicked.connect(
            self.eliminar_producto
        )

        self.ui.btnCantidad.clicked.connect(
            self.cambiar_cantidad
        )

        self.ui.btnCancelar.clicked.connect(
            self.cancelar_venta
        )

        self.ui.btnCobrar.clicked.connect(
            self.cobrar
        )

        self.ui.tblVenta.cellDoubleClicked.connect(
            self.cambiar_cantidad_desde_fila
        )

    def nueva_venta(self):
        folio = obtener_siguiente_folio()

        self.ui.txtCodigoVenta.setFocus()

        self.ui.lblFolioVenta.setText(
            f"Folio: {folio:06d}"
        )

        self.ui.lblTotalVenta.setText("$0.00")
        self.ui.tblVenta.setRowCount(0)

    def buscar_producto(self):
        codigo = self.ui.txtCodigoVenta.text().strip().upper()

        if not codigo:
            return

        producto = obtener_producto_por_codigo(codigo)

        if producto is None:
            print("Producto no encontrado")
        else:
            self.agregar_producto(producto)

        self.ui.txtCodigoVenta.clear()
        self.ui.txtCodigoVenta.setFocus()

    def agregar_producto(self, producto):
        codigo = str(producto["codigo"])
        precio = producto["precio_pieza"] or 0

        # Buscar si el producto ya está en la tabla
        for fila in range(self.ui.tblVenta.rowCount()):
            item_codigo = self.ui.tblVenta.item(fila, 0)

            if item_codigo and item_codigo.text() == codigo:
                cantidad_actual = int(
                    self.ui.tblVenta.item(fila, 2).text()
                )

                nueva_cantidad = cantidad_actual + 1
                nuevo_importe = nueva_cantidad * precio

                self.ui.tblVenta.item(fila, 2).setText(
                    str(nueva_cantidad)
                )

                self.ui.tblVenta.item(fila, 4).setText(
                    f"${nuevo_importe:.2f}"
                )

                self.actualizar_total()
                return

        # Si no estaba en la tabla, crear una fila nueva
        fila = self.ui.tblVenta.rowCount()
        self.ui.tblVenta.insertRow(fila)

        descripcion_completa = " ".join(
            str(parte).strip()
            for parte in [
                producto["descripcion"],
                producto["cabeza"],
                producto["rosca"],
                producto["diametro"],
                f'x {producto["largo"]}' if producto["largo"] else "",
                producto["material"]
            ]
            if parte and str(parte).strip()
        )

        cantidad = 1
        importe = cantidad * precio

        item_codigo = QTableWidgetItem(codigo)

        item_codigo.setData(
            Qt.ItemDataRole.UserRole,
            producto["id"]
        )

        self.ui.tblVenta.setItem(
            fila,
            0,
            item_codigo
        )

        self.ui.tblVenta.setItem(
            fila,
            1,
            QTableWidgetItem(descripcion_completa)
        )

        item_cantidad = QTableWidgetItem(str(cantidad))
        item_cantidad.setTextAlignment(Qt.AlignCenter)
        self.ui.tblVenta.setItem(fila, 2, item_cantidad)

        item_precio = QTableWidgetItem(f"${precio:.2f}")
        item_precio.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.ui.tblVenta.setItem(fila, 3, item_precio)

        item_importe = QTableWidgetItem(f"${importe:.2f}")
        item_importe.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.ui.tblVenta.setItem(fila, 4, item_importe)

        self.actualizar_total()

    def actualizar_total(self):
        total = 0.0

        for fila in range(self.ui.tblVenta.rowCount()):
            texto_importe = self.ui.tblVenta.item(fila, 4).text()

            importe = float(
                texto_importe.replace("$", "").replace(",", "")
            )

            total += importe

        self.ui.lblTotalVenta.setText(
            f"${total:,.2f}"
        )

    def eliminar_producto(self):
        filas = self.ui.tblVenta.selectionModel().selectedRows()

        if not filas:
            QMessageBox.information(
                self,
                "Eliminar producto",
                "Selecciona un producto para eliminar."
            )

            self.ui.txtCodigoVenta.setFocus()
            return

        fila = filas[0].row()

        self.ui.tblVenta.removeRow(fila)

        self.actualizar_total()

        self.ui.txtCodigoVenta.setFocus()

    def cambiar_cantidad(self):
        filas = self.ui.tblVenta.selectionModel().selectedRows()

        if not filas:
            QMessageBox.information(
                self,
                "Cambiar cantidad",
                "Selecciona un producto."
            )
            return

        fila = filas[0].row()

        cantidad_actual = int(
            self.ui.tblVenta.item(fila, 2).text()
        )

        ventana = CambiarCantidad(cantidad_actual)

        if ventana.exec():
            nueva_cantidad = ventana.obtener_cantidad()

            texto_precio = self.ui.tblVenta.item(fila, 3).text()
            precio = float(
                texto_precio.replace("$", "").replace(",", "")
            )

            nuevo_importe = nueva_cantidad * precio

            self.ui.tblVenta.item(fila, 2).setText(
                str(nueva_cantidad)
            )

            self.ui.tblVenta.item(fila, 4).setText(
                f"${nuevo_importe:.2f}"
            )

            self.actualizar_total()

        self.ui.txtCodigoVenta.setFocus()
    
    def cancelar_venta(self):
        if self.ui.tblVenta.rowCount() == 0:
            self.ui.txtCodigoVenta.setFocus()
            return

        respuesta = QMessageBox.question(
            self,
            "Cancelar venta",
            "¿Desea cancelar la venta actual?\n\n"
            "Todos los productos del ticket serán eliminados.",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            self.nueva_venta()

    def cobrar(self):
        if self.ui.tblVenta.rowCount() == 0:
            QMessageBox.information(
                self,
                "Cobrar venta",
                "No hay productos en el ticket."
            )
            self.ui.txtCodigoVenta.setFocus()
            return

        productos = self.obtener_productos_ticket()

        texto_total = self.ui.lblTotalVenta.text()
        total = float(
            texto_total.replace("$", "").replace(",", "")
        )

        folio = obtener_siguiente_folio()

        try:
            venta_id = registrar_venta(
                folio,
                total,
                productos
            )

            QMessageBox.information(
                self,
                "Venta registrada",
                f"La venta con folio {folio:06d} se registró correctamente."
            )

            self.venta_registrada.emit()
            self.nueva_venta()

            QTimer.singleShot(
                0,
                self.ui.txtCodigoVenta.setFocus
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error al registrar la venta",
                str(error)
            )

            self.ui.txtCodigoVenta.setFocus()

    def configurar_atajos(self):
        self.atajo_eliminar = QShortcut(
            QKeySequence("Delete"),
            self
        )
        self.atajo_eliminar.activated.connect(
            self.eliminar_producto
        )

        self.atajo_cantidad = QShortcut(
            QKeySequence("F2"),
            self
        )
        self.atajo_cantidad.activated.connect(
            self.cambiar_cantidad
        )
        self.atajo_cancelar = QShortcut(
            QKeySequence("Esc"),
            self
        )

        self.atajo_cancelar.activated.connect(
            self.cancelar_venta
        )

    def obtener_productos_ticket(self):
        productos = []

        for fila in range(self.ui.tblVenta.rowCount()):
            item_codigo = self.ui.tblVenta.item(fila, 0)

            producto_id = item_codigo.data(
                Qt.ItemDataRole.UserRole
            )

            cantidad = int(
                self.ui.tblVenta.item(fila, 2).text()
            )

            texto_precio = self.ui.tblVenta.item(fila, 3).text()
            precio = float(
                texto_precio.replace("$", "").replace(",", "")
            )

            texto_subtotal = self.ui.tblVenta.item(fila, 4).text()
            subtotal = float(
                texto_subtotal.replace("$", "").replace(",", "")
            )

            productos.append({
                "producto_id": producto_id,
                "cantidad": cantidad,
                "precio": precio,
                "subtotal": subtotal
            })

        return productos

    def closeEvent(self, event):
        if self.ui.tblVenta.rowCount() == 0:
            event.accept()
            return

        respuesta = QMessageBox.question(
            self,
            "Cerrar punto de venta",
            "La venta actual contiene productos.\n\n"
            "¿Desea cerrar la ventana y perder el ticket?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def cambiar_cantidad_desde_fila(self, fila, columna):
        self.ui.tblVenta.selectRow(fila)
        self.cambiar_cantidad()