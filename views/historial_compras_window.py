import sys
from datetime import datetime

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from views.historial_compras import Ui_MainWindow
from controllers.compra_controller import (
    obtener_compras,
    obtener_compras_por_fechas
)
from views.detalle_compra_window import DetalleCompraWindow


class HistorialComprasWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.configurar_tabla()
        self.configurar_fechas()
        self.ui.btnBuscar.clicked.connect(
            self.buscar_por_fechas
        )
        self.cargar_compras()
        self.ui.tblCompras.cellDoubleClicked.connect(
            self.abrir_detalle_compra
        )

    def configurar_tabla(self):
        self.ui.tblCompras.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblCompras.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblCompras.verticalHeader().setVisible(False)

        header = self.ui.tblCompras.horizontalHeader()

        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)

        self.ui.tblCompras.setColumnWidth(0, 80)
        self.ui.tblCompras.setColumnWidth(1, 120)
        self.ui.tblCompras.setColumnWidth(3, 100)
        self.ui.tblCompras.setColumnWidth(4, 120)

    def configurar_fechas(self):
        hoy = QDate.currentDate()

        self.ui.dateDesde.setDate(hoy)
        self.ui.dateHasta.setDate(hoy)

    def cargar_compras(self):
        compras = obtener_compras()

        self.ui.tblCompras.setRowCount(0)

        for compra in compras:
            fila = self.ui.tblCompras.rowCount()
            self.ui.tblCompras.insertRow(fila)

            fecha_hora = datetime.strptime(
                compra["fecha"],
                "%Y-%m-%d %H:%M:%S"
            )

            fecha = fecha_hora.strftime("%d/%m/%Y")

            item_folio = QTableWidgetItem(
                f'{compra["folio"]:06d}'
            )

            item_folio.setData(
                Qt.UserRole,
                compra["id"]
            )

            self.ui.tblCompras.setItem(
                fila,
                0,
                item_folio
            ) 

            self.ui.tblCompras.setItem(
                fila,
                1,
                QTableWidgetItem(fecha)
            )

            self.ui.tblCompras.setItem(
                fila,
                2,
                QTableWidgetItem(
                    compra["proveedor"] or ""
                )
            )

            self.ui.tblCompras.setItem(
                fila,
                3,
                QTableWidgetItem(
                    f'${compra["total"]:.2f}'
                )
            )

            self.ui.tblCompras.setItem(
                fila,
                4,
                QTableWidgetItem(
                    compra["estado"]
                )
            )

    def buscar_por_fechas(self):
        fecha_desde = self.ui.dateDesde.date().toString("yyyy-MM-dd")
        fecha_hasta = self.ui.dateHasta.date().toString("yyyy-MM-dd")

        compras = obtener_compras_por_fechas(
            fecha_desde,
            fecha_hasta
        )

        self.ui.tblCompras.setRowCount(0)

        for compra in compras:
            fila = self.ui.tblCompras.rowCount()
            self.ui.tblCompras.insertRow(fila)

            fecha_hora = datetime.strptime(
                compra["fecha"],
                "%Y-%m-%d %H:%M:%S"
            )

            fecha = fecha_hora.strftime("%d/%m/%Y")

            item_folio = QTableWidgetItem(
                f'{compra["folio"]:06d}'
            )

            item_folio.setData(
                Qt.UserRole,
                compra["id"]
            )

            self.ui.tblCompras.setItem(
                fila,
                0,
                item_folio
            )

            self.ui.tblCompras.setItem(
                fila,
                1,
                QTableWidgetItem(fecha)
            )

            self.ui.tblCompras.setItem(
                fila,
                2,
                QTableWidgetItem(
                    compra["proveedor"] or ""
                )
            )

            self.ui.tblCompras.setItem(
                fila,
                3,
                QTableWidgetItem(
                    f'${compra["total"]:.2f}'
                )
            )

            self.ui.tblCompras.setItem(
                fila,
                4,
                QTableWidgetItem(
                    compra["estado"]
                )
            )


    def abrir_detalle_compra(self, fila, columna):
                folio = int(
                    self.ui.tblCompras.item(
                        fila,
                        0
                    ).text()
                )
    
                fecha = self.ui.tblCompras.item(
                    fila,
                    1
                ).text()
    
                proveedor = self.ui.tblCompras.item(
                    fila,
                    2
                ).text()
    
                total_texto = self.ui.tblCompras.item(
                    fila,
                    3
                ).text()
    
                total = float(
                    total_texto.replace("$", "")
                )
    
                item_folio = self.ui.tblCompras.item(
                    fila,
                    0
                )

                compra_id = item_folio.data(
                    Qt.UserRole
                )

                if compra_id is None:
                    return
    
                dialogo = DetalleCompraWindow(
                    compra_id,
                    folio,
                    fecha,
                    proveedor,
                    total
                )
    
                dialogo.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = HistorialComprasWindow()
    ventana.show()

    sys.exit(app.exec())