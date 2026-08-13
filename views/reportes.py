# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'reportes.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDateEdit, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 549)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 30, 411, 31))
        self.horizontalLayout = QHBoxLayout(self.verticalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)

        self.horizontalLayout.addWidget(self.label)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.verticalLayoutWidget_3 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(10, 130, 411, 391))
        self.horizontalLayout_3 = QHBoxLayout(self.verticalLayoutWidget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.tblVentasDia = QTableWidget(self.verticalLayoutWidget_3)
        if (self.tblVentasDia.columnCount() < 4):
            self.tblVentasDia.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblVentasDia.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblVentasDia.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblVentasDia.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblVentasDia.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tblVentasDia.setObjectName(u"tblVentasDia")
        self.tblVentasDia.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tblVentasDia.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.horizontalLayout_3.addWidget(self.tblVentasDia)

        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(10, 70, 411, 51))
        self.horizontalLayout_4 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.horizontalLayoutWidget_2)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_4.addWidget(self.label_2)

        self.dateDesde = QDateEdit(self.horizontalLayoutWidget_2)
        self.dateDesde.setObjectName(u"dateDesde")
        self.dateDesde.setCalendarPopup(True)

        self.horizontalLayout_4.addWidget(self.dateDesde)

        self.label_3 = QLabel(self.horizontalLayoutWidget_2)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_4.addWidget(self.label_3)

        self.dateHasta = QDateEdit(self.horizontalLayoutWidget_2)
        self.dateHasta.setObjectName(u"dateHasta")
        self.dateHasta.setCalendarPopup(True)

        self.horizontalLayout_4.addWidget(self.dateHasta)

        self.btnConsultar = QPushButton(self.horizontalLayoutWidget_2)
        self.btnConsultar.setObjectName(u"btnConsultar")

        self.horizontalLayout_4.addWidget(self.btnConsultar)

        self.verticalLayoutWidget_2 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(449, 139, 291, 321))
        self.gridLayout = QGridLayout(self.verticalLayoutWidget_2)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.lblVentasHoy = QLabel(self.verticalLayoutWidget_2)
        self.lblVentasHoy.setObjectName(u"lblVentasHoy")
        font1 = QFont()
        font1.setPointSize(12)
        font1.setBold(True)
        self.lblVentasHoy.setFont(font1)
        self.lblVentasHoy.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblVentasHoy, 0, 1, 1, 1)

        self.lblVentasHoyTitulo = QLabel(self.verticalLayoutWidget_2)
        self.lblVentasHoyTitulo.setObjectName(u"lblVentasHoyTitulo")
        self.lblVentasHoyTitulo.setFont(font1)
        self.lblVentasHoyTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblVentasHoyTitulo.setWordWrap(True)

        self.gridLayout.addWidget(self.lblVentasHoyTitulo, 0, 0, 1, 1)

        self.lblTotalDevuelto = QLabel(self.verticalLayoutWidget_2)
        self.lblTotalDevuelto.setObjectName(u"lblTotalDevuelto")
        self.lblTotalDevuelto.setFont(font1)
        self.lblTotalDevuelto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblTotalDevuelto, 2, 1, 1, 1)

        self.lblDevolucionesTitulo = QLabel(self.verticalLayoutWidget_2)
        self.lblDevolucionesTitulo.setObjectName(u"lblDevolucionesTitulo")
        self.lblDevolucionesTitulo.setFont(font1)
        self.lblDevolucionesTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblDevolucionesTitulo, 2, 0, 1, 1)

        self.lblTotalHoyTitulo = QLabel(self.verticalLayoutWidget_2)
        self.lblTotalHoyTitulo.setObjectName(u"lblTotalHoyTitulo")
        self.lblTotalHoyTitulo.setFont(font1)
        self.lblTotalHoyTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblTotalHoyTitulo.setWordWrap(True)

        self.gridLayout.addWidget(self.lblTotalHoyTitulo, 3, 0, 1, 1)

        self.lblTotalHoy = QLabel(self.verticalLayoutWidget_2)
        self.lblTotalHoy.setObjectName(u"lblTotalHoy")
        self.lblTotalHoy.setFont(font1)
        self.lblTotalHoy.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblTotalHoy, 3, 1, 1, 1)

        self.lblBrutaTitulo = QLabel(self.verticalLayoutWidget_2)
        self.lblBrutaTitulo.setObjectName(u"lblBrutaTitulo")
        self.lblBrutaTitulo.setFont(font1)
        self.lblBrutaTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblBrutaTitulo, 1, 0, 1, 1)

        self.lblTotalBruto = QLabel(self.verticalLayoutWidget_2)
        self.lblTotalBruto.setObjectName(u"lblTotalBruto")
        self.lblTotalBruto.setFont(font1)
        self.lblTotalBruto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lblTotalBruto, 1, 1, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Reporte de Ventas", None))
        ___qtablewidgetitem = self.tblVentasDia.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Folio", None))
        ___qtablewidgetitem1 = self.tblVentasDia.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Fecha", None))
        ___qtablewidgetitem2 = self.tblVentasDia.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Hora", None))
        ___qtablewidgetitem3 = self.tblVentasDia.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Total", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Desde:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Hasta:", None))
        self.btnConsultar.setText(QCoreApplication.translate("MainWindow", u"Consultar", None))
        self.lblVentasHoy.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.lblVentasHoyTitulo.setText(QCoreApplication.translate("MainWindow", u"Ventas de hoy :", None))
        self.lblTotalDevuelto.setText(QCoreApplication.translate("MainWindow", u"$0.00", None))
        self.lblDevolucionesTitulo.setText(QCoreApplication.translate("MainWindow", u"Devoluciones:", None))
        self.lblTotalHoyTitulo.setText(QCoreApplication.translate("MainWindow", u"Venta Neta:", None))
        self.lblTotalHoy.setText(QCoreApplication.translate("MainWindow", u"$0.00", None))
        self.lblBrutaTitulo.setText(QCoreApplication.translate("MainWindow", u"Venta Bruta", None))
        self.lblTotalBruto.setText(QCoreApplication.translate("MainWindow", u"$0.00", None))
    # retranslateUi

