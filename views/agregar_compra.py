# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'agregar_compra.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QDoubleSpinBox, QGridLayout,
    QLabel, QPushButton, QSizePolicy, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(350, 180)
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(30, 30, 291, 141))
        self.gridLayout = QGridLayout(self.verticalLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.btnCancelar = QPushButton(self.verticalLayoutWidget)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.gridLayout.addWidget(self.btnCancelar, 3, 1, 1, 1)

        self.spnCosto = QDoubleSpinBox(self.verticalLayoutWidget)
        self.spnCosto.setObjectName(u"spnCosto")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.spnCosto.setFont(font)
        self.spnCosto.setDecimals(4)
        self.spnCosto.setMaximum(999999.000000000000000)

        self.gridLayout.addWidget(self.spnCosto, 1, 1, 1, 1)

        self.spnCantidad = QSpinBox(self.verticalLayoutWidget)
        self.spnCantidad.setObjectName(u"spnCantidad")
        self.spnCantidad.setFont(font)
        self.spnCantidad.setMinimum(1)
        self.spnCantidad.setMaximum(999999)

        self.gridLayout.addWidget(self.spnCantidad, 0, 1, 1, 1)

        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")
        self.label.setFont(font)

        self.gridLayout.addWidget(self.label, 1, 0, 1, 1)

        self.lblTituloCantidad = QLabel(self.verticalLayoutWidget)
        self.lblTituloCantidad.setObjectName(u"lblTituloCantidad")
        self.lblTituloCantidad.setFont(font)

        self.gridLayout.addWidget(self.lblTituloCantidad, 0, 0, 1, 1)

        self.btnAceptar = QPushButton(self.verticalLayoutWidget)
        self.btnAceptar.setObjectName(u"btnAceptar")

        self.gridLayout.addWidget(self.btnAceptar, 3, 0, 1, 1)

        self.label_3 = QLabel(self.verticalLayoutWidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.verticalLayoutWidget_2 = QWidget(Dialog)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(30, 6, 291, 25))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.verticalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")
        font1 = QFont()
        font1.setPointSize(13)
        font1.setBold(True)
        self.label_2.setFont(font1)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_2)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u" agregar compra", None))
        self.btnCancelar.setText(QCoreApplication.translate("Dialog", u"Cancelar", None))
        self.spnCosto.setPrefix(QCoreApplication.translate("Dialog", u"$", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Costo unitario: ", None))
        self.lblTituloCantidad.setText(QCoreApplication.translate("Dialog", u"Cantidad:", None))
        self.btnAceptar.setText(QCoreApplication.translate("Dialog", u"Aceptar", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Subtotal:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u" AGREGAR A COMPRA  ", None))
    # retranslateUi

