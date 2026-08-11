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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QSizePolicy,
    QStatusBar, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(900, 700)
        MainWindow.setMinimumSize(QSize(900, 600))
        self.actionNuevoProducto = QAction(MainWindow)
        self.actionNuevoProducto.setObjectName(u"actionNuevoProducto")
        self.actionEliminarProducto = QAction(MainWindow)
        self.actionEliminarProducto.setObjectName(u"actionEliminarProducto")
        self.actionNuevaVenta = QAction(MainWindow)
        self.actionNuevaVenta.setObjectName(u"actionNuevaVenta")
        self.actionHistorial_de_ventas = QAction(MainWindow)
        self.actionHistorial_de_ventas.setObjectName(u"actionHistorial_de_ventas")
        self.actionVer_Reportes = QAction(MainWindow)
        self.actionVer_Reportes.setObjectName(u"actionVer_Reportes")
        self.actionIngresar_Compra = QAction(MainWindow)
        self.actionIngresar_Compra.setObjectName(u"actionIngresar_Compra")
        self.actionHistorial_Compras = QAction(MainWindow)
        self.actionHistorial_Compras.setObjectName(u"actionHistorial_Compras")
        self.actionImprimir_Etiquetas = QAction(MainWindow)
        self.actionImprimir_Etiquetas.setObjectName(u"actionImprimir_Etiquetas")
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
        self.horizontalLayoutWidget.setGeometry(QRect(10, 10, 801, 80))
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

        self.frameProductos = QFrame(self.frameBusqueda)
        self.frameProductos.setObjectName(u"frameProductos")
        self.frameProductos.setGeometry(QRect(0, 100, 821, 481))
        self.frameProductos.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameProductos.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameProductos)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.tblProductos = QTableWidget(self.frameProductos)
        if (self.tblProductos.columnCount() < 10):
            self.tblProductos.setColumnCount(10)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblProductos.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblProductos.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblProductos.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblProductos.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblProductos.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblProductos.setObjectName(u"tblProductos")
        self.tblProductos.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tblProductos.setAlternatingRowColors(True)
        self.tblProductos.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tblProductos.setColumnCount(10)

        self.verticalLayout_2.addWidget(self.tblProductos)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)

        self.lblTotalProductos = QLabel(self.frameBusqueda)
        self.lblTotalProductos.setObjectName(u"lblTotalProductos")
        self.lblTotalProductos.setGeometry(QRect(10, 590, 121, 18))
        self.lblInventarioBajo = QLabel(self.frameBusqueda)
        self.lblInventarioBajo.setObjectName(u"lblInventarioBajo")
        self.lblInventarioBajo.setGeometry(QRect(160, 590, 161, 18))
        self.lblAgotados = QLabel(self.frameBusqueda)
        self.lblAgotados.setObjectName(u"lblAgotados")
        self.lblAgotados.setGeometry(QRect(330, 590, 121, 18))

        self.verticalLayout.addWidget(self.frameBusqueda)


        self.gridLayout.addLayout(self.verticalLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 900, 23))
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
        self.menuArchivo.addAction(self.actionImprimir_Etiquetas)
        self.menuInventario.addAction(self.actionNuevoProducto)
        self.menuInventario.addAction(self.actionEliminarProducto)
        self.menuVentas.addAction(self.actionNuevaVenta)
        self.menuVentas.addAction(self.actionHistorial_de_ventas)
        self.menuCompras.addAction(self.actionIngresar_Compra)
        self.menuCompras.addAction(self.actionHistorial_Compras)
        self.menuReportes.addAction(self.actionVer_Reportes)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Tornilleria POS", None))
        self.actionNuevoProducto.setText(QCoreApplication.translate("MainWindow", u"Nuevo Producto", None))
        self.actionEliminarProducto.setText(QCoreApplication.translate("MainWindow", u"Eliminar Producto", None))
        self.actionNuevaVenta.setText(QCoreApplication.translate("MainWindow", u"Nueva Venta", None))
        self.actionHistorial_de_ventas.setText(QCoreApplication.translate("MainWindow", u"Historial de Ventas", None))
        self.actionVer_Reportes.setText(QCoreApplication.translate("MainWindow", u"Ver Reportes", None))
        self.actionIngresar_Compra.setText(QCoreApplication.translate("MainWindow", u"Ingresar Compra", None))
        self.actionHistorial_Compras.setText(QCoreApplication.translate("MainWindow", u"Historial de Compras", None))
        self.actionImprimir_Etiquetas.setText(QCoreApplication.translate("MainWindow", u"Imprimir Etiquetas", None))
        self.lblBuscar.setText(QCoreApplication.translate("MainWindow", u"Buscar:", None))
        self.txtBuscar.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar por c\u00f3digo, nombre o c\u00f3digo de barras...", None))
        ___qtablewidgetitem = self.tblProductos.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None))
        ___qtablewidgetitem1 = self.tblProductos.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Descripci\u00f3n", None))
        ___qtablewidgetitem2 = self.tblProductos.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Existencia", None))
        ___qtablewidgetitem3 = self.tblProductos.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Precio", None))
        ___qtablewidgetitem4 = self.tblProductos.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Ubicaci\u00f3n", None))
        self.lblTotalProductos.setText(QCoreApplication.translate("MainWindow", u"Productos: 0", None))
        self.lblInventarioBajo.setText(QCoreApplication.translate("MainWindow", u"Inventario Bajo: 0", None))
        self.lblAgotados.setText(QCoreApplication.translate("MainWindow", u"Agotados: 0", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuInventario.setTitle(QCoreApplication.translate("MainWindow", u"Inventario", None))
        self.menuVentas.setTitle(QCoreApplication.translate("MainWindow", u"Ventas", None))
        self.menuCompras.setTitle(QCoreApplication.translate("MainWindow", u"Compras", None))
        self.menuReportes.setTitle(QCoreApplication.translate("MainWindow", u"Reportes", None))
        self.menuConfiguracion.setTitle(QCoreApplication.translate("MainWindow", u"Configuracion", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))
    # retranslateUi

