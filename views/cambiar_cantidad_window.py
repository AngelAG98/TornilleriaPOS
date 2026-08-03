# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'cambiar_cantidad.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QLabel,
    QPushButton, QSizePolicy, QSpinBox, QWidget)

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
        self.lblTituloCantidad = QLabel(self.verticalLayoutWidget)
        self.lblTituloCantidad.setObjectName(u"lblTituloCantidad")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.lblTituloCantidad.setFont(font)

        self.gridLayout.addWidget(self.lblTituloCantidad, 0, 0, 1, 1)

        self.spnCantidad = QSpinBox(self.verticalLayoutWidget)
        self.spnCantidad.setObjectName(u"spnCantidad")
        self.spnCantidad.setFont(font)
        self.spnCantidad.setMinimum(1)
        self.spnCantidad.setMaximum(999999)

        self.gridLayout.addWidget(self.spnCantidad, 0, 1, 1, 1)

        self.btnAceptar = QPushButton(self.verticalLayoutWidget)
        self.btnAceptar.setObjectName(u"btnAceptar")

        self.gridLayout.addWidget(self.btnAceptar, 1, 0, 1, 1)

        self.btnCancelar = QPushButton(self.verticalLayoutWidget)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.gridLayout.addWidget(self.btnCancelar, 1, 1, 1, 1)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Cambiar cantidad", None))
        self.lblTituloCantidad.setText(QCoreApplication.translate("Dialog", u"Cantidad:", None))
        self.btnAceptar.setText(QCoreApplication.translate("Dialog", u"Aceptar", None))
        self.btnCancelar.setText(QCoreApplication.translate("Dialog", u"Cancelar", None))
    # retranslateUi

