# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'nuevo_producto.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QDoubleSpinBox,
    QGridLayout, QGroupBox, QLabel, QLineEdit,
    QSizePolicy, QSpinBox, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(464, 540)
        self.verticalLayout_2 = QVBoxLayout(Dialog)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.grpDatosProducto = QGroupBox(Dialog)
        self.grpDatosProducto.setObjectName(u"grpDatosProducto")
        self.widget = QWidget(self.grpDatosProducto)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 30, 411, 449))
        self.gridLayout = QGridLayout(self.widget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.txtCodigo = QLineEdit(self.widget)
        self.txtCodigo.setObjectName(u"txtCodigo")

        self.gridLayout.addWidget(self.txtCodigo, 1, 2, 1, 1)

        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 1, 0, 1, 1)

        self.label_3 = QLabel(self.widget)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)

        self.label_13 = QLabel(self.widget)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout.addWidget(self.label_13, 13, 0, 1, 1)

        self.label_11 = QLabel(self.widget)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout.addWidget(self.label_11, 11, 0, 1, 1)

        self.txtLargo = QLineEdit(self.widget)
        self.txtLargo.setObjectName(u"txtLargo")

        self.gridLayout.addWidget(self.txtLargo, 5, 2, 1, 1)

        self.label_6 = QLabel(self.widget)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 6, 0, 1, 1)

        self.label_10 = QLabel(self.widget)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 10, 0, 1, 1)

        self.label_2 = QLabel(self.widget)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.txtDescripcion = QLineEdit(self.widget)
        self.txtDescripcion.setObjectName(u"txtDescripcion")

        self.gridLayout.addWidget(self.txtDescripcion, 3, 2, 1, 1)

        self.label_8 = QLabel(self.widget)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 8, 0, 1, 1)

        self.label_4 = QLabel(self.widget)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 4, 0, 1, 1)

        self.label_9 = QLabel(self.widget)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 9, 0, 1, 1)

        self.label_12 = QLabel(self.widget)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout.addWidget(self.label_12, 12, 0, 1, 1)

        self.label_7 = QLabel(self.widget)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 7, 0, 1, 1)

        self.label_5 = QLabel(self.widget)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 5, 0, 1, 1)

        self.txtDiametro = QLineEdit(self.widget)
        self.txtDiametro.setObjectName(u"txtDiametro")

        self.gridLayout.addWidget(self.txtDiametro, 4, 2, 1, 1)

        self.label_14 = QLabel(self.widget)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout.addWidget(self.label_14, 14, 0, 1, 1)

        self.txtUbicacion = QLineEdit(self.widget)
        self.txtUbicacion.setObjectName(u"txtUbicacion")

        self.gridLayout.addWidget(self.txtUbicacion, 14, 2, 1, 1)

        self.txtMaterial = QComboBox(self.widget)
        self.txtMaterial.setObjectName(u"txtMaterial")

        self.gridLayout.addWidget(self.txtMaterial, 6, 2, 1, 1)

        self.txtCategoria = QComboBox(self.widget)
        self.txtCategoria.setObjectName(u"txtCategoria")

        self.gridLayout.addWidget(self.txtCategoria, 2, 2, 1, 1)

        self.txtCabeza = QComboBox(self.widget)
        self.txtCabeza.setObjectName(u"txtCabeza")

        self.gridLayout.addWidget(self.txtCabeza, 7, 2, 1, 1)

        self.txtRosca = QComboBox(self.widget)
        self.txtRosca.setObjectName(u"txtRosca")

        self.gridLayout.addWidget(self.txtRosca, 8, 2, 1, 1)

        self.txtExistencia = QSpinBox(self.widget)
        self.txtExistencia.setObjectName(u"txtExistencia")
        self.txtExistencia.setMaximum(999999)

        self.gridLayout.addWidget(self.txtExistencia, 9, 2, 1, 1)

        self.txtPrecioPieza = QDoubleSpinBox(self.widget)
        self.txtPrecioPieza.setObjectName(u"txtPrecioPieza")
        self.txtPrecioPieza.setMaximum(99999999.000000000000000)
        self.txtPrecioPieza.setSingleStep(50.000000000000000)

        self.gridLayout.addWidget(self.txtPrecioPieza, 10, 2, 1, 1)

        self.txtPrecioCiento = QDoubleSpinBox(self.widget)
        self.txtPrecioCiento.setObjectName(u"txtPrecioCiento")
        self.txtPrecioCiento.setMaximum(99999999.000000000000000)
        self.txtPrecioCiento.setSingleStep(50.000000000000000)

        self.gridLayout.addWidget(self.txtPrecioCiento, 11, 2, 1, 1)

        self.txtCosto = QDoubleSpinBox(self.widget)
        self.txtCosto.setObjectName(u"txtCosto")
        self.txtCosto.setMaximum(99999999.000000000000000)
        self.txtCosto.setSingleStep(50.000000000000000)

        self.gridLayout.addWidget(self.txtCosto, 12, 2, 1, 1)

        self.txtMinimo = QSpinBox(self.widget)
        self.txtMinimo.setObjectName(u"txtMinimo")
        self.txtMinimo.setMaximum(999999)

        self.gridLayout.addWidget(self.txtMinimo, 13, 2, 1, 1)


        self.verticalLayout.addWidget(self.grpDatosProducto)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.grpDatosProducto.setTitle(QCoreApplication.translate("Dialog", u"Datos del producto", None))
        self.txtCodigo.setText("")
        self.label.setText(QCoreApplication.translate("Dialog", u"C\u00f3digo:", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Descripci\u00f3n:", None))
        self.label_13.setText(QCoreApplication.translate("Dialog", u"M\u00ednimo:", None))
        self.label_11.setText(QCoreApplication.translate("Dialog", u"Precio ciento:", None))
        self.txtLargo.setText("")
        self.label_6.setText(QCoreApplication.translate("Dialog", u"Material:", None))
        self.label_10.setText(QCoreApplication.translate("Dialog", u"Precio pieza:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Categor\u00eda:", None))
        self.txtDescripcion.setText("")
        self.label_8.setText(QCoreApplication.translate("Dialog", u"Rosca:", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Di\u00e1metro:", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"Existencia:", None))
        self.label_12.setText(QCoreApplication.translate("Dialog", u"Costo:", None))
        self.label_7.setText(QCoreApplication.translate("Dialog", u"Cabeza:", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Largo:", None))
        self.txtDiametro.setText("")
        self.label_14.setText(QCoreApplication.translate("Dialog", u"Ubicaci\u00f3n:", None))
        self.txtPrecioPieza.setPrefix(QCoreApplication.translate("Dialog", u"$", None))
        self.txtPrecioCiento.setPrefix(QCoreApplication.translate("Dialog", u"$", None))
        self.txtCosto.setPrefix(QCoreApplication.translate("Dialog", u"$", None))
    # retranslateUi

