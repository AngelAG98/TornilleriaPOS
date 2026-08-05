from PySide6.QtWidgets import QMainWindow

from views.historial import Ui_MainWindow


class HistorialWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)