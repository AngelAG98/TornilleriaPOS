from PySide6.QtWidgets import QMainWindow, QTableWidgetItem
from views.nuevo_producto_window import NuevoProducto
from views.main_window import Ui_MainWindow
from controllers.producto_controller import (
    obtener_productos,
    obtener_producto_por_codigo
)
from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QAbstractItemView
)



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.actionNuevoProducto.triggered.connect(self.abrir_nuevo_producto)

         # Conectar el botón Buscar
        self.ui.btnBuscar.clicked.connect(self.buscar_producto)

        self.ui.tblProductos.cellDoubleClicked.connect(self.editar_producto)
        
        self.configurar_tabla()
        self.cargar_productos()

    def abrir_nuevo_producto(self):
        ventana = NuevoProducto()

        if ventana.exec():
            self.cargar_productos()

    def buscar_producto(self):
        texto = self.ui.txtBuscar.text()
        print(f"Buscando: {texto}")

    def editar_producto(self, fila, columna):
        codigo = self.ui.tblProductos.item(fila, 0).text()

        producto = obtener_producto_por_codigo(codigo)

        ventana = NuevoProducto(producto)

        if ventana.exec():
            self.cargar_productos()
    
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

        self.ui.tblProductos.horizontalHeader().setStretchLastSection(True)
        self.ui.tblProductos.setColumnWidth(0, 120)
        self.ui.tblProductos.setColumnWidth(1, 350)
        self.ui.tblProductos.setColumnWidth(2, 100)
        self.ui.tblProductos.setColumnWidth(3, 100)


    def cargar_productos(self):
        productos = obtener_productos()

        self.ui.tblProductos.setRowCount(0)

        for producto in productos:
            fila = self.ui.tblProductos.rowCount()
            self.ui.tblProductos.insertRow(fila)

            self.ui.tblProductos.setItem(
                fila, 0, QTableWidgetItem(str(producto["codigo"] or ""))
            )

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

            self.ui.tblProductos.setItem(
                fila,
                1,
                QTableWidgetItem(descripcion_completa)
            )

            self.ui.tblProductos.setItem(
                fila, 2, QTableWidgetItem(str(producto["existencia"]))
            )
            self.ui.tblProductos.setItem(
                fila, 3, QTableWidgetItem(f'${producto["precio_pieza"]:.2f}')
            )
            self.ui.tblProductos.setItem(
                fila, 4, QTableWidgetItem(str(producto["ubicacion"] or ""))
            )