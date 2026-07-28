from PySide6.QtWidgets import QDialog, QMessageBox
from views.nuevo_producto import Ui_Dialog
from controllers.producto_controller import guardar_producto, codigo_existe

class NuevoProducto(QDialog):
    def __init__(self):
        super().__init__()


        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.txtCategoria.addItems([
            "Tornillo estándar",
            "Tornillo fino",
            "Tornillo milimétrico",
            "Pija",
            "Birlo",
            "Rondana",
            "Tuerca",
            "Remache",
            "Herramienta"
        ])

        self.ui.txtMaterial.addItems([
            "Normal",
            "Grado 5",
            "Grado 8",
            "Galvanizado",
            "Aglomerada"
        ])

        self.ui.txtCabeza.addItems([
            "Hexagonal",
            "Allen",
            "Allen Plano",
            "Combinada",
            "Plana",
            "Coche",
            "Arado"
        ])

        self.ui.txtRosca.addItems([
            "Estándar",
            "Fina",
            "Milimétrica",
            "MM 1.00",
            "MM 1.25",
            "MM 1.50",
            "MM 2.00",
            "MM 2.50"
        ])

        # Conectar botones
        self.ui.btnCancelar.clicked.connect(self.close)
        self.ui.btnGuardar.clicked.connect(self.guardar_producto)

    def guardar_producto(self):
        codigo = self.ui.txtCodigo.text().strip().upper()
        categoria = self.ui.txtCategoria.currentText()
        descripcion = self.ui.txtDescripcion.text()
        diametro = self.ui.txtDiametro.text()
        largo = self.ui.txtLargo.text()
        material = self.ui.txtMaterial.currentText()
        cabeza = self.ui.txtCabeza.currentText()
        rosca = self.ui.txtRosca.currentText()
        existencia = self.ui.txtExistencia.value()
        precio_pieza = self.ui.txtPrecioPieza.value()
        precio_ciento = self.ui.txtPrecioCiento.value()
        costo = self.ui.txtCosto.value()
        minimo = self.ui.txtMinimo.value()
        ubicacion = self.ui.txtUbicacion.text()

        # Validaciones#

        # Validar código
        if not codigo.strip():
            QMessageBox.warning(
                self,
                "Campo obligatorio",
                "Debe ingresar un código."
            )
            return

        # Validar descripción
        if not descripcion.strip():
            QMessageBox.warning(
                self,
                "Campo obligatorio",
                "Debe ingresar una descripción."
            )
            return

        # Validar precio
        if precio_pieza <= 0:
            QMessageBox.warning(
                self,
                "Precio inválido",
                "El precio por pieza debe ser mayor que cero."
            )
            return

        if codigo_existe(codigo.strip()):
            QMessageBox.warning(
                self,
                "Código duplicado",
                "Ya existe un producto con ese código."
            )
            return


        guardar_producto(
            codigo,
            categoria,
            descripcion,
            diametro,
            largo,
            material,
            cabeza,
            rosca,
            existencia,
            precio_pieza,
            precio_ciento,
            costo,
            minimo,
            ubicacion
        )

        QMessageBox.information(
            self,
            "Producto guardado",
            "El producto se guardó correctamente."
        )
        
        self.accept()
        
        
