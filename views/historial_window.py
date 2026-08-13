from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QDialog
)
from PySide6.QtCore import Qt, Signal
from controllers.historial_controller import (
    obtener_ventas,
    obtener_detalle_venta
)
from views.historial import Ui_MainWindow
from datetime import datetime
from tickets.ticket_generator import generar_ticket
from views.devolucion_window import DevolucionWindow

class HistorialWindow(QMainWindow):
    devolucion_registrada = Signal()
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.tblVentas.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblVentas.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblDetalleVenta.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblDetalleVenta.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.ui.tblVentas.verticalHeader().setVisible(False)
        self.ui.tblDetalleVenta.verticalHeader().setVisible(False)
        self.ui.tblVentas.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )
        self.ui.tblDetalleVenta.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.ui.tblVentas.setColumnCount(6)

        self.ui.tblVentas.setColumnHidden(4, True)
        self.ui.tblVentas.setColumnHidden(5, True)

        self.configurar_tablas()

        self.ui.tblVentas.itemSelectionChanged.connect(
                    self.mostrar_detalle
                )
        self.ui.txtBuscarVenta.textChanged.connect(
            self.buscar_venta
        )

        self.ui.btnReimprimir.clicked.connect(
            self.reimprimir_ticket
        )
        self.cargar_ventas()

        self.ui.btnDevolver.clicked.connect(
            self.abrir_devolucion
        )
        

    def cargar_ventas(self):
        ventas = obtener_ventas()

        self.ui.tblVentas.setRowCount(0)
        

        for venta in ventas:
            fila = self.ui.tblVentas.rowCount()
            self.ui.tblVentas.insertRow(fila)

            item = QTableWidgetItem(str(venta["folio"]))
            item.setData(Qt.UserRole, venta["id"])

            self.ui.tblVentas.setItem(
                fila,
                0,
                item
            )

            fecha_hora = datetime.strptime(
                venta["fecha"],
                "%Y-%m-%d %H:%M:%S"
            )

            fecha = fecha_hora.strftime("%d/%m/%Y")
            hora = fecha_hora.strftime("%H:%M:%S")

            self.ui.tblVentas.setItem(
                fila,
                1,
                QTableWidgetItem(fecha)
            )

            self.ui.tblVentas.setItem(
                fila,
                2,
                QTableWidgetItem(hora)
            )

            self.ui.tblVentas.setItem(
                fila,
                3,
                QTableWidgetItem(f"${venta['total']:.2f}")
            )

            total = venta["total"]
            total_devuelto = venta["total_devuelto"]

            if total_devuelto <= 0:
                estado = "COMPLETADA"

            elif total_devuelto < total:
                estado = "DEVOLUCIÓN PARCIAL"

            else:
                estado = "DEVUELTA"

            self.ui.tblVentas.setItem(
                fila,
                4,
                QTableWidgetItem(estado)
            )

            self.ui.tblVentas.setItem(
                fila,
                5,
                QTableWidgetItem(
                    f"{total_devuelto:.2f}"
                )
            )

        if self.ui.tblVentas.rowCount() > 0:
            self.ui.tblVentas.selectRow(0)

    def mostrar_detalle(self):
        fila = self.ui.tblVentas.currentRow()

        if fila < 0:
            return

        item = self.ui.tblVentas.item(fila, 0)
        venta_id = item.data(Qt.UserRole)

        detalle = obtener_detalle_venta(venta_id)

        self.ui.lblFolio.setText(
            self.ui.tblVentas.item(fila, 0).text()
        )

        self.ui.lblFecha.setText(
            self.ui.tblVentas.item(fila, 1).text()
        )

        self.ui.lblHora.setText(
            self.ui.tblVentas.item(fila, 2).text()
        )

        estado = self.ui.tblVentas.item(
            fila,
            4
        ).text()

        self.ui.lblEstado.setText(
            estado
        )

        self.ui.tblDetalleVenta.setRowCount(0)

        for producto in detalle:
            fila_detalle = self.ui.tblDetalleVenta.rowCount()
            self.ui.tblDetalleVenta.insertRow(fila_detalle)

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

            self.ui.tblDetalleVenta.setItem(
                fila_detalle,
                0,
                QTableWidgetItem(producto["codigo"])
            )

            self.ui.tblDetalleVenta.setItem(
                fila_detalle,
                1,
                QTableWidgetItem(descripcion_completa)
            )

            item_cantidad = QTableWidgetItem(
                str(producto["cantidad"])
            )

            item_cantidad.setTextAlignment(
                Qt.AlignCenter
            )

            self.ui.tblDetalleVenta.setItem(
                fila_detalle,
                2,
                item_cantidad
            )

            item_precio = QTableWidgetItem(
                f"${producto['precio']:.2f}"
            )

            item_precio.setTextAlignment(
                Qt.AlignRight | Qt.AlignVCenter
            )

            self.ui.tblDetalleVenta.setItem(
                fila_detalle,
                3,
                item_precio
            )

            item_subtotal = QTableWidgetItem(
                f"${producto['subtotal']:.2f}"
            )

            item_subtotal.setTextAlignment(
                Qt.AlignRight | Qt.AlignVCenter
            )

            self.ui.tblDetalleVenta.setItem(
                fila_detalle,
                4,
                item_subtotal
            )

        total = self.ui.tblVentas.item(fila, 3).text()

        self.ui.lblTotalVenta.setText(
            f"TOTAL: {total}"
        )

        total_original = float(
            total.replace("$", "")
        )

        total_devuelto = float(
            self.ui.tblVentas.item(
                fila,
                5
            ).text()
        )

        total_neto = (
            total_original - total_devuelto
        )

        self.ui.lblTotalDevuelto.setText(
            f"DEVUELTO: ${total_devuelto:.2f}"
        )

        self.ui.lblTotalNeto.setText(
            f"NETO: ${total_neto:.2f}"
        )

    def reimprimir_ticket(self):
        fila = self.ui.tblVentas.currentRow()

        if fila < 0:
            return

        item = self.ui.tblVentas.item(fila, 0)
        venta_id = item.data(Qt.UserRole)

        generar_ticket(
            venta_id,
            imprimir=True,
            abrir=True
        )

    def buscar_venta(self):
        texto = self.ui.txtBuscarVenta.text().strip()

        for fila in range(self.ui.tblVentas.rowCount()):
            item_folio = self.ui.tblVentas.item(fila, 0)

            coincide = (
                item_folio is not None
                and texto in item_folio.text()
            )

            self.ui.tblVentas.setRowHidden(
                fila,
                not coincide
            )

        # Seleccionar la primera venta visible
        for fila in range(self.ui.tblVentas.rowCount()):
            if not self.ui.tblVentas.isRowHidden(fila):
                self.ui.tblVentas.selectRow(fila)
                return

        # Si no hubo resultados, limpiar el panel derecho
        self.limpiar_detalle()

    def limpiar_detalle(self):
        self.ui.tblVentas.clearSelection()
        self.ui.tblDetalleVenta.setRowCount(0)

        self.ui.lblFolio.setText("-")
        self.ui.lblFecha.setText("-")
        self.ui.lblHora.setText("-")
        self.ui.lblEstado.setText("-")
        self.ui.lblTotalVenta.setText("TOTAL: $0.00")

    def configurar_tablas(self):
    # Tabla de ventas
        header_ventas = self.ui.tblVentas.horizontalHeader()

        header_ventas.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Fixed
        )
        header_ventas.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Fixed
        )
        header_ventas.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.Fixed
        )
        header_ventas.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.Stretch
        )

        self.ui.tblVentas.setColumnWidth(0, 70)
        self.ui.tblVentas.setColumnWidth(1, 110)
        self.ui.tblVentas.setColumnWidth(2, 90)

        # Tabla del detalle
        header_detalle = self.ui.tblDetalleVenta.horizontalHeader()

        header_detalle.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Fixed
        )

        header_detalle.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )

        header_detalle.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.Fixed
        )

        header_detalle.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.Fixed
        )

        header_detalle.setSectionResizeMode(
            4,
            QHeaderView.ResizeMode.Fixed
        )

        self.ui.tblDetalleVenta.setColumnWidth(0, 105)
        self.ui.tblDetalleVenta.setColumnWidth(2, 80)
        self.ui.tblDetalleVenta.setColumnWidth(3, 90)
        self.ui.tblDetalleVenta.setColumnWidth(4, 100)

        header_detalle.setSectionsMovable(False)

        # Evitar mover columnas
        header_ventas.setSectionsMovable(False)
        header_detalle.setSectionsMovable(False)

    def abrir_devolucion(self):
        fila = self.ui.tblVentas.currentRow()

        if fila < 0:
            return

        item_folio = self.ui.tblVentas.item(
            fila,
            0
        )

        venta_id = item_folio.data(
            Qt.UserRole
        )

        folio = int(
            item_folio.text()
        )

        fecha = self.ui.tblVentas.item(
            fila,
            1
        ).text()

        dialogo = DevolucionWindow(
            venta_id,
            folio,
            fecha
        )

        resultado = dialogo.exec()

        if resultado == QDialog.DialogCode.Accepted:
            self.cargar_ventas()
            self.devolucion_registrada.emit()