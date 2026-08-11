from PySide6.QtWidgets import (
    QDialog,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from views.detalle_compra import Ui_Dialog
from controllers.compra_controller import obtener_detalle_compra


class DetalleCompraWindow(QDialog):
    def __init__(
        self,
        compra_id,
        folio,
        fecha,
        proveedor,
        total
    ):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.compra_id = compra_id

        self.ui.lblFolio.setText(
            f"{folio:06d}"
        )

        self.ui.lblFecha.setText(fecha)

        self.ui.lblProveedor.setText(
            proveedor or "-"
        )

        self.ui.lblTotalCompra.setText(
            f"TOTAL: ${total:.2f}"
        )

        self.configurar_tabla()
        self.cargar_detalle()

        self.ui.btnCerrar.clicked.connect(
            self.close
        )

    def configurar_tabla(self):
        self.ui.tblDetalleCompra.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblDetalleCompra.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblDetalleCompra.verticalHeader().setVisible(False)

        header = self.ui.tblDetalleCompra.horizontalHeader()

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

        self.ui.tblDetalleCompra.setColumnWidth(0, 110)
        self.ui.tblDetalleCompra.setColumnWidth(2, 90)
        self.ui.tblDetalleCompra.setColumnWidth(3, 100)
        self.ui.tblDetalleCompra.setColumnWidth(4, 110)

    def cargar_detalle(self):
        productos = obtener_detalle_compra(
            self.compra_id
        )

        self.ui.tblDetalleCompra.setRowCount(0)

        for producto in productos:
            fila = self.ui.tblDetalleCompra.rowCount()
            self.ui.tblDetalleCompra.insertRow(fila)

            self.ui.tblDetalleCompra.setItem(
                fila,
                0,
                QTableWidgetItem(
                    producto["codigo"]
                )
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

            self.ui.tblDetalleCompra.setItem(
                fila,
                1,
                QTableWidgetItem(
                    descripcion_completa
                )
            )

            self.ui.tblDetalleCompra.setItem(
                fila,
                2,
                QTableWidgetItem(
                    str(producto["cantidad"])
                )
            )

            self.ui.tblDetalleCompra.setItem(
                fila,
                3,
                QTableWidgetItem(
                    f'${producto["costo"]:.4f}'
                )
            )

            self.ui.tblDetalleCompra.setItem(
                fila,
                4,
                QTableWidgetItem(
                    f'${producto["subtotal"]:.2f}'
                )
            )