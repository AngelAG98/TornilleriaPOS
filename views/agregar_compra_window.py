from PySide6.QtWidgets import QDialog

from views.agregar_compra import Ui_Dialog


class AgregarCompraDialog(QDialog):
    def __init__(self, cantidad_actual=1, costo_actual=0):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.spnCantidad.setValue(cantidad_actual)
        self.ui.spnCosto.setValue(costo_actual)

        self.ui.btnAceptar.clicked.connect(self.accept)
        self.ui.btnCancelar.clicked.connect(self.reject)

    def obtener_datos(self):
        return {
            "cantidad": self.ui.spnCantidad.value(),
            "costo": self.ui.spnCosto.value()
        }