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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDateEdit, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 781, 31))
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

        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(10, 50, 781, 81))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.horizontalLayoutWidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.lblVentasHoyTitulo = QLabel(self.frame)
        self.lblVentasHoyTitulo.setObjectName(u"lblVentasHoyTitulo")
        self.lblVentasHoyTitulo.setGeometry(QRect(70, 10, 241, 31))
        font1 = QFont()
        font1.setPointSize(12)
        font1.setBold(True)
        self.lblVentasHoyTitulo.setFont(font1)
        self.lblVentasHoyTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblVentasHoyTitulo.setWordWrap(True)
        self.lblVentasHoy = QLabel(self.frame)
        self.lblVentasHoy.setObjectName(u"lblVentasHoy")
        self.lblVentasHoy.setGeometry(QRect(150, 40, 81, 41))
        self.lblVentasHoy.setFont(font1)
        self.lblVentasHoy.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.frame)

        self.frame_2 = QFrame(self.horizontalLayoutWidget)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.lblTotalHoy = QLabel(self.frame_2)
        self.lblTotalHoy.setObjectName(u"lblTotalHoy")
        self.lblTotalHoy.setGeometry(QRect(140, 40, 121, 31))
        self.lblTotalHoy.setFont(font1)
        self.lblTotalHoy.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblTotalHoyTitulo = QLabel(self.frame_2)
        self.lblTotalHoyTitulo.setObjectName(u"lblTotalHoyTitulo")
        self.lblTotalHoyTitulo.setGeometry(QRect(60, 10, 271, 31))
        self.lblTotalHoyTitulo.setFont(font1)
        self.lblTotalHoyTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblTotalHoyTitulo.setWordWrap(True)

        self.horizontalLayout_2.addWidget(self.frame_2)

        self.verticalLayoutWidget_3 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(200, 200, 411, 391))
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
        self.horizontalLayoutWidget_2.setGeometry(QRect(200, 140, 411, 51))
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

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Reporte de Ventas", None))
        self.lblVentasHoyTitulo.setText(QCoreApplication.translate("MainWindow", u"Ventas de hoy ", None))
        self.lblVentasHoy.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.lblTotalHoy.setText(QCoreApplication.translate("MainWindow", u"$0.00", None))
        self.lblTotalHoyTitulo.setText(QCoreApplication.translate("MainWindow", u"Total vendido hoy", None))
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
    # retranslateUi

