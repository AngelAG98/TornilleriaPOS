from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QAbstractItemView,
    QHeaderView
)
from PySide6.QtCore import Qt
from views.ventas_window import Ui_MainWindow
from controllers.producto_controller import obtener_producto_por_codigo

class VentasWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.configurar_tabla()
        self.nueva_venta()
        self.conectar_eventos()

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

    def nueva_venta(self):
        self.ui.txtCodigoVenta.setFocus()
        self.ui.lblFolioVenta.setText("Folio: 000001")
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

        self.ui.tblVenta.setItem(
            fila,
            0,
            QTableWidgetItem(codigo)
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
        pass

    def cancelar_venta(self):
        pass

    def cobrar(self):
        pass