from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox,
    QMenu
)

from PySide6.QtGui import QColor, QShortcut, QKeySequence
from PySide6.QtCore import Qt

from views.nuevo_producto_window import NuevoProducto
from views.ventas import VentasWindow
from views.main_window import Ui_MainWindow
from views.historial_window import HistorialWindow
from views.reportes_window import ReportesWindow
from views.compras_window import ComprasWindow
from views.historial_compras_window import HistorialComprasWindow
from views.etiquetas_window import EtiquetasWindow

from controllers.producto_controller import (
    obtener_productos,
    obtener_producto_por_codigo,
    eliminar_producto
)


class MainWindow(QMainWindow):
    
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.actionNuevoProducto.triggered.connect(self.abrir_nuevo_producto)
        self.ui.actionEliminarProducto.triggered.connect(self.eliminar_producto)
        self.ui.actionNuevaVenta.triggered.connect(self.abrir_ventas)
        self.ui.actionIngresar_Compra.triggered.connect(self.abrir_compras)

        self.ui.actionHistorial_de_ventas.triggered.connect(self.abrir_historial)

        self.ui.actionVer_Reportes.triggered.connect(self.abrir_reportes)

        self.ui.txtBuscar.textChanged.connect(self.buscar_producto)

        self.ui.tblProductos.cellDoubleClicked.connect(self.editar_producto)
        self.ui.actionHistorial_Compras.triggered.connect(
            self.abrir_historial_compras
        )

        self.ui.actionImprimir_Etiquetas.triggered.connect(
            self.abrir_etiquetas
        )
        
        self.configurar_tabla()
        self.cargar_productos()
        self.configurar_atajos()

    def abrir_nuevo_producto(self):
        ventana = NuevoProducto()

        if ventana.exec():
            self.cargar_productos()

    def abrir_ventas(self):
        if (
            hasattr(self, "ventana_ventas")
            and self.ventana_ventas.isVisible()
        ):
            self.ventana_ventas.raise_()
            self.ventana_ventas.activateWindow()
            return

        self.ventana_ventas = VentasWindow()

        self.ventana_ventas.venta_registrada.connect(
            self.cargar_productos
        )

        self.ventana_ventas.show()

    def buscar_producto(self):
        texto = self.ui.txtBuscar.text().strip().lower()

        for fila in range(self.ui.tblProductos.rowCount()):
            coincide = False

            for columna in range(self.ui.tblProductos.columnCount()):
                item = self.ui.tblProductos.item(fila, columna)

                if item and texto in item.text().lower():
                    coincide = True
                    break

            self.ui.tblProductos.setRowHidden(fila, not coincide)

    def editar_producto(self, fila, columna):
        codigo = self.ui.tblProductos.item(fila, 0).text()

        producto = obtener_producto_por_codigo(codigo)

        ventana = NuevoProducto(producto)

        if ventana.exec():
            self.cargar_productos()

    def eliminar_producto(self):
        fila = self.ui.tblProductos.currentRow()

        if fila == -1:
            QMessageBox.warning(
                self,
                "Eliminar producto",
                "Seleccione un producto para eliminar."
            )
            return

        codigo = self.ui.tblProductos.item(fila, 0).text()
        producto = obtener_producto_por_codigo(codigo)

        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            f"¿Está seguro de eliminar el siguiente producto?\n\n"
            f"Código: {producto['codigo']}\n"
            f"Descripción: {producto['descripcion']}\n\n"
            "Esta acción no se puede deshacer.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if respuesta == QMessageBox.Yes:
            eliminar_producto(producto["id"])
            self.cargar_productos()

            QMessageBox.information(
                self,
                "Producto eliminado",
                "El producto fue eliminado correctamente."
            )
    
    def configurar_tabla(self):
        self.ui.tblProductos.setColumnCount(5)

        self.ui.tblProductos.setHorizontalHeaderLabels([
            "Código",
            "Descripción",
            "Existencia",
            "Precio",
            "Ubicación"
        ])

        self.ui.tblProductos.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.tblProductos.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        header = self.ui.tblProductos.horizontalHeader()

         # Columnas con ancho fijo
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)

        # La descripción usa todo el espacio disponible
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        self.ui.tblProductos.setColumnWidth(0, 120)
        self.ui.tblProductos.setColumnWidth(2, 100)
        self.ui.tblProductos.setColumnWidth(3, 100)
        self.ui.tblProductos.setColumnWidth(4, 120)

        self.ui.tblProductos.setSortingEnabled(True)

        self.ui.tblProductos.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.ui.tblProductos.customContextMenuRequested.connect(
            self.mostrar_menu_contextual
        )


    def mostrar_menu_contextual(self, posicion):

        fila = self.ui.tblProductos.indexAt(posicion).row()

        if fila < 0:
            return

        self.ui.tblProductos.selectRow(fila)

        menu = QMenu(self)

        accion_editar = menu.addAction("✏ Editar")
        accion_eliminar = menu.addAction("🗑 Eliminar")

        accion = menu.exec(
            self.ui.tblProductos.viewport().mapToGlobal(posicion)
        )

        if accion == accion_editar:
            self.editar_producto(fila, 0)

        elif accion == accion_eliminar:
            self.eliminar_producto()


    def cargar_productos(self):
        tabla = self.ui.tblProductos

        # Guardar el orden actual
        header = tabla.horizontalHeader()
        columna_orden = header.sortIndicatorSection()
        sentido_orden = header.sortIndicatorOrder()

        # Evitar que las filas se muevan mientras se insertan
        tabla.setSortingEnabled(False)

        productos = obtener_productos()
        tabla.setRowCount(0)

        for producto in productos:
            fila = tabla.rowCount()
            tabla.insertRow(fila)

            partes_descripcion = [
                producto["descripcion"],
                producto["cabeza"],
                producto["rosca"],
                producto["diametro"],
            ]

            if producto["largo"]:
                partes_descripcion.append(f'x {producto["largo"]}')

            partes_descripcion.append(producto["material"])

            descripcion_completa = " ".join(
                str(parte).strip()
                for parte in partes_descripcion
                if parte and str(parte).strip()
            )

            datos_fila = [
                str(producto["codigo"] or ""),
                descripcion_completa,
                str(producto["existencia"]),
                f'${producto["precio_pieza"]:.2f}',
                str(producto["ubicacion"] or "")
            ]

            existencia = producto["existencia"] or 0
            minimo = producto["minimo"] or 0

            if existencia == 0:
                color_fondo = QColor(170, 35, 35)
            elif existencia <= minimo:
                color_fondo = QColor(200, 170, 40)
            else:
                color_fondo = None

            for columna, dato in enumerate(datos_fila):

                if columna == 2:
                    item = QTableWidgetItem()
                    item.setData(
                        Qt.ItemDataRole.DisplayRole,
                        existencia
                    )

                elif columna == 3:
                    precio = producto["precio_pieza"] or 0

                    item = QTableWidgetItem()
                    item.setData(
                        Qt.ItemDataRole.DisplayRole,
                        precio
                    )
                    item.setText(f"${precio:.2f}")

                else:
                    item = QTableWidgetItem(dato)

                if columna == 2:
                    item.setTextAlignment(Qt.AlignCenter)

                elif columna == 3:
                    item.setTextAlignment(
                        Qt.AlignRight | Qt.AlignVCenter
                    )

                if color_fondo:
                    item.setBackground(color_fondo)

                tabla.setItem(fila, columna, item)

        # Reactivar el ordenamiento
        tabla.setSortingEnabled(True)

        # Restaurar el orden que estaba usando el usuario
        tabla.sortItems(columna_orden, sentido_orden)

        total_productos = len(productos)

        inventario_bajo = sum(
            1 for p in productos
            if (p["existencia"] or 0) > 0
            and (p["existencia"] or 0) <= (p["minimo"] or 0)
        )

        agotados = sum(
            1 for p in productos
            if (p["existencia"] or 0) == 0
        )

        self.ui.lblTotalProductos.setText(
            f"Productos: {total_productos}"
        )

        self.ui.lblInventarioBajo.setText(
            f"Inventario bajo: {inventario_bajo}"
        )

        self.ui.lblAgotados.setText(
            f"Agotados: {agotados}"
        )

    def configurar_atajos(self):
        self.atajo_nuevo = QShortcut(
            QKeySequence("Ctrl+N"),
            self
        )
        self.atajo_nuevo.activated.connect(
            self.abrir_nuevo_producto
        )

        self.atajo_buscar = QShortcut(
            QKeySequence("Ctrl+F"),
            self
        )
        self.atajo_buscar.activated.connect(
            self.enfocar_busqueda
        )

        self.atajo_editar = QShortcut(
            QKeySequence("F2"),
            self
        )
        self.atajo_editar.activated.connect(
            self.editar_producto_seleccionado
        )

        self.atajo_eliminar = QShortcut(
            QKeySequence("Delete"),
            self
        )
        self.atajo_eliminar.activated.connect(
            self.eliminar_producto
        )

        self.atajo_recargar = QShortcut(
            QKeySequence("F5"),
            self
        )
        self.atajo_recargar.activated.connect(
            self.cargar_productos
        )

    def enfocar_busqueda(self):
        self.ui.txtBuscar.setFocus()
        self.ui.txtBuscar.selectAll()

    def editar_producto_seleccionado(self):
        fila = self.ui.tblProductos.currentRow()

        if fila < 0:
            QMessageBox.information(
                self,
                "Editar producto",
                "Selecciona un producto para editar."
            )
            return

        self.editar_producto(fila, 0)

    def closeEvent(self, event):
        if (
            hasattr(self, "ventana_ventas")
            and self.ventana_ventas.isVisible()
        ):
            self.ventana_ventas.close()

        if (
            hasattr(self, "ventana_compras")
            and self.ventana_compras.isVisible()
        ):
            self.ventana_compras.close()

        if (
            hasattr(self, "ventana_historial_compras")
            and self.ventana_historial_compras.isVisible()
        ):
            self.ventana_historial_compras.close()

        if (
            hasattr(self, "ventana_etiquetas")
            and self.ventana_etiquetas.isVisible()
        ):
            self.ventana_etiquetas.close()

        event.accept()

    def abrir_historial(self):
        if (
            hasattr(self, "ventana_historial")
            and self.ventana_historial.isVisible()
        ):
            self.ventana_historial.raise_()
            self.ventana_historial.activateWindow()
            return

        self.ventana_historial = HistorialWindow()

        self.ventana_historial.devolucion_registrada.connect(
            self.cargar_productos
        )

        self.ventana_historial.show()

    def abrir_reportes(self):
        self.ventana_reportes = ReportesWindow()
        self.ventana_reportes.show()

    def abrir_compras(self):
        if (
            hasattr(self, "ventana_compras")
            and self.ventana_compras.isVisible()
        ):
            self.ventana_compras.raise_()
            self.ventana_compras.activateWindow()
            return

        self.ventana_compras = ComprasWindow()

        self.ventana_compras.compra_registrada.connect(
            self.cargar_productos
        )

        self.ventana_compras.show()

    def abrir_historial_compras(self):
        if (
            hasattr(self, "ventana_historial_compras")
            and self.ventana_historial_compras.isVisible()
        ):
            self.ventana_historial_compras.raise_()
            self.ventana_historial_compras.activateWindow()
            return

        self.ventana_historial_compras = HistorialComprasWindow()
        self.ventana_historial_compras.show()

    def abrir_etiquetas(self):
        if (
            hasattr(self, "ventana_etiquetas")
            and self.ventana_etiquetas.isVisible()
        ):
            self.ventana_etiquetas.raise_()
            self.ventana_etiquetas.activateWindow()
            return

        self.ventana_etiquetas = EtiquetasWindow()
        self.ventana_etiquetas.show()
