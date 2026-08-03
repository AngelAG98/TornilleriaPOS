from PySide6.QtWidgets import QDialog

from views.cambiar_cantidad_window import Ui_Dialog


from PySide6.QtWidgets import QDialog

from views.cambiar_cantidad_window import Ui_Dialog


class CambiarCantidad(QDialog):
    def __init__(self, cantidad_actual=1):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.spnCantidad.setValue(cantidad_actual)

        self.ui.btnAceptar.clicked.connect(self.accept)
        self.ui.btnCancelar.clicked.connect(self.reject)

    def obtener_cantidad(self):
        return self.ui.spnCantidad.value()