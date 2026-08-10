# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'detalle_compra.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QHeaderView,
    QLabel, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(658, 441)
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 9, 641, 22))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.verticalLayoutWidget_2 = QWidget(Dialog)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(10, 30, 221, 68))
        self.gridLayout = QGridLayout(self.verticalLayoutWidget_2)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.label_4 = QLabel(self.verticalLayoutWidget_2)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 2, 0, 1, 1)

        self.label_2 = QLabel(self.verticalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 0, 0, 1, 1)

        self.label_3 = QLabel(self.verticalLayoutWidget_2)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 1, 0, 1, 1)

        self.lblFolio = QLabel(self.verticalLayoutWidget_2)
        self.lblFolio.setObjectName(u"lblFolio")

        self.gridLayout.addWidget(self.lblFolio, 0, 1, 1, 1)

        self.lblFecha = QLabel(self.verticalLayoutWidget_2)
        self.lblFecha.setObjectName(u"lblFecha")

        self.gridLayout.addWidget(self.lblFecha, 1, 1, 1, 1)

        self.lblProveedor = QLabel(self.verticalLayoutWidget_2)
        self.lblProveedor.setObjectName(u"lblProveedor")

        self.gridLayout.addWidget(self.lblProveedor, 2, 1, 1, 1)

        self.verticalLayoutWidget_3 = QWidget(Dialog)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(10, 100, 641, 241))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_3)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tblDetalleCompra = QTableWidget(self.verticalLayoutWidget_3)
        if (self.tblDetalleCompra.columnCount() < 5):
            self.tblDetalleCompra.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblDetalleCompra.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblDetalleCompra.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblDetalleCompra.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblDetalleCompra.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblDetalleCompra.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblDetalleCompra.setObjectName(u"tblDetalleCompra")

        self.verticalLayout_2.addWidget(self.tblDetalleCompra)

        self.verticalLayoutWidget_4 = QWidget(Dialog)
        self.verticalLayoutWidget_4.setObjectName(u"verticalLayoutWidget_4")
        self.verticalLayoutWidget_4.setGeometry(QRect(490, 360, 161, 41))
        self.gridLayout_2 = QGridLayout(self.verticalLayoutWidget_4)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.verticalLayoutWidget_4)
        self.label_5.setObjectName(u"label_5")
        font1 = QFont()
        font1.setBold(True)
        self.label_5.setFont(font1)

        self.gridLayout_2.addWidget(self.label_5, 0, 0, 1, 1)

        self.lblTotalCompra = QLabel(self.verticalLayoutWidget_4)
        self.lblTotalCompra.setObjectName(u"lblTotalCompra")
        font2 = QFont()
        font2.setPointSize(14)
        font2.setBold(True)
        self.lblTotalCompra.setFont(font2)

        self.gridLayout_2.addWidget(self.lblTotalCompra, 0, 1, 1, 1)

        self.btnCerrar = QPushButton(Dialog)
        self.btnCerrar.setObjectName(u"btnCerrar")
        self.btnCerrar.setGeometry(QRect(560, 410, 94, 26))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"DETALLE DE COMPRA", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Proveedor:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Folio:", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Fecha:", None))
        self.lblFolio.setText(QCoreApplication.translate("Dialog", u"000001", None))
        self.lblFecha.setText("")
        self.lblProveedor.setText("")
        ___qtablewidgetitem = self.tblDetalleCompra.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"C\u00f3digo", None))
        ___qtablewidgetitem1 = self.tblDetalleCompra.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"Producto", None))
        ___qtablewidgetitem2 = self.tblDetalleCompra.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Dialog", u"Cantidad", None))
        ___qtablewidgetitem3 = self.tblDetalleCompra.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Dialog", u"Costo", None))
        ___qtablewidgetitem4 = self.tblDetalleCompra.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Dialog", u"Subtotal", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"TOTAL:", None))
        self.lblTotalCompra.setText(QCoreApplication.translate("Dialog", u"00000", None))
        self.btnCerrar.setText(QCoreApplication.translate("Dialog", u"Cerrar", None))
    # retranslateUi

