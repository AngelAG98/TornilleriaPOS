from PySide6.QtWidgets import QDialog

from views.nuevo_producto import Ui_Dialog
from controllers.producto_controller import guardar_producto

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
        codigo = self.ui.txtCodigo.text()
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

        self.accept()
        
        
