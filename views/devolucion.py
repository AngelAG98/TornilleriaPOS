# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'devolucion.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QHeaderView,
    QLabel, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(798, 490)
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 771, 31))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.lblTitulo = QLabel(self.verticalLayoutWidget)
        self.lblTitulo.setObjectName(u"lblTitulo")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.lblTitulo.setFont(font)
        self.lblTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.lblTitulo)

        self.horizontalLayoutWidget = QWidget(Dialog)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 40, 771, 31))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.lblVenta = QLabel(self.horizontalLayoutWidget)
        self.lblVenta.setObjectName(u"lblVenta")

        self.horizontalLayout.addWidget(self.lblVenta)

        self.lblFecha = QLabel(self.horizontalLayoutWidget)
        self.lblFecha.setObjectName(u"lblFecha")

        self.horizontalLayout.addWidget(self.lblFecha)

        self.tblDevolucion = QTableWidget(Dialog)
        if (self.tblDevolucion.columnCount() < 6):
            self.tblDevolucion.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblDevolucion.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tblDevolucion.setObjectName(u"tblDevolucion")
        self.tblDevolucion.setGeometry(QRect(10, 80, 771, 301))
        self.verticalLayoutWidget_2 = QWidget(Dialog)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(560, 390, 221, 31))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.lblTotalDevolucion = QLabel(self.verticalLayoutWidget_2)
        self.lblTotalDevolucion.setObjectName(u"lblTotalDevolucion")
        self.lblTotalDevolucion.setFont(font)

        self.verticalLayout_2.addWidget(self.lblTotalDevolucion)

        self.horizontalLayoutWidget_2 = QWidget(Dialog)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(558, 430, 221, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.btnConfirmar = QPushButton(self.horizontalLayoutWidget_2)
        self.btnConfirmar.setObjectName(u"btnConfirmar")

        self.horizontalLayout_2.addWidget(self.btnConfirmar)

        self.btnCancelar = QPushButton(self.horizontalLayoutWidget_2)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.horizontalLayout_2.addWidget(self.btnCancelar)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.lblTitulo.setText(QCoreApplication.translate("Dialog", u"DEVOLUCI\u00d3N DE PRODUCTOS", None))
        self.lblVenta.setText(QCoreApplication.translate("Dialog", u"Venta:", None))
        self.lblFecha.setText(QCoreApplication.translate("Dialog", u"Fecha:", None))
        ___qtablewidgetitem = self.tblDevolucion.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"C\u00f3digo", None))
        ___qtablewidgetitem1 = self.tblDevolucion.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"Producto", None))
        ___qtablewidgetitem2 = self.tblDevolucion.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Dialog", u"Vendido", None))
        ___qtablewidgetitem3 = self.tblDevolucion.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Dialog", u"Devuelto", None))
        ___qtablewidgetitem4 = self.tblDevolucion.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Dialog", u"Disponible", None))
        ___qtablewidgetitem5 = self.tblDevolucion.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Dialog", u"Devolver", None))
        self.lblTotalDevolucion.setText(QCoreApplication.translate("Dialog", u"Total a devolver: $0.00", None))
        self.btnConfirmar.setText(QCoreApplication.translate("Dialog", u"Confirmar", None))
        self.btnCancelar.setText(QCoreApplication.translate("Dialog", u"Cancelar", None))
    # retranslateUi

