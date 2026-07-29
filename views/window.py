from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QMessageBox
)
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt

from views.nuevo_producto_window import NuevoProducto
from views.main_window import Ui_MainWindow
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

        self.ui.txtBuscar.textChanged.connect(self.buscar_producto)

        self.ui.tblProductos.cellDoubleClicked.connect(self.editar_producto)
        
        self.configurar_tabla()
        self.cargar_productos()

    def abrir_nuevo_producto(self):
        ventana = NuevoProducto()

        if ventana.exec():
            self.cargar_productos()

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


    def cargar_productos(self):
        productos = obtener_productos()

        self.ui.tblProductos.setRowCount(0)

        for producto in productos:
            fila = self.ui.tblProductos.rowCount()
            self.ui.tblProductos.insertRow(fila)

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
                item = QTableWidgetItem(dato)

                # Centrar existencia
                if columna == 2:
                    item.setTextAlignment(Qt.AlignCenter)

                # Alinear precio a la derecha y centrado verticalmente
                elif columna == 3:
                    item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)

                if color_fondo:
                    item.setBackground(color_fondo)

                self.ui.tblProductos.setItem(
                    fila,
                    columna,
                    item
                )