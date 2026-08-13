# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'historial.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QFrame,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLayout, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 650)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 1081, 631))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.frameBusqueda = QFrame(self.verticalLayoutWidget)
        self.frameBusqueda.setObjectName(u"frameBusqueda")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameBusqueda.sizePolicy().hasHeightForWidth())
        self.frameBusqueda.setSizePolicy(sizePolicy)
        self.frameBusqueda.setMaximumSize(QSize(16777215, 50))
        self.frameBusqueda.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameBusqueda.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayoutWidget_2 = QWidget(self.frameBusqueda)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(10, 10, 1061, 28))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.horizontalLayoutWidget_2)
        self.label.setObjectName(u"label")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy1)

        self.horizontalLayout_2.addWidget(self.label)

        self.txtBuscarVenta = QLineEdit(self.horizontalLayoutWidget_2)
        self.txtBuscarVenta.setObjectName(u"txtBuscarVenta")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.txtBuscarVenta.sizePolicy().hasHeightForWidth())
        self.txtBuscarVenta.setSizePolicy(sizePolicy2)

        self.horizontalLayout_2.addWidget(self.txtBuscarVenta)

        self.label_2 = QLabel(self.horizontalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")
        sizePolicy1.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy1)

        self.horizontalLayout_2.addWidget(self.label_2)

        self.cmbFecha = QComboBox(self.horizontalLayoutWidget_2)
        self.cmbFecha.setObjectName(u"cmbFecha")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.cmbFecha.sizePolicy().hasHeightForWidth())
        self.cmbFecha.setSizePolicy(sizePolicy3)

        self.horizontalLayout_2.addWidget(self.cmbFecha)


        self.verticalLayout.addWidget(self.frameBusqueda)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.frameVentas = QFrame(self.verticalLayoutWidget)
        self.frameVentas.setObjectName(u"frameVentas")
        self.frameVentas.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameVentas.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayoutWidget_2 = QWidget(self.frameVentas)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(10, 10, 411, 551))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.verticalLayoutWidget_2)
        self.label_3.setObjectName(u"label_3")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_3.setFont(font)

        self.verticalLayout_2.addWidget(self.label_3)

        self.tblVentas = QTableWidget(self.verticalLayoutWidget_2)
        if (self.tblVentas.columnCount() < 5):
            self.tblVentas.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblVentas.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblVentas.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblVentas.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblVentas.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblVentas.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblVentas.setObjectName(u"tblVentas")

        self.verticalLayout_2.addWidget(self.tblVentas)


        self.horizontalLayout.addWidget(self.frameVentas)

        self.frameDetalle = QFrame(self.verticalLayoutWidget)
        self.frameDetalle.setObjectName(u"frameDetalle")
        self.frameDetalle.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameDetalle.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayoutWidget_3 = QWidget(self.frameDetalle)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(10, 10, 621, 491))
        self.verticalLayout_3 = QVBoxLayout(self.verticalLayoutWidget_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.lblTituloDetalle = QLabel(self.verticalLayoutWidget_3)
        self.lblTituloDetalle.setObjectName(u"lblTituloDetalle")
        self.lblTituloDetalle.setMaximumSize(QSize(16777215, 16777215))
        font1 = QFont()
        font1.setFamilies([u"Lato Semibold"])
        font1.setPointSize(17)
        font1.setBold(True)
        self.lblTituloDetalle.setFont(font1)

        self.verticalLayout_3.addWidget(self.lblTituloDetalle)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.label_4 = QLabel(self.verticalLayoutWidget_3)
        self.label_4.setObjectName(u"label_4")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.lblFolio = QLabel(self.verticalLayoutWidget_3)
        self.lblFolio.setObjectName(u"lblFolio")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lblFolio)

        self.label_5 = QLabel(self.verticalLayoutWidget_3)
        self.label_5.setObjectName(u"label_5")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.lblFecha = QLabel(self.verticalLayoutWidget_3)
        self.lblFecha.setObjectName(u"lblFecha")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lblFecha)

        self.label_6 = QLabel(self.verticalLayoutWidget_3)
        self.label_6.setObjectName(u"label_6")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.lblHora = QLabel(self.verticalLayoutWidget_3)
        self.lblHora.setObjectName(u"lblHora")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lblHora)

        self.label_7 = QLabel(self.verticalLayoutWidget_3)
        self.label_7.setObjectName(u"label_7")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_7)

        self.lblEstado = QLabel(self.verticalLayoutWidget_3)
        self.lblEstado.setObjectName(u"lblEstado")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lblEstado)


        self.verticalLayout_3.addLayout(self.formLayout_2)

        self.tblDetalleVenta = QTableWidget(self.verticalLayoutWidget_3)
        if (self.tblDetalleVenta.columnCount() < 5):
            self.tblDetalleVenta.setColumnCount(5)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblDetalleVenta.setHorizontalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tblDetalleVenta.setHorizontalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tblDetalleVenta.setHorizontalHeaderItem(2, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tblDetalleVenta.setHorizontalHeaderItem(3, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tblDetalleVenta.setHorizontalHeaderItem(4, __qtablewidgetitem9)
        self.tblDetalleVenta.setObjectName(u"tblDetalleVenta")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.tblDetalleVenta.sizePolicy().hasHeightForWidth())
        self.tblDetalleVenta.setSizePolicy(sizePolicy4)

        self.verticalLayout_3.addWidget(self.tblDetalleVenta)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.lblTotalVenta = QLabel(self.verticalLayoutWidget_3)
        self.lblTotalVenta.setObjectName(u"lblTotalVenta")
        font2 = QFont()
        font2.setFamilies([u"Lato Semibold"])
        font2.setPointSize(14)
        font2.setBold(True)
        self.lblTotalVenta.setFont(font2)

        self.horizontalLayout_4.addWidget(self.lblTotalVenta)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer)

        self.btnReimprimir = QPushButton(self.verticalLayoutWidget_3)
        self.btnReimprimir.setObjectName(u"btnReimprimir")

        self.horizontalLayout_4.addWidget(self.btnReimprimir)

        self.btnDevolver = QPushButton(self.verticalLayoutWidget_3)
        self.btnDevolver.setObjectName(u"btnDevolver")

        self.horizontalLayout_4.addWidget(self.btnDevolver)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)

        self.gridLayoutWidget = QWidget(self.frameDetalle)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(9, 509, 621, 54))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.lblTotalNeto = QLabel(self.gridLayoutWidget)
        self.lblTotalNeto.setObjectName(u"lblTotalNeto")
        font3 = QFont()
        font3.setPointSize(14)
        font3.setBold(True)
        self.lblTotalNeto.setFont(font3)

        self.gridLayout.addWidget(self.lblTotalNeto, 1, 0, 1, 1)

        self.lblTotalDevuelto = QLabel(self.gridLayoutWidget)
        self.lblTotalDevuelto.setObjectName(u"lblTotalDevuelto")
        self.lblTotalDevuelto.setFont(font3)

        self.gridLayout.addWidget(self.lblTotalDevuelto, 0, 0, 1, 1)


        self.horizontalLayout.addWidget(self.frameDetalle)

        self.horizontalLayout.setStretch(0, 2)
        self.horizontalLayout.setStretch(1, 3)

        self.verticalLayout.addLayout(self.horizontalLayout)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Buscar:", None))
        self.txtBuscarVenta.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Buscar por folio...", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Fecha:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Historial de ventas", None))
        ___qtablewidgetitem = self.tblVentas.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Folio", None))
        ___qtablewidgetitem1 = self.tblVentas.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Fecha", None))
        ___qtablewidgetitem2 = self.tblVentas.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Hora", None))
        ___qtablewidgetitem3 = self.tblVentas.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Total", None))
        ___qtablewidgetitem4 = self.tblVentas.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Estado", None))
        self.lblTituloDetalle.setText(QCoreApplication.translate("MainWindow", u"Detalle de la venta", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Folio:", None))
        self.lblFolio.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Fecha:", None))
        self.lblFecha.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Hora:", None))
        self.lblHora.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Estado:", None))
        self.lblEstado.setText(QCoreApplication.translate("MainWindow", u"-", None))
        ___qtablewidgetitem5 = self.tblDetalleVenta.horizontalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo", None))
        ___qtablewidgetitem6 = self.tblDetalleVenta.horizontalHeaderItem(1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Descripci\u00f3n", None))
        ___qtablewidgetitem7 = self.tblDetalleVenta.horizontalHeaderItem(2)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Cantidad", None))
        ___qtablewidgetitem8 = self.tblDetalleVenta.horizontalHeaderItem(3)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Precio", None))
        ___qtablewidgetitem9 = self.tblDetalleVenta.horizontalHeaderItem(4)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Subtotal", None))
        self.lblTotalVenta.setText(QCoreApplication.translate("MainWindow", u"TOTAL:", None))
        self.btnReimprimir.setText(QCoreApplication.translate("MainWindow", u"Reimprimir Ticket", None))
        self.btnDevolver.setText(QCoreApplication.translate("MainWindow", u"Devolver Productos", None))
        self.lblTotalNeto.setText(QCoreApplication.translate("MainWindow", u"NETO: $0.00", None))
        self.lblTotalDevuelto.setText(QCoreApplication.translate("MainWindow", u"DEVUELTO: $0.00", None))
    # retranslateUi

