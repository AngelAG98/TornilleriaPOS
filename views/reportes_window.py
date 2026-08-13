import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)
from PySide6.QtCore import QDate

from datetime import datetime
from controllers.reporte_controller import (
    obtener_resumen_del_dia,
    obtener_ventas_del_dia,
    obtener_resumen_por_fechas,
    obtener_ventas_por_fechas
)
from views.reportes import Ui_MainWindow


class ReportesWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.tblVentasDia.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblVentasDia.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblVentasDia.verticalHeader().setVisible(False)

        self.ui.tblVentasDia.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        hoy = QDate.currentDate()

        self.ui.dateDesde.setDate(hoy)
        self.ui.dateHasta.setDate(hoy)

        self.cargar_resumen()
        self.cargar_ventas()

        self.ui.btnConsultar.clicked.connect(
            self.consultar_por_fechas
        )

    def cargar_ventas(self):
        ventas = obtener_ventas_del_dia()

        self.ui.tblVentasDia.setRowCount(0)

        for venta in ventas:
            fila = self.ui.tblVentasDia.rowCount()
            self.ui.tblVentasDia.insertRow(fila)

            fecha_hora = datetime.strptime(
                venta["fecha"],
                "%Y-%m-%d %H:%M:%S"
            )

            fecha = fecha_hora.strftime("%d/%m/%Y")
            hora = fecha_hora.strftime("%H:%M:%S")

            self.ui.tblVentasDia.setItem(
                fila,
                0,
                QTableWidgetItem(
                    f'{venta["folio"]:06d}'
                )
            )

            self.ui.tblVentasDia.setItem(
                fila,
                1,
                QTableWidgetItem(fecha)
            )

            self.ui.tblVentasDia.setItem(
                fila,
                2,
                QTableWidgetItem(hora)
            )

            self.ui.tblVentasDia.setItem(
                fila,
                3,
                QTableWidgetItem(
                    f'${venta["total"]:.2f}'
                )
            )

    def cargar_resumen(self):
        resumen = obtener_resumen_del_dia()

        total_bruto = resumen["total_bruto"]
        total_devuelto = resumen["total_devuelto"]

        total_neto = (
            total_bruto - total_devuelto
        )

        self.ui.lblVentasHoy.setText(
            str(resumen["cantidad_ventas"])
        )

        self.ui.lblTotalBruto.setText(
            f"${total_bruto:.2f}"
        )

        self.ui.lblTotalDevuelto.setText(
            f"${total_devuelto:.2f}"
        )

        self.ui.lblTotalHoy.setText(
            f"${total_neto:.2f}"
        )

    def consultar_por_fechas(self):
        fecha_desde = self.ui.dateDesde.date().toString("yyyy-MM-dd")
        fecha_hasta = self.ui.dateHasta.date().toString("yyyy-MM-dd")

        if fecha_desde == fecha_hasta:
            self.ui.lblVentasHoyTitulo.setText("Ventas del día")
            self.ui.lblTotalHoyTitulo.setText("Venta neta del día")
        else:
            self.ui.lblVentasHoyTitulo.setText("Ventas en el periodo")
            self.ui.lblTotalHoyTitulo.setText("Venta neta en el periodo")

        resumen = obtener_resumen_por_fechas(
            fecha_desde,
            fecha_hasta
        )

        ventas = obtener_ventas_por_fechas(
            fecha_desde,
            fecha_hasta
        )

        self.ui.lblVentasHoy.setText(
            str(resumen["cantidad_ventas"])
        )

        total_bruto = resumen["total_bruto"]
        total_devuelto = resumen["total_devuelto"]

        total_neto = (
            total_bruto - total_devuelto
        )

        self.ui.lblTotalBruto.setText(
            f"${total_bruto:.2f}"
        )

        self.ui.lblTotalDevuelto.setText(
            f"${total_devuelto:.2f}"
        )

        self.ui.lblTotalHoy.setText(
            f"${total_neto:.2f}"
        )

        self.ui.tblVentasDia.setRowCount(0)

        for venta in ventas:
            fila = self.ui.tblVentasDia.rowCount()
            self.ui.tblVentasDia.insertRow(fila)

            fecha_hora = datetime.strptime(
                venta["fecha"],
                "%Y-%m-%d %H:%M:%S"
            )

            fecha = fecha_hora.strftime("%d/%m/%Y")
            hora = fecha_hora.strftime("%H:%M:%S")

            self.ui.tblVentasDia.setItem(
                fila,
                0,
                QTableWidgetItem(
                    f'{venta["folio"]:06d}'
                )
            )

            self.ui.tblVentasDia.setItem(
                fila,
                1,
                QTableWidgetItem(fecha)
            )

            self.ui.tblVentasDia.setItem(
                fila,
                2,
                QTableWidgetItem(hora)
            )

            self.ui.tblVentasDia.setItem(
                fila,
                3,
                QTableWidgetItem(
                    f'${venta["total"]:.2f}'
                )
            )

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = ReportesWindow()
    ventana.show()

    sys.exit(app.exec())