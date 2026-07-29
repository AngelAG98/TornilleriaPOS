from PySide6.QtWidgets import QDialog, QMessageBox
from views.nuevo_producto import Ui_Dialog
from controllers.producto_controller import (
    guardar_producto,
    actualizar_producto,
    codigo_existe
)

class NuevoProducto(QDialog):
    def __init__(self, producto=None):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.producto = producto

        # Llenar ComboBox de categoría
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

        # Llenar ComboBox de material
        self.ui.txtMaterial.addItems([
            "Normal",
            "Grado 5",
            "Grado 8",
            "Galvanizado",
            "Aglomerada"
        ])

        # Llenar ComboBox de cabeza
        self.ui.txtCabeza.addItems([
            "Hexagonal",
            "Allen",
            "Allen Plano",
            "Combinada",
            "Plana",
            "Coche",
            "Arado"
        ])

        # Llenar ComboBox de rosca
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

        if self.producto:
            self.setWindowTitle("Editar Producto")

            self.ui.txtCodigo.setText(self.producto["codigo"])
            self.ui.txtCategoria.setCurrentText(self.producto["categoria"])
            self.ui.txtDescripcion.setText(self.producto["descripcion"])
            self.ui.txtDiametro.setText(self.producto["diametro"])
            self.ui.txtLargo.setText(self.producto["largo"])
            self.ui.txtMaterial.setCurrentText(self.producto["material"])
            self.ui.txtCabeza.setCurrentText(self.producto["cabeza"])
            self.ui.txtRosca.setCurrentText(self.producto["rosca"])
            self.ui.txtExistencia.setValue(self.producto["existencia"])
            self.ui.txtPrecioPieza.setValue(self.producto["precio_pieza"])
            self.ui.txtPrecioCiento.setValue(self.producto["precio_ciento"])
            self.ui.txtCosto.setValue(self.producto["costo"])
            self.ui.txtMinimo.setValue(self.producto["minimo"])
            self.ui.txtUbicacion.setText(self.producto["ubicacion"])


        # Conectar botones
        self.ui.btnCancelar.clicked.connect(self.close)
        self.ui.btnGuardar.clicked.connect(self.guardar_producto)

        # Cargar datos si se está editando un producto
        if self.producto:
            self.setWindowTitle("Editar Producto")

            self.ui.txtCodigo.setText(
                str(self.producto["codigo"] or "")
            )

            self.ui.txtCategoria.setCurrentText(
                str(self.producto["categoria"] or "")
            )

            self.ui.txtDescripcion.setText(
                str(self.producto["descripcion"] or "")
            )

            self.ui.txtDiametro.setText(
                str(self.producto["diametro"] or "")
            )

            self.ui.txtLargo.setText(
                str(self.producto["largo"] or "")
            )

            self.ui.txtMaterial.setCurrentText(
                str(self.producto["material"] or "")
            )

            self.ui.txtCabeza.setCurrentText(
                str(self.producto["cabeza"] or "")
            )

            self.ui.txtRosca.setCurrentText(
                str(self.producto["rosca"] or "")
            )

            self.ui.txtExistencia.setValue(
                self.producto["existencia"] or 0
            )

            self.ui.txtPrecioPieza.setValue(
                self.producto["precio_pieza"] or 0
            )

            self.ui.txtPrecioCiento.setValue(
                self.producto["precio_ciento"] or 0
            )

            self.ui.txtCosto.setValue(
                self.producto["costo"] or 0
            )

            self.ui.txtMinimo.setValue(
                self.producto["minimo"] or 0
            )

            self.ui.txtUbicacion.setText(
                str(self.producto["ubicacion"] or "")
            )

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

        codigo_original = None

        if self.producto:
            codigo_original = str(self.producto["codigo"]).strip().upper()

        if codigo != codigo_original and codigo_existe(codigo):
            QMessageBox.warning(
                self,
                "Código duplicado",
                "Ya existe un producto con ese código."
            )
            return


        if self.producto:
            actualizar_producto(
                self.producto["id"],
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
                "Producto actualizado",
                "Los cambios se guardaron correctamente."
            )

        else:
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