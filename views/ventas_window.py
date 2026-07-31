# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventas_window.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(799, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.layoutPrincipal = QVBoxLayout()
        self.layoutPrincipal.setObjectName(u"layoutPrincipal")
        self.frameEncabezado = QFrame(self.centralwidget)
        self.frameEncabezado.setObjectName(u"frameEncabezado")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameEncabezado.sizePolicy().hasHeightForWidth())
        self.frameEncabezado.setSizePolicy(sizePolicy)
        self.frameEncabezado.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameEncabezado.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frameEncabezado)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.layoutEncabezado = QHBoxLayout()
        self.layoutEncabezado.setObjectName(u"layoutEncabezado")
        self.lblTituloVenta = QLabel(self.frameEncabezado)
        self.lblTituloVenta.setObjectName(u"lblTituloVenta")

        self.layoutEncabezado.addWidget(self.lblTituloVenta)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutEncabezado.addItem(self.horizontalSpacer)

        self.lblFolioVenta = QLabel(self.frameEncabezado)
        self.lblFolioVenta.setObjectName(u"lblFolioVenta")

        self.layoutEncabezado.addWidget(self.lblFolioVenta)


        self.verticalLayout_3.addLayout(self.layoutEncabezado)


        self.layoutPrincipal.addWidget(self.frameEncabezado)

        self.frameCodigo = QFrame(self.centralwidget)
        self.frameCodigo.setObjectName(u"frameCodigo")
        sizePolicy.setHeightForWidth(self.frameCodigo.sizePolicy().hasHeightForWidth())
        self.frameCodigo.setSizePolicy(sizePolicy)
        self.frameCodigo.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameCodigo.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frameCodigo)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.layoutCodigo = QHBoxLayout()
        self.layoutCodigo.setObjectName(u"layoutCodigo")
        self.lblCodigoVenta = QLabel(self.frameCodigo)
        self.lblCodigoVenta.setObjectName(u"lblCodigoVenta")

        self.layoutCodigo.addWidget(self.lblCodigoVenta)

        self.txtCodigoVenta = QLineEdit(self.frameCodigo)
        self.txtCodigoVenta.setObjectName(u"txtCodigoVenta")

        self.layoutCodigo.addWidget(self.txtCodigoVenta)


        self.verticalLayout_5.addLayout(self.layoutCodigo)


        self.layoutPrincipal.addWidget(self.frameCodigo)

        self.frameTabla = QFrame(self.centralwidget)
        self.frameTabla.setObjectName(u"frameTabla")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frameTabla.sizePolicy().hasHeightForWidth())
        self.frameTabla.setSizePolicy(sizePolicy1)
        self.frameTabla.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTabla.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frameTabla)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.layoutTabla = QVBoxLayout()
        self.layoutTabla.setSpacing(0)
        self.layoutTabla.setObjectName(u"layoutTabla")
        self.tblVenta = QTableWidget(self.frameTabla)
        self.tblVenta.setObjectName(u"tblVenta")

        self.layoutTabla.addWidget(self.tblVenta)


        self.verticalLayout_6.addLayout(self.layoutTabla)


        self.layoutPrincipal.addWidget(self.frameTabla)

        self.frameTotal = QFrame(self.centralwidget)
        self.frameTotal.setObjectName(u"frameTotal")
        self.frameTotal.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameTotal.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frameTotal)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.layoutTotal = QHBoxLayout()
        self.layoutTotal.setObjectName(u"layoutTotal")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutTotal.addItem(self.horizontalSpacer_2)

        self.lblTextoTotal = QLabel(self.frameTotal)
        self.lblTextoTotal.setObjectName(u"lblTextoTotal")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lblTextoTotal.setFont(font)

        self.layoutTotal.addWidget(self.lblTextoTotal)

        self.lblTotalVenta = QLabel(self.frameTotal)
        self.lblTotalVenta.setObjectName(u"lblTotalVenta")
        font1 = QFont()
        font1.setPointSize(24)
        font1.setBold(True)
        self.lblTotalVenta.setFont(font1)

        self.layoutTotal.addWidget(self.lblTotalVenta)


        self.verticalLayout_9.addLayout(self.layoutTotal)


        self.layoutPrincipal.addWidget(self.frameTotal)

        self.frameBotones = QFrame(self.centralwidget)
        self.frameBotones.setObjectName(u"frameBotones")
        sizePolicy.setHeightForWidth(self.frameBotones.sizePolicy().hasHeightForWidth())
        self.frameBotones.setSizePolicy(sizePolicy)
        self.frameBotones.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameBotones.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frameBotones)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.layoutBotones = QHBoxLayout()
        self.layoutBotones.setObjectName(u"layoutBotones")
        self.btnCobrar = QPushButton(self.frameBotones)
        self.btnCobrar.setObjectName(u"btnCobrar")

        self.layoutBotones.addWidget(self.btnCobrar)

        self.btnCantidad = QPushButton(self.frameBotones)
        self.btnCantidad.setObjectName(u"btnCantidad")

        self.layoutBotones.addWidget(self.btnCantidad)

        self.btnEliminar = QPushButton(self.frameBotones)
        self.btnEliminar.setObjectName(u"btnEliminar")

        self.layoutBotones.addWidget(self.btnEliminar)

        self.btnCancelar = QPushButton(self.frameBotones)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.layoutBotones.addWidget(self.btnCancelar)


        self.verticalLayout_8.addLayout(self.layoutBotones)


        self.layoutPrincipal.addWidget(self.frameBotones)


        self.verticalLayout_2.addLayout(self.layoutPrincipal)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lblTituloVenta.setText(QCoreApplication.translate("MainWindow", u"\U0001f6d2 Punto de Venta", None))
        self.lblFolioVenta.setText(QCoreApplication.translate("MainWindow", u"Folio: 000001", None))
        self.lblCodigoVenta.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo:", None))
        self.txtCodigoVenta.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Escanee o escriba el c\u00f3digo del producto", None))
        self.lblTextoTotal.setText(QCoreApplication.translate("MainWindow", u"TOTAL", None))
        self.lblTotalVenta.setText(QCoreApplication.translate("MainWindow", u"$0.00", None))
        self.btnCobrar.setText(QCoreApplication.translate("MainWindow", u"\U0001f4b5 Cobrar", None))
        self.btnCantidad.setText(QCoreApplication.translate("MainWindow", u"\U0001f522 Cantidad", None))
        self.btnEliminar.setText(QCoreApplication.translate("MainWindow", u"\U0001f5d1\U0000fe0f Eliminar", None))
        self.btnCancelar.setText(QCoreApplication.translate("MainWindow", u"\u274c Cancelar", None))
    # retranslateUi

