from PySide6.QtWidgets import (
    QDialog,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QSpinBox,
    QMessageBox
)

from views.devolucion import Ui_Dialog
from controllers.devolucion_controller import (
    obtener_productos_devolucion,
    registrar_devolucion
)


class DevolucionWindow(QDialog):
    def __init__(self, venta_id, folio, fecha):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.venta_id = venta_id

        self.ui.lblVenta.setText(
            f"Venta: {folio:06d}"
        )

        self.ui.lblFecha.setText(
            f"Fecha: {fecha}"
        )

        self.configurar_tabla()
        self.cargar_productos()

        self.ui.btnCancelar.clicked.connect(
            self.reject
        )

        self.ui.btnConfirmar.clicked.connect(
            self.confirmar_devolucion
        )

    def configurar_tabla(self):
        self.ui.tblDevolucion.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblDevolucion.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblDevolucion.verticalHeader().setVisible(False)

        header = self.ui.tblDevolucion.horizontalHeader()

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

        self.ui.tblDevolucion.setColumnWidth(0, 110)
        self.ui.tblDevolucion.setColumnWidth(2, 80)
        self.ui.tblDevolucion.setColumnWidth(3, 90)
        self.ui.tblDevolucion.setColumnWidth(4, 90)
        self.ui.tblDevolucion.setColumnWidth(5, 100)

    def cargar_productos(self):
        productos = obtener_productos_devolucion(
            self.venta_id
        )

        self.ui.tblDevolucion.setRowCount(0)

        for producto in productos:
            fila = self.ui.tblDevolucion.rowCount()
            self.ui.tblDevolucion.insertRow(fila)

            disponible = (
                producto["cantidad"]
                - producto["cantidad_devuelta"]
            )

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

            self.ui.tblDevolucion.setItem(
                fila,
                0,
                QTableWidgetItem(
                    producto["codigo"]
                )
            )

            self.ui.tblDevolucion.setItem(
                fila,
                1,
                QTableWidgetItem(
                    descripcion_completa
                )
            )

            self.ui.tblDevolucion.setItem(
                fila,
                2,
                QTableWidgetItem(
                    str(producto["cantidad"])
                )
            )

            self.ui.tblDevolucion.setItem(
                fila,
                3,
                QTableWidgetItem(
                    str(producto["cantidad_devuelta"])
                )
            )

            self.ui.tblDevolucion.setItem(
                fila,
                4,
                QTableWidgetItem(
                    str(disponible)
                )
            )

            spn_devolver = QSpinBox()

            spn_devolver.setProperty(
                "detalle_venta_id",
                producto["detalle_venta_id"]
            )

            spn_devolver.setProperty(
                "producto_id",
                producto["producto_id"]
            )

            spn_devolver.setProperty(
                "precio",
                producto["precio"]
            )

            spn_devolver.setMinimum(0)
            spn_devolver.setMaximum(disponible)
            spn_devolver.valueChanged.connect(
                self.actualizar_total
            )

            self.ui.tblDevolucion.setCellWidget(
                fila,
                5,
                spn_devolver
            )

    def actualizar_total(self):
        total = 0.0

        for fila in range(
            self.ui.tblDevolucion.rowCount()
        ):
            spn_devolver = self.ui.tblDevolucion.cellWidget(
                fila,
                5
            )

            cantidad = spn_devolver.value()
            precio = spn_devolver.property("precio")

            total += cantidad * precio

        self.ui.lblTotalDevolucion.setText(
            f"Total a devolver: ${total:.2f}"
        )

    def confirmar_devolucion(self):
        productos = []

        for fila in range(
            self.ui.tblDevolucion.rowCount()
        ):
            spn_devolver = self.ui.tblDevolucion.cellWidget(
                fila,
                5
            )

            cantidad = spn_devolver.value()

            if cantidad <= 0:
                continue

            precio = spn_devolver.property("precio")

            productos.append({
                "detalle_venta_id": spn_devolver.property(
                    "detalle_venta_id"
                ),
                "producto_id": spn_devolver.property(
                    "producto_id"
                ),
                "cantidad": cantidad,
                "precio": precio,
                "subtotal": cantidad * precio
            })

        if not productos:
            QMessageBox.warning(
                self,
                "Sin productos",
                "Selecciona al menos un producto para devolver."
            )
            return

        devolucion_id = registrar_devolucion(
            self.venta_id,
            productos
        )

        QMessageBox.information(
            self,
            "Devolución registrada",
            f"La devolución se registró correctamente.\n"
            f"ID de devolución: {devolucion_id}"
        )

        self.accept()
