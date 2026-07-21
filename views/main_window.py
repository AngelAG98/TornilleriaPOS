# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QTableView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1200, 700)
        MainWindow.setMinimumSize(QSize(1200, 700))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frameBusqueda = QFrame(self.centralwidget)
        self.frameBusqueda.setObjectName(u"frameBusqueda")
        self.frameBusqueda.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameBusqueda.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayoutWidget = QWidget(self.frameBusqueda)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 10, 511, 80))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setSpacing(8)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(8, 8, 8, 8)
        self.lblBuscar = QLabel(self.horizontalLayoutWidget)
        self.lblBuscar.setObjectName(u"lblBuscar")

        self.horizontalLayout.addWidget(self.lblBuscar)

        self.txtBuscar = QLineEdit(self.horizontalLayoutWidget)
        self.txtBuscar.setObjectName(u"txtBuscar")
        self.txtBuscar.setClearButtonEnabled(True)

        self.horizontalLayout.addWidget(self.txtBuscar)

        self.btnBuscar = QPushButton(self.horizontalLayoutWidget)
        self.btnBuscar.setObjectName(u"btnBuscar")

        self.horizontalLayout.addWidget(self.btnBuscar)


        self.verticalLayout.addWidget(self.frameBusqueda)

        self.frameProductos = QFrame(self.centralwidget)
        self.frameProductos.setObjectName(u"frameProductos")
        self.frameProductos.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameProductos.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayoutWidget_2 = QWidget(self.frameProductos)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(10, 10, 160, 80))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tblProductos = QTableView(self.verticalLayoutWidget_2)
        self.tblProductos.setObjectName(u"tblProductos")

        self.verticalLayout_2.addWidget(self.tblProductos)


        self.verticalLayout.addWidget(self.frameProductos)


        self.gridLayout.addLayout(self.verticalLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1200, 23))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        self.menuInventario = QMenu(self.menubar)
        self.menuInventario.setObjectName(u"menuInventario")
        self.menuVentas = QMenu(self.menubar)
        self.menuVentas.setObjectName(u"menuVentas")
        self.menuCompras = QMenu(self.menubar)
        self.menuCompras.setObjectName(u"menuCompras")
        self.menuReportes = QMenu(self.menubar)
        self.menuReportes.setObjectName(u"menuReportes")
        self.menuConfiguracion = QMenu(self.menubar)
        self.menuConfiguracion.setObjectName(u"menuConfiguracion")
        self.menuAyuda = QMenu(self.menubar)
        self.menuAyuda.setObjectName(u"menuAyuda")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menubar.addAction(self.menuInventario.menuAction())
        self.menubar.addAction(self.menuVentas.menuAction())
        self.menubar.addAction(self.menuCompras.menuAction())
        self.menubar.addAction(self.menuReportes.menuAction())
        self.menubar.addAction(self.menuConfiguracion.menuAction())
        self.menubar.addAction(self.menuAyuda.menuAction())

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Tornilleria POS", None))
        self.lblBuscar.setText(QCoreApplication.translate("MainWindow", u"Buscar:", None))
        self.txtBuscar.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar por c\u00f3digo, nombre o c\u00f3digo de barras...", None))
        self.btnBuscar.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuInventario.setTitle(QCoreApplication.translate("MainWindow", u"Inventario", None))
        self.menuVentas.setTitle(QCoreApplication.translate("MainWindow", u"Ventas", None))
        self.menuCompras.setTitle(QCoreApplication.translate("MainWindow", u"Compras", None))
        self.menuReportes.setTitle(QCoreApplication.translate("MainWindow", u"Reportes", None))
        self.menuConfiguracion.setTitle(QCoreApplication.translate("MainWindow", u"Configuracion", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))
    # retranslateUi

