# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'userconfig.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSpinBox, QStatusBar, QVBoxLayout, QWidget)

class Ui_UserConfig(object):
    def setupUi(self, UserConfig):
        if not UserConfig.objectName():
            UserConfig.setObjectName(u"UserConfig")
        UserConfig.resize(451, 217)
        self.centralwidget = QWidget(UserConfig)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(50, 20, 351, 131))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.horizontalLayoutWidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.cbInputDevice = QComboBox(self.horizontalLayoutWidget)
        self.cbInputDevice.setObjectName(u"cbInputDevice")

        self.horizontalLayout_2.addWidget(self.cbInputDevice)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_2 = QLabel(self.horizontalLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_4.addWidget(self.label_2)

        self.cbOutputDevice = QComboBox(self.horizontalLayoutWidget)
        self.cbOutputDevice.setObjectName(u"cbOutputDevice")

        self.horizontalLayout_4.addWidget(self.cbOutputDevice)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_3 = QLabel(self.horizontalLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_8.addWidget(self.label_3)

        self.sbSampleRate = QSpinBox(self.horizontalLayoutWidget)
        self.sbSampleRate.setObjectName(u"sbSampleRate")
        self.sbSampleRate.setMaximum(1000000000)

        self.horizontalLayout_8.addWidget(self.sbSampleRate)


        self.verticalLayout_9.addLayout(self.horizontalLayout_8)


        self.verticalLayout_2.addLayout(self.verticalLayout_9)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.btnApply = QPushButton(self.horizontalLayoutWidget)
        self.btnApply.setObjectName(u"btnApply")

        self.verticalLayout.addWidget(self.btnApply)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        UserConfig.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(UserConfig)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 451, 22))
        UserConfig.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(UserConfig)
        self.statusbar.setObjectName(u"statusbar")
        UserConfig.setStatusBar(self.statusbar)

        self.retranslateUi(UserConfig)

        QMetaObject.connectSlotsByName(UserConfig)
    # setupUi

    def retranslateUi(self, UserConfig):
        UserConfig.setWindowTitle(QCoreApplication.translate("UserConfig", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("UserConfig", u"Input", None))
        self.label_2.setText(QCoreApplication.translate("UserConfig", u"Output", None))
        self.label_3.setText(QCoreApplication.translate("UserConfig", u"SampleRate", None))
        self.btnApply.setText(QCoreApplication.translate("UserConfig", u"Aplicar", None))
    # retranslateUi

