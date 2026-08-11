# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'etiquetas.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 781, 51))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.lblTitulo = QLabel(self.verticalLayoutWidget)
        self.lblTitulo.setObjectName(u"lblTitulo")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.lblTitulo.setFont(font)
        self.lblTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.lblTitulo)

        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 60, 781, 80))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.horizontalLayoutWidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.txtBuscarProducto = QLineEdit(self.horizontalLayoutWidget)
        self.txtBuscarProducto.setObjectName(u"txtBuscarProducto")

        self.horizontalLayout.addWidget(self.txtBuscarProducto)

        self.btnAgregar = QPushButton(self.horizontalLayoutWidget)
        self.btnAgregar.setObjectName(u"btnAgregar")

        self.horizontalLayout.addWidget(self.btnAgregar)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.tblEtiquetas = QTableWidget(self.centralwidget)
        if (self.tblEtiquetas.columnCount() < 4):
            self.tblEtiquetas.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblEtiquetas.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblEtiquetas.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblEtiquetas.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblEtiquetas.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tblEtiquetas.setObjectName(u"tblEtiquetas")
        self.tblEtiquetas.setGeometry(QRect(10, 140, 781, 401))
        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(10, 550, 781, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.lblTotalEtiquetas = QLabel(self.horizontalLayoutWidget_2)
        self.lblTotalEtiquetas.setObjectName(u"lblTotalEtiquetas")

        self.horizontalLayout_2.addWidget(self.lblTotalEtiquetas)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.btnGenerarPDF = QPushButton(self.horizontalLayoutWidget_2)
        self.btnGenerarPDF.setObjectName(u"btnGenerarPDF")

        self.horizontalLayout_2.addWidget(self.btnGenerarPDF)

        self.btnImprimir = QPushButton(self.horizontalLayoutWidget_2)
        self.btnImprimir.setObjectName(u"btnImprimir")

        self.horizontalLayout_2.addWidget(self.btnImprimir)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lblTitulo.setText(QCoreApplication.translate("MainWindow", u"IMPRIMIR ETIQUETAS", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo:", None))
        self.txtBuscarProducto.setPlaceholderText(QCoreApplication.translate("MainWindow", u"C\u00f3digo del producto", None))
        self.btnAgregar.setText(QCoreApplication.translate("MainWindow", u"Agregar", None))
        ___qtablewidgetitem = self.tblEtiquetas.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None))
        ___qtablewidgetitem1 = self.tblEtiquetas.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Producto", None))
        ___qtablewidgetitem2 = self.tblEtiquetas.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Etiquetas", None))
        ___qtablewidgetitem3 = self.tblEtiquetas.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Acci\u00f3n", None))
        self.lblTotalEtiquetas.setText(QCoreApplication.translate("MainWindow", u"Total de etiquetas: 0", None))
        self.btnGenerarPDF.setText(QCoreApplication.translate("MainWindow", u"Generar PDF", None))
        self.btnImprimir.setText(QCoreApplication.translate("MainWindow", u"Imprimir", None))
    # retranslateUi

